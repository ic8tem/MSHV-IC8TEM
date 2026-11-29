"""Hold-out test: Deep Search decodes of set G decoded by the harness with the network in place.
Counts the classic '?' (Flags column) and the new mark (U+2047 in the flags field, the orange '?' of the lists),
and checks that the C++ decision equals the Python model on the logged inputs."""
import json, re, sys, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from train_final import transform
MARK = "⁇"
truth = json.load(open("setG/truth.json"))
rows = []
for o in ("setG/out1.txt", "setG/out2.txt"):
    cur = None
    for ln in open(o, encoding="latin-1"):
        if ln.startswith("== "): cur = ln[3:].strip()
        elif ln.startswith("  ") and cur:
            f = ln.rstrip("\n")[2:].split("|")
            if "d1" not in f[8]: continue
            msg = re.sub(r"\s+", " ", f[6].strip())
            ok = msg in set(re.sub(r"\s+", " ", m) for m in truth[cur]["msgs"])
            fl = f[8]; i = fl.index("d1"); qd = fl[i + 2]
            classic = qd.isdigit() and int(qd) < 5
            nq = fl.count("?") + fl.count(MARK)
            rows.append((cur.split("/")[-1], truth[cur]["kind"], msg, ok, classic, nq > (1 if classic else 0), fl, f[0]))
F = [r for r in rows if not r[3]]; T = [r for r in rows if r[3]]
print("Deep Search decodes shown: %d (false %d, true %d)" % (len(rows), len(F), len(T)))
print("false: classic '?' %d, new mark %d" % (sum(r[4] for r in F), sum(r[5] for r in F)))
print("true : classic '?' %d, new mark %d" % (sum(r[4] for r in T), sum(r[5] for r in T)))
for r in F:
    if not r[5]: print("   false without mark:", r[0], r[1], r[2], r[6])
for r in T:
    if r[5]: print("   true with mark:", r[0], r[1], r[2], r[6])
# C++ vs Python
d = np.load("jt65f_model.npz")
mean, iscale, W1, b1, w2, b2, thr = d["mean"], d["iscale"], d["W1"], d["b1"], d["w2"], float(d["b2"]), float(d["thr"])
jobs = {}
for jf in ("setG/jobs1.txt", "setG/jobs2.txt"):
    for l in open(jf):
        p = l.strip().split("|"); jobs[p[6]] = p[0].split("/")[-1]
mism = 0; n = 0
marks = {(r[0], r[2]): r[5] for r in rows}
for lf in ("setG/feat1.log", "setG/feat2.log"):
    for ln in open(lf):
        p = ln.rstrip("\n").split("|")
        if p[0] != "JT65DS": continue
        x = np.array([[float(v) for v in p[1].split(",")]])
        key = (jobs.get(p[2]), re.sub(r"\s+", " ", p[3].strip()))
        if key not in marks: continue
        xt = transform(x)
        z = np.maximum(0, (xt - mean) * iscale @ W1.T + b1) @ w2 + b2
        pr = 1 / (1 + np.exp(-z[0]))
        py = (x[0, 0] < 5.0) or (pr > thr)
        n += 1
        if py != marks[key]: mism += 1; print("   mismatch", key, pr, marks[key])
print("C++ / Python decisions compared: %d, different: %d" % (n, mism))
