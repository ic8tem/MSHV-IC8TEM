"""Final JT65 Deep Search network: inputs transformed as in DecoderMs::Jt65DsSuspicious(), ensemble of 5 MLPs
(different seeds) merged into one MLP (mean of the logits), threshold chosen in cross-validation so that the
network adds no mark on a true decode beyond the classic '?' (qual < 5) while marking as many false ones as possible.
usage: train_final.py out_prefix nhid alpha set1.npz set2.npz ..."""
import os, sys, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "train"))
from train_mlp import fit, export, c_arrays
from sklearn.model_selection import StratifiedKFold

def transform(X):
    X = X.copy()
    X[:, 0] = np.minimum(X[:, 0], 200.0)                  # qual
    X[:, 3] = np.minimum(X[:, 3], 10.0)                   # u1/u2
    X[:, 5] = np.clip(X[:, 5], 3.78, 4.48)                # log10 list size, range of the training lists
    X[:, 11] = np.minimum(X[:, 11], 200.0)                # |df|
    X[:, 12] = np.minimum(X[:, 12], 30.0)                 # sync1
    X[:, 13] = np.log10(np.maximum(X[:, 13], 1.0))        # sync2
    return X

def merged(X, y, nhid, alpha, seeds=(1, 2, 3, 4, 5)):
    ms = []
    for s in seeds:
        clf, mean, std = fit(X, y, nhid, seed=s, alpha=alpha)
        ms.append(export(clf, mean, std))
    mean, iscale = ms[0][0], ms[0][1]
    W1 = np.vstack([m[2] for m in ms]); b1 = np.concatenate([m[3] for m in ms])
    w2 = np.concatenate([m[4] for m in ms]) / len(ms); b2 = np.float32(np.mean([m[5] for m in ms]))
    return (mean, iscale, W1.astype(np.float32), b1.astype(np.float32), w2.astype(np.float32), b2)

def logit(model, X):
    mean, iscale, W1, b1, w2, b2 = model
    h = np.maximum(0.0, (X - mean) * iscale @ W1.T + b1)
    return h @ w2 + b2

if __name__ == "__main__":
    out, nhid, alpha = sys.argv[1], int(sys.argv[2]), float(sys.argv[3])
    Xs = []; ys = []; ms = []
    for f in sys.argv[4:]:
        d = np.load(f, allow_pickle=True); Xs.append(d["X"]); ys.append(d["y"]); ms.append(d["meta"])
    X = np.vstack(Xs); y = np.concatenate(ys); meta = np.concatenate(ms)
    vis = X[:, 0] >= 1.5
    X = X[vis]; y = y[vis]; meta = meta[vis]
    classic = X[:, 0] < 5.0
    Xt = transform(X)
    print("shown decodes %d: false %d true %d; classic '?' false %d true %d" % (
        len(y), y.sum(), (1 - y).sum(), (classic & (y == 1)).sum(), (classic & (y == 0)).sum()))
    z = np.zeros(len(y))
    skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=11)
    for tr, te in skf.split(Xt, y):
        z[te] = logit(merged(Xt[tr], y[tr], nhid, alpha), Xt[te])
    p = 1 / (1 + np.exp(-z))
    print("cross-validation (5 folds), mark = qual<5 or network > thr:")
    best = None
    for thr in np.arange(0.50, 0.96, 0.025):
        nn = p > thr; u = nn | classic
        extra_t = (nn & ~classic & (y == 0)).sum(); extra_f = (nn & ~classic & (y == 1)).sum()
        print("  thr %.3f: marked false %d/%d (%.1f%%) true %d/%d (%.1f%%) | network alone adds false %d true %d" % (
            thr, (u & (y == 1)).sum(), y.sum(), 100 * (u & (y == 1)).sum() / y.sum(), (u & (y == 0)).sum(), (1 - y).sum(),
            100 * (u & (y == 0)).sum() / (1 - y).sum(), extra_f, extra_t))
        if extra_t == 0 and (best is None or extra_f > best[1]): best = (thr, extra_f)
    thr = float(best[0]) if best else 0.9
    print("chosen threshold %.3f" % thr)
    nn = p > thr
    for x, m, yy in zip(X[nn & ~classic], meta[nn & ~classic], y[nn & ~classic]):
        print("   network marks %s q=%.1f u1/u2=%.3f sync1=%.2f dt=%.1f df=%.0f %s %s" % ("F" if yy else "T", x[0], x[3], x[12], x[10], x[11], m[2], m[3]))
    tr_forced = (np.abs(X[:, 12] - 5.0) < 1e-4)
    print("true decodes from the forced candidate (no sync): %d, marked %d" % (
        (tr_forced & (y == 0)).sum(), (tr_forced & (y == 0) & (nn | classic)).sum()))
    model = merged(Xt, y, nhid, alpha)
    np.savez(out + "_model.npz", mean=model[0], iscale=model[1], W1=model[2], b1=model[3], w2=model[4], b2=model[5], thr=thr)
    pf = 1 / (1 + np.exp(-logit(model, Xt)))
    print("final model (all data, in-sample): network adds false %d true %d" % (
        ((pf > thr) & ~classic & (y == 1)).sum(), ((pf > thr) & ~classic & (y == 0)).sum()))
