"""Train a small multilayer perceptron (one hidden ReLU layer, logistic output) and export it as C arrays.
usage: train_mlp.py data.npz name nhid out.h [thr_mode] ; data.npz holds X (n x nin), y (n), w (optional weights)
The exported model computes p = sigmoid(w2 . relu(W1 (x-mean)*iscale + b1) + b2).
"""
import sys, json
import numpy as np
from sklearn.neural_network import MLPClassifier
from sklearn.model_selection import train_test_split

def fit(X, y, nhid, seed=1, alpha=1e-3):
    mean = X.mean(axis=0); std = X.std(axis=0); std[std < 1e-6] = 1.0
    Xs = (X - mean) / std
    clf = MLPClassifier(hidden_layer_sizes=(nhid,), activation="relu", solver="adam", alpha=alpha,
                        max_iter=2000, early_stopping=True, validation_fraction=0.15, n_iter_no_change=40,
                        random_state=seed)
    clf.fit(Xs, y)
    return clf, mean, std

def prob(model, X):
    mean, iscale, W1, b1, w2, b2 = model
    h = np.maximum(0.0, (X - mean) * iscale @ W1.T + b1)
    z = h @ w2 + b2
    return 1.0 / (1.0 + np.exp(-np.clip(z, -30, 30)))

def export(clf, mean, std):
    W1 = clf.coefs_[0].T.astype(np.float32)          # nhid x nin
    b1 = clf.intercepts_[0].astype(np.float32)
    w2 = clf.coefs_[1][:, 0].astype(np.float32)
    b2 = np.float32(clf.intercepts_[1][0])
    return (mean.astype(np.float32), (1.0 / std).astype(np.float32), W1, b1, w2, b2)

def c_arrays(name, model, thr, comment):
    mean, iscale, W1, b1, w2, b2 = model
    f = lambda a: ", ".join("%.8gf" % v for v in np.ravel(a))
    nin = len(mean); nhid = len(b1)
    s = "// %s\n" % comment
    s += "static const float %s_mean[%d] = {%s};\n" % (name, nin, f(mean))
    s += "static const float %s_iscale[%d] = {%s};\n" % (name, nin, f(iscale))
    s += "static const float %s_w1[%d] = {%s};\n" % (name, nin * nhid, f(W1))
    s += "static const float %s_b1[%d] = {%s};\n" % (name, nhid, f(b1))
    s += "static const float %s_w2[%d] = {%s};\n" % (name, nhid, f(w2))
    s += "static const NnMlp %s = {%d, %d, %s_mean, %s_iscale, %s_w1, %s_b1, %s_w2, %.8gf, %.6gf};\n" % (
        name, nin, nhid, name, name, name, name, name, b2, thr)
    return s

if __name__ == "__main__":
    d = np.load(sys.argv[1]); name = sys.argv[2]; nhid = int(sys.argv[3]); out = sys.argv[4]
    X = d["X"].astype(np.float64); y = d["y"].astype(int)
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.25, random_state=3, stratify=y)
    clf, mean, std = fit(Xtr, ytr, nhid)
    model = export(clf, mean, std)
    p = prob(model, Xte)
    from sklearn.metrics import roc_auc_score
    print("test AUC %.4f  n=%d pos=%d" % (roc_auc_score(yte, p), len(yte), yte.sum()))
    np.savez(out + ".npz", mean=model[0], iscale=model[1], W1=model[2], b1=model[3], w2=model[4], b2=model[5])
