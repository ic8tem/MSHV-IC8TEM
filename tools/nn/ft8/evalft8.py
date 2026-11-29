import json, sys, re, collections
def norm(m):
    m = m.strip().replace("<", "").replace(">", "")
    return re.sub(r"\s+", " ", m)
def load(outs, truths):
    truth = {}
    for t in truths: truth.update(json.load(open(t)))
    dec = collections.OrderedDict()
    cur = None
    for o in outs:
        for ln in open(o):
            if ln.startswith("== "): cur = ln[3:].strip(); dec[cur] = []
            elif ln.startswith("  ") and cur and not ln.startswith("  TIMEOUT"):
                f = ln.strip().split("|"); dec[cur].append(f)
    return truth, dec
if __name__ == "__main__":
    outs = [a for a in sys.argv[1:] if a.startswith("out")]
    truths = [a for a in sys.argv[1:] if a.startswith("truth")]
    truth, dec = load(outs, truths)
    nt = nf = ntx = 0; types = collections.Counter(); ftypes = collections.Counter(); falses = []
    for w, lst in dec.items():
        tx = set(norm(m) for m in truth.get(w, []))
        ntx += len(tx)
        got = set()
        for f in lst:
            m = norm(f[4]); ty = f[5]
            if m in tx: nt += 1; got.add(m); types[ty] += 1
            else: nf += 1; ftypes[ty] += 1; falses.append((w.split("/")[-1], f))
    print("recordings", len(dec), "sent", ntx, "true", nt, "false", nf)
    print("true types", dict(types)); print("false types", dict(ftypes))
    for w, f in falses[:40]: print("  F", w, "|".join(f))
