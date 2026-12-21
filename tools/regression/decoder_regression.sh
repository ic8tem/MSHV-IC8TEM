#!/bin/sh
# MSHV-IC8TEM decoder regression (CI, Linux x86_64, run in the repository root after
# packaging/linux/build_unix.sh): the recordings of ic8tem/MadModem-test-recordings
# (FT8/FT4 40 m, FT8 N5J pile-up, MSK144 meteor scatter) are decoded with the decoders
# just built (tools/nn/harness/nnrun.cpp linked with the objects in build/) and the
# number of decodes of every set is compared with tools/regression/baseline.txt.
# A set that decodes less than its baseline (more than 1 %, at least 1 decode) makes
# the script fail, and with it the build: no release with weaker decoders.
# A set with no baseline yet is only reported (its line for baseline.txt is printed).
# ic8tem.42: two sets made here with the MSHV generators, for the two faults of ic8tem.41:
#  ft8_drift144  drifting FT8 signals decoded at 144 MHz with the drift recovery on and 16 s of audio
#                (192000 samples, as MSHV gives them at a mode change: crash of 2026-12-21), with the
#                FT8/FT4 decoders checked by AddressSanitizer when the compiler and the kernel allow it
#  q65_pileup50  weak Q65A-60 signals of a caller in a Pileup list of 50 callers (with more than 41
#                the a priori list was refused whole)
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
# --- ic8tem.42: generators of the synthetic sets
for t in tools/nn/ft8/mkft8r tools/regression/mkq65r; do
    b=$(basename $t)
    g++ $FLAGS $DEFS $INCS -Isrc -Ibuild -c $t.cpp -o "$OUT/$b.o"
    g++ $LFLAGS -o "$OUT/$b" "$OUT/$b.o" $OBJS $LIBS
done
# --- ic8tem.42: harness with the FT8/FT4 decoders (drift recovery) under AddressSanitizer
NNRUN_DRIFT="$OUT/nnrun"
printf 'int main(){return 0;}\n' > "$OUT/asan_probe.c"
if gcc -fsanitize=address "$OUT/asan_probe.c" -o "$OUT/asan_probe" 2>/dev/null && \
   ASAN_OPTIONS=detect_leaks=0 timeout 20 "$OUT/asan_probe" >/dev/null 2>&1; then
    for d in decoderft8 decoderft4; do
        g++ $FLAGS -fsanitize=address -fno-omit-frame-pointer $DEFS $INCS -Isrc -Ibuild -c src/HvDecoderMs/$d.cpp -o "$OUT/${d}_asan.o"
    done
    OBJS_A=$(ls build/*.o | grep -v '^build/main\.o$' | grep -v '^build/decoderft[48]\.o$')
    g++ $LFLAGS -fsanitize=address -o "$OUT/nnrun_asan" "$OUT/nnrun.o" "$OUT/decoderft8_asan.o" "$OUT/decoderft4_asan.o" $OBJS_A $LIBS
    NNRUN_DRIFT="$OUT/nnrun_asan"
    echo "harness for ft8_drift144: $NNRUN_DRIFT (AddressSanitizer)"
else
    echo "AddressSanitizer not usable here: ft8_drift144 runs with $NNRUN_DRIFT"
fi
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
# --- ic8tem.42: synthetic sets (always the same recordings: fixed seeds)
mkdir -p "$OUT/drift144" "$OUT/q65pu/settings/database"
: > "$OUT/ft8_drift144.jobs"
i=0
for t in 120000 120015 120030 120045 120100 120115; do
    i=$((i + 1))
    set -- 1.2:-12 1.5:-13 1.8:-14 -1.4:-12 -1.7:-13 2.0:-14
    eval "p=\${$i}"
    echo "IC8TEM K1ABC FN42|1503|${p#*:}|0.2|0|${p%%:*}" > "$OUT/drift144/spec$i.txt"
    "$OUT/mkft8r" "$OUT/drift144/d144_$t.wav" $((100 + i)) "$OUT/drift144/spec$i.txt"
    echo "$OUT/drift144/d144_$t.wav|IC8TEM|K1ABC|FN42|1|1500|$t|3|ft8" >> "$OUT/ft8_drift144.jobs"
done
: > "$OUT/q65_pileup50.jobs"
i=0
for t in 120000 120100 120200 120300 120400 120500; do
    i=$((i + 1))
    set -- -26:0 -27:0 -28:0 -26:1 -27:1 -28:1
    eval "p=\${$i}"
    echo "IC8TEM K1ABC FN42|1000|${p%%:*}|0.0|${p#*:}" > "$OUT/q65pu/spec$i.txt"
    "$OUT/mkq65r" "$OUT/q65pu/q65_$t.wav" $((200 + i)) 60 1 "$OUT/q65pu/spec$i.txt"
    echo "$OUT/q65pu/q65_$t.wav|IC8TEM|NA|NA|0|1000|$t|3|q65a" >> "$OUT/q65_pileup50.jobs"
done
# --- decode and compare
fail=0
SUM="$OUT/summary.md"
printf "| Set | Recordings | Decodes | Baseline | Result |\n|---|---|---|---|---|\n" > "$SUM"
for s in ft8ft4_40m ft8_n5j ft8_misc msk144 ft8_drift144 q65_pileup50; do
    nrec=$(wc -l < "$OUT/$s.jobs")
    if [ "$nrec" -eq 0 ]; then echo "$s: no recordings"; fail=1; continue; fi
    rc=0
    case "$s" in
    ft8_drift144)
        FREQ=144174000 DRIFT=1 PAD=192000 ASAN_OPTIONS=detect_leaks=0 QT_QPA_PLATFORM=offscreen \
            "$NNRUN_DRIFT" "$OUT/$s.jobs" "$OUT/$s.out" 2> "$OUT/$s.err" || rc=$?;;
    q65_pileup50)
        "$OUT/mkq65r" --callers "$OUT/q65pu/settings/database/tsil.3q" 50
        (cd "$OUT/q65pu" && CONT=14,1 QT_QPA_PLATFORM=offscreen "$OUT/nnrun" "$OUT/$s.jobs" "$OUT/$s.out") || rc=$?;;
    *)
        QT_QPA_PLATFORM=offscreen "$OUT/nnrun" "$OUT/$s.jobs" "$OUT/$s.out" || rc=$?;;
    esac
    if [ "$rc" -ne 0 ]; then
        [ -f "$OUT/$s.err" ] && tail -40 "$OUT/$s.err"
        echo "::error::decoder regression: the harness stopped on $s (exit $rc)"
        printf "| %s | %s | - | - | HARNESS STOPPED (exit %s) |\n" "$s" "$nrec" "$rc" >> "$SUM"
        fail=1
        continue
    fi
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
if [ "$fail" -ne 0 ]; then echo "::error::decoder regression: fewer decodes than the baseline or the harness stopped"; exit 1; fi
echo "decoder regression: ok"
