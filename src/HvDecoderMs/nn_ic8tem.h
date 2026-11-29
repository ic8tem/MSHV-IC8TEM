/* MSHV-IC8TEM v38 (IC8TEM mod): small neural networks computed inside MSHV, no external library.
 *  - suspicious decodes: probability that a JT65 Deep Search decode is false; the decode is kept and
 *    only marked in the decode lists (orange circle with '?').
 * Each network is a multilayer perceptron: standardized inputs, one hidden layer (ReLU), one output
 * (logistic). The weights come from training on recordings made with the MSHV generators
 * (scripts and description in tools/nn).
 * May be used under the terms of the GNU General Public License (GPL)
 */
#ifndef NN_IC8TEM_H
#define NN_IC8TEM_H

struct NnMlp
{
    int nin;            // inputs
    int nhid;           // hidden units
    const float *mean;  // input mean
    const float *iscale;// 1/standard deviation of the input
    const float *w1;    // nhid x nin, row major
    const float *b1;    // nhid
    const float *w2;    // nhid
    float b2;
    float thr;          // decision threshold on the output
};

enum NnModelId
{
    NN_SUSP_JT65 = 0,// JT65 Deep Search decode is false
    NN_MODEL_COUNT
};

float NnMlpProb(const NnMlp &m, const float *x);// output 0..1
const NnMlp *NnModel(int id);

// switch of the Decode menu
bool NnMarkSuspicious();
void NnSetMarkSuspicious(bool f);

// marks appended to the flags field of a decode line by the decoders and removed by the decode lists:
// suspicious for the network, suspicious for its low Deep Search quality (the classic '?')
#define NN_SUSP_MARK QChar(0x2047)
#define NN_SUSP_MARK_Q QChar(0x2048)

#endif
