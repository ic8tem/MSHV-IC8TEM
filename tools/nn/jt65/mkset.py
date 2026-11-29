"""JT65 deep search training set: jobs + truth. usage: mkset.py name n_noise n_other n_pos seed listfile"""
import sys, os, json, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "ft8"))
import genjt65, ft8msg
name, nn, no, npos, seed, lst = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
snr_lo = float(sys.argv[7]) if len(sys.argv) > 7 else -31.0
snr_hi = float(sys.argv[8]) if len(sys.argv) > 8 else -24.0
nbirdie = int(sys.argv[9]) if len(sys.argv) > 9 else 0
eme = len(sys.argv) > 10 and sys.argv[10] == 'eme'
rng = random.Random(seed)
calls = [l.strip().split(",") for l in open(lst) if "," in l]
listed = set(c for c, g in calls)
os.makedirs(name, exist_ok=True)
jobs = []; truth = {}
def rpt(): return "-%02d" % rng.randint(21, 30)
for i in range(nn + no + npos + nbirdie):
    hc, hg = rng.choice(calls)
    if rng.random() < 0.2: hc, hg = "K1ABC", "FN42"
    sigs = []; kind = "noise"
    if i >= nn and i < nn + no:
        kind = "other"
        for k in range(rng.choice([1, 1, 2])):
            c1 = ft8msg.call(rng); c2 = ft8msg.call(rng)
            while c1 in listed or c2 in listed: c1 = ft8msg.call(rng); c2 = ft8msg.call(rng)
            m = rng.choice(["%s %s %s" % (c1, c2, ft8msg.grid(rng)[:4]), "CQ %s %s" % (c2, ft8msg.grid(rng)[:4]), "%s %s %s" % (c1, c2, rpt())])
            sigs.append((m, rng.uniform(-30, -20), rng.uniform(0.5, 4.0), rng.uniform(-60, 60), rng.choice([0, 0, 0.1, 0.3])))
    elif i >= nn + no + npos:
        kind = "birdie"
        sigs.append(("CW", rng.uniform(-20, 10), 0.0, rng.uniform(-30, 30), 0))
    elif i >= nn + no:
        kind = "pos"
        r = rng.random()
        if r < 0.6: c, g = rng.choice(calls); m = "IC8TEM %s %s" % (c, g)
        elif r < 0.85: c, g = rng.choice(calls); m = "CQ %s %s" % (c, g)
        else: m = rng.choice(["IC8TEM %s %s" % (hc, hg[:4]), "IC8TEM %s %s" % (hc, rpt()), "CQ %s %s" % (hc, hg[:4])])
        if eme:
            df = rng.uniform(-3, 3) if rng.random() < 0.6 else rng.uniform(-40, 40)
            dt = rng.gauss(3.5, 0.3) if rng.random() < 0.5 else rng.uniform(0.5, 4.0)
        else:
            df = rng.uniform(-40, 40); dt = rng.uniform(0.5, 4.0)
        sigs.append((m, rng.uniform(snr_lo, snr_hi), dt, df, rng.choice([0, 0, 0.05, 0.1, 0.3])))
    wav = os.path.abspath("%s/r%04d.wav" % (name, i))
    genjt65.make(wav, seed * 100000 + i, sigs)
    jobs.append("%s|IC8TEM|%s|%s|1|1270|%02d%02d00|3|jt65b" % (wav, hc, hg, (i // 60) % 24, i % 60))
    truth[wav] = {"kind": kind, "msgs": [s[0] for s in sigs], "sigs": sigs}
open("%s/jobs.txt" % name, "w").write("\n".join(jobs) + "\n")
json.dump(truth, open("%s/truth.json" % name, "w"))
print(name, len(jobs))
