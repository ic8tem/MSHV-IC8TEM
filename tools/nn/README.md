# tools/nn — neural networks of MSHV-IC8TEM

Since 2.76.7-ic8tem.38 MSHV-IC8TEM marks the **JT65 Deep Search decodes that may be false** with an orange
circle with `?` at the right of the message (Decode › *Mark Suspicious Decodes (Neural Network)*). The mark
appears when the Deep Search quality is below 5 (the classic `?` of the Flags column, hidden when two decode
lists are used) or when a small neural network judges the decode false. The decode is never removed.

The network is computed inside MSHV (`src/HvDecoderMs/nn_ic8tem.*`): a multilayer perceptron with 14
standardized inputs, 30 hidden ReLU units (5 networks of 6 units trained with different seeds, merged by
averaging their logits) and a logistic output. The weights are in `src/HvDecoderMs/nn_ic8tem_weights.h`,
written by `train/export_weights.py`. This folder holds what was used to make and check them.

## Inputs (`DecoderMs::Jt65DsSuspicious()` in `src/HvDecoderMs/decoderjt65.cpp`)

| # | input | transform |
|---|---|---|
| 0 | Deep Search quality `qual` | min(qual, 200) |
| 1, 2 | best and second-best normalized score of the winning list part (`hint65()`) | |
| 3 | ratio of the two | min(·, 10) |
| 4 | `nflip` (+1 normal, −1 OOO) | |
| 5 | log10 of the number of list messages | clipped to 3.78–4.48 (training lists) |
| 6 | the message has the call in TO RADIO (list index 1–65) | 0/1 |
| 7 | smoothing used | |
| 8 | sync (`nsync`) | |
| 9 | SNR (dB) | |
| 10 | DT (s) | |
| 11 | \|DF\| from the RX frequency (Hz) | min(·, 200) |
| 12 | `sync1` (5.0000000123985 = candidate forced on the RX frequency, no sync found) | min(·, 30) |
| 13 | `sync2` | log10(max(·, 1)) |

## Data

`jt65/mkjt65clean.cpp` writes the JT65B waveform of a message with the MSHV generator; `jt65/genjt65.py`
shifts it in frequency (analytic signal), delays it, adds slow fading and gaussian noise and writes a 60 s
recording; `jt65/mkset.py` makes a set (jobs and truth). `harness/nnrun.cpp` decodes the recordings through
`DecoderMs`, the engine of the program, with a priori decoding and Deep Search on; built with
`-DNN_EXPERIMENT` (objects from `harness/mkobj.sh`, plus `harness/nnxlog.cpp`) it writes the inputs of every
Deep Search decode to `$NNX_LOG`, and `NNX_QMIN` lowers the Deep Search threshold. `jt65/dsdata.py` labels
each decode with the messages really sent.

| set | list | recordings |
|---|---|---|
| A | 15000 calls | 160 noise, 80 other stations (calls not in the list), 160 list messages −31…−24 dB, DF ±40 Hz, DT −0.5…+3 s |
| B | 3000 | 100 noise, 40 other, 100 list messages as A |
| C | 15000 | 150 noise, 100 other, 350 list messages −30…−26 dB, 60 carriers near the RX frequency |
| D | 5000 | 100 noise, 60 other, 250 list messages −30…−26 dB, 40 carriers |
| E | 15000 | 40 noise, 360 list messages −30…−25 dB: 60% within ±3 Hz of the RX frequency, half with EME delay (DT 2.5 ± 0.3 s) |
| F | 5000 | 30 noise, 270 list messages as E |
| G (test) | 15000 | 120 noise, 40 other, 260 list messages as E, 40 carriers — new seeds, never used for training |

List messages: `IC8TEM call grid` (60%), `CQ call grid` (25%), messages with the call in TO RADIO (15%).
Training used the decodes with quality ≥ 1.5 (shown at the default Deep Search level 95; the data were
collected with the threshold lowered to 1.0): **924 decodes, 298 false and 626 true**.

## Training and threshold (`jt65/train_final.py`)

scikit-learn `MLPClassifier` (Adam, L2 0.01, early stopping), 5 seeds merged. The threshold (0.825) is the
one that, in 5-fold cross-validation, adds no mark on a true decode beyond the classic `?` while marking the
most false ones:

| mark | false decodes marked | true decodes marked |
|---|---|---|
| classic `?` (quality < 5) | 252/298 (84.6%) | 29/626 (4.6%) |
| quality < 5 or network (cross-validation) | 274/298 (91.9%) | 29/626 (4.6%) |

A first training with the DX always spread over ±40 Hz taught the network that a decode from the forced
candidate is false: in EME the DX is often exactly on the RX frequency and too weak to give a sync, so sets E
and F were added (138 true decodes from the forced candidate).

## Test on set G (`jt65/eval_g.py`, harness built with the exported weights)

| mark | false decodes marked | true decodes marked |
|---|---|---|
| classic `?` | 76/84 (90%) | 9/133 (6.8%) |
| orange mark (quality < 5 or network) | 81/84 (96%) | 9/133 (6.8%) |

The decision of the C++ code equals the Python model on all 214 decodes compared. Decodes are identical to
.37 apart from the mark (58 recordings of set G decoded by both, averaging off and on).

## Studies that did not become features

Same harness, `ft8/mkft8r.cpp` (FT8 recordings with start time, fading and carriers), `ft8/ft8msg.py`,
`ft8/evalft8.py`; FT8 decoded in three stages as the program does.

* **FT8 false decodes**: none in 382 periods of noise with AP on (MyCall, DX call and grid set, QSO progress
  0–4). 100 periods with 25–45 stations each (3508 signals, −24…+6 dB): 3052 decoded, 3 false, all already
  marked `?` by the quality rule. Nothing to learn.
* **Q65 false decodes**: none in 20 periods of noise (Q65A-60, AP on) and 240 with averaging on.
* **FT8 candidates in a crowded band**: trying many more candidates (sync threshold 1.33 → 1.15 in every
  stage and pass) gave 3054 decodes instead of 3052 (+0.07%) with +71% decoding time; with 55–80 stations
  per period, DT spread 0.7 s, fading and carriers (49 periods, 3262 signals) 2183 instead of 2184. The
  missed signals are below −20 dB or within 25 Hz of a stronger one. Time per stage and pass in 30 crowded
  periods: stage 1 passes 1–3 38% of the candidate loop (26.5 decodes per period), stage 3 passes 1–3 62%
  (2.9 decodes per period); the candidate loop is 45% of the decoding time. A network that skips candidates
  could save at most about a fifth of the decoding time, in the passes that find the weakest stations.

## Reproducing

Build MSHV once (all objects in `$MSHV_OBJ`, flags in `$MSHV_CXXFLAGS`, Qt in `$QT_LIB`, tree in `$MSHV_SRC`),
then: `EXTRA=-DNN_EXPERIMENT harness/mkobj.sh objx <decoder sources>`, compile `harness/nnxlog.cpp` into
`objx`, `EXTRA=-DNN_EXPERIMENT harness/build.sh harness/nnrun.cpp nnrun objx`; build `jt65/mkjt65clean.cpp`
with `harness/build.sh`; `python3 jt65/mkset.py setA 160 80 160 21 list15k.txt` (see the script for the other
arguments); `NNX_QMIN=1.0 NNX_LOG=setA/feat.log ./nnrun setA/jobs.txt setA/out.txt list15k.txt`;
`python3 jt65/dsdata.py dsA.npz setA`; `python3 jt65/train_final.py jt65f 6 0.01 dsA.npz …`;
`python3 train/export_weights.py src/HvDecoderMs/nn_ic8tem_weights.h jt65f_model.npz`.
Lists: CALL3.TXT of WSJT-X, standard calls without `/`, one call in eight, first 3000/5000/15000.
Training needs Python 3 with numpy, scipy and scikit-learn; MSHV itself needs none of them.
