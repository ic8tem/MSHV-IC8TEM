"""Collect the JT65 Deep Search decodes logged by the test harness and label them with the transmitted messages.
usage: dsdata.py out.npz setA setB ...   (each set has jobs.txt, truth.json, feat.log, out.txt)"""
import sys, json, re, numpy as np
FEAT = ["qual", "u1", "u2", "u1/u2", "nflip", "log10 nused", "his msg", "nadd", "nsync", "snr", "dt", "|df|", "sync1", "sync2"]
def norm(m): return re.sub(r"\s+", " ", m.strip())
def load(sets):
    X = []; y = []; meta = []
    for s in sets:
        truth = json.load(open(s + "/truth.json"))
        jobs = [l.strip().split("|") for l in open(s + "/jobs.txt") if l.strip()]
        bytime = {j[6]: j[0] for j in jobs}
        for ln in open(s + "/feat.log"):
            p = ln.rstrip("\n").split("|")
            if len(p) < 4 or p[0] != "JT65DS": continue
            x = [float(v) for v in p[1].split(",")]
            wav = bytime.get(p[2])
            if wav is None: continue
            t = truth[wav]
            ok = norm(p[3]) in set(norm(m) for m in t["msgs"])
            X.append(x); y.append(0 if ok else 1); meta.append((s, wav.split("/")[-1], t["kind"], p[3]))
    return np.array(X), np.array(y), meta
if __name__ == "__main__":
    X, y, meta = load(sys.argv[2:])
    np.savez(sys.argv[1], X=X, y=y, meta=np.array(meta, dtype=object))
    print("decodes", len(y), "false", int(y.sum()), "true", int((1 - y).sum()))
    vis = X[:, 0] >= 1.5
    print("qual>=1.5 (shown):", int(vis.sum()), "false", int(y[vis].sum()), "true", int((1 - y[vis]).sum()))
    cl = X[:, 0] < 5.0
    print("classic '?' (qual<5) on shown: false flagged %d/%d, true flagged %d/%d" % (
        int((cl & vis & (y == 1)).sum()), int((vis & (y == 1)).sum()), int((cl & vis & (y == 0)).sum()), int((vis & (y == 0)).sum())))
