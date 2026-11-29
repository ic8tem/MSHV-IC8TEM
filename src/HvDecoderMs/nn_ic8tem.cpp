/* MSHV-IC8TEM v38 (IC8TEM mod): small neural networks computed inside MSHV, see nn_ic8tem.h
 * May be used under the terms of the GNU General Public License (GPL)
 */
#include "nn_ic8tem.h"
#include <math.h>
#include "nn_ic8tem_weights.h"

float NnMlpProb(const NnMlp &m, const float *x)
{
    float xs[64];
    const int nin = (m.nin < 64) ? m.nin : 64;
    for (int i = 0; i < nin; ++i) xs[i] = (x[i] - m.mean[i])*m.iscale[i];
    float z = m.b2;
    for (int h = 0; h < m.nhid; ++h)
    {
        const float *w = m.w1 + h*m.nin;
        float a = m.b1[h];
        for (int i = 0; i < nin; ++i) a += w[i]*xs[i];
        if (a > 0.0f) z += m.w2[h]*a;// ReLU
    }
    if (z > 30.0f) return 1.0f;
    if (z < -30.0f) return 0.0f;
    return 1.0f/(1.0f + expf(-z));
}

const NnMlp *NnModel(int id)
{
    if (id < 0 || id >= NN_MODEL_COUNT) return 0;
    return nn_models[id];
}

static volatile bool s_nn_mark_susp = true;
bool NnMarkSuspicious() { return s_nn_mark_susp; }
void NnSetMarkSuspicious(bool f) { s_nn_mark_susp = f; }
