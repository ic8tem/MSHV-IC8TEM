"""Write src/HvDecoderMs/nn_ic8tem_weights.h from the trained models.
usage: export_weights.py out.h jt65_model.npz"""
import os, sys, numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "train"))
from train_mlp import c_arrays

out = sys.argv[1]
names = [("nn_susp_jt65", "JT65 Deep Search decode is false (inputs: qual, u1, u2, u1/u2, nflip, log10 list size, "
          "message with the call in TO RADIO, smoothing, sync, SNR, DT, |DF| from the RX frequency, sync1, sync2)"),
         ]
files = sys.argv[2:]
s = ("/* MSHV-IC8TEM v38 (IC8TEM mod): weights of the networks of nn_ic8tem.cpp, written by tools/nn/export_weights.py\n"
     " * from the training described in tools/nn/README.md.\n"
     " * May be used under the terms of the GNU General Public License (GPL)\n */\n")
ptrs = []
for i, (nm, comment) in enumerate(names):
    if i < len(files) and files[i] != "-":
        d = np.load(files[i])
        model = (d["mean"], d["iscale"], d["W1"], d["b1"], d["w2"], d["b2"])
        s += c_arrays(nm, model, float(d["thr"]), comment)
        ptrs.append("&" + nm)
    else:
        ptrs.append("0")
s += "static const NnMlp *nn_models[NN_MODEL_COUNT] = {%s};\n" % ", ".join(ptrs)
open(out, "w").write(s)
print("written", out, ptrs)
