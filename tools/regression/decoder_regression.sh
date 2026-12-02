#!/bin/sh
# MSHV-IC8TEM decoder regression (CI, Linux x86_64, run in the repository root after
# packaging/linux/build_unix.sh): the recordings of ic8tem/MadModem-test-recordings
# (FT8/FT4 40 m, FT8 N5J pile-up, MSK144 meteor scatter) are decoded with the decoders
# just built (tools/nn/harness/nnrun.cpp linked with the objects in build/) and the
# number of decodes of every set is compared with tools/regression/baseline.txt.
# A set that decodes less than its baseline (more than 1 %, at least 1 decode) makes
# the script fail, and with it the build: no release with weaker decoders.
# A set with no baseline yet is only reported (its line for baseline.txt is printed).
# usage: decoder_regression.sh <recordings folder> <work folder>
set -e
REC="$1"; OUT="$2"
BASE=tools/regression/baseline.txt
MK=Makefile
mkdir -p "$OUT"
# --- harness, built with the flags of the qmake Makefile
DEFS=$(sed -n 's/^DEFINES *= *//p' $MK)
INCS=$(sed -n 's/^INCPATH *= *//p' $MK)
FLAGS=$(sed -n 's/^CXXFLAGS *= *//p' $MK | sed 's/\$(DEFINES)//g')
LFLAGS=$(sed -n 's/^LFLAGS *= *//p' $MK)
LIBS=$(sed -n 's/^LIBS *= *//p' $MK | sed 's/\$(SUBLIBS)//g')
g++ $FLAGS $DEFS $INCS -Isrc -Ibuild -c tools/nn/harness/nnrun.cpp -o "$OUT/nnrun.o"
OBJS=$(ls build/*.o | grep -v '^build/main\.o$')
g++ $LFLAGS -o "$OUT/nnrun" "$OUT/nnrun.o" $OBJS $LIBS
echo "harness: $OUT/nnrun"
# --- jobs: wav|mycall|hiscall|hisgrid|qsoprogress|nfqso|hhmmss|depth|mode
jobs() # set folder mode(auto: ft8 or ft4 from the length)
{
    : > "$OUT/$1.jobs"
    for f in "$REC/$2"/*; do
        [ -f "$f" ] || continue
        case "$f" in *.wav|*.WAV) ;; *) continue;; esac
        t=$(basename "$f" | sed 's/\.[Ww][Aa][Vv]$//; s/.*_//')
        m="$3"
        if [ "$m" = "auto" ]; then
            if [ "$(wc -c < "$f")" -gt 250000 ]; then m=ft8; else m=ft4; fi
        fi
        echo "$f|IC8TEM|NA|NA|0|1500|$t|3|$m" >> "$OUT/$1.jobs"
    done
}
jobs ft8ft4_40m FT8_FT4_40m_2026-11-26 auto
jobs ft8_n5j FT8_N5J_pileup_2024-08-11 ft8
jobs ft8_misc FT8_misc auto
jobs msk144 MSK144 msk144
# --- decode and compare
fail=0
SUM="$OUT/summary.md"
printf "| Set | Recordings | Decodes | Baseline | Result |\n|---|---|---|---|---|\n" > "$SUM"
for s in ft8ft4_40m ft8_n5j ft8_misc msk144; do
    nrec=$(wc -l < "$OUT/$s.jobs")
    if [ "$nrec" -eq 0 ]; then echo "$s: no recordings"; fail=1; continue; fi
    QT_QPA_PLATFORM=offscreen "$OUT/nnrun" "$OUT/$s.jobs" "$OUT/$s.out"
    n=$(grep '^  ' "$OUT/$s.out" | grep -vc 'TIMEOUT' || true)
    to=$(grep -c '^  TIMEOUT' "$OUT/$s.out" || true)
    b=$(sed -n "s/^$s \([0-9][0-9]*\).*/\1/p" "$BASE" 2>/dev/null | head -1)
    if [ -z "$b" ]; then
        r="no baseline yet: add \`$s $n\` to $BASE"
    else
        tol=$((b / 100)); [ "$tol" -lt 1 ] && tol=1
        if [ "$n" -lt $((b - tol)) ]; then r="FEWER DECODES ($((n - b)))"; fail=1
        elif [ "$n" -gt "$b" ]; then r="more decodes (+$((n - b)))"
        else r="ok"; fi
    fi
    [ "$to" -gt 0 ] && r="$r, $to timeouts"
    echo "$s: recordings $nrec, decodes $n, baseline ${b:--}: $r"
    printf "| %s | %s | %s | %s | %s |\n" "$s" "$nrec" "$n" "${b:--}" "$r" >> "$SUM"
done
cat "$SUM"
[ -n "$GITHUB_STEP_SUMMARY" ] && { echo "### Decoder regression (MadModem test recordings)"; cat "$SUM"; } >> "$GITHUB_STEP_SUMMARY"
if [ "$fail" -ne 0 ]; then echo "::error::decoder regression: fewer decodes than the baseline"; exit 1; fi
echo "decoder regression: ok"
