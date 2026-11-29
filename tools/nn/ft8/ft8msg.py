import random
PFX = ["K","W","N","AA","KB","KD","VE","VA","DL","DK","DJ","DF","DO","G","M","2E","F","EA","EB","I","IK","IZ","IU","IW","IC","HB9","OE","OK","OM","SP","SQ","HA","YO","LZ","UR","UT","RA","RW","UA","R","ES","YL","LY","OH","SM","SA","LA","OZ","PA","PD","ON","EI","CT","EA8","SV","TA","4X","JA","JH","JR","JE","BV","BG","HL","DS","VK","ZL","PY","PU","LU","CE","CX","XE","KH6","KL7","ZS","5B","9A","S5","E7","YU","Z3"]
L = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
def call(rng):
    p = rng.choice(PFX)
    if p[-1].isdigit():
        return p + "".join(rng.choice(L) for _ in range(rng.choice([2,3])))
    return p + str(rng.randint(0,9)) + "".join(rng.choice(L) for _ in range(rng.choice([1,2,3,3])))
def grid(rng):
    return rng.choice("ABCDEFGHIJKLMNOPQR")+rng.choice("ABCDEFGHIJKLMNOPQR")+str(rng.randint(0,9))+str(rng.randint(0,9))
def rpt(rng):
    v = rng.randint(-24, 10)
    return ("+%02d" % v) if v >= 0 else ("-%02d" % -v)
def msg(rng, c1=None, c2=None, g2=None, kind=None):
    c1 = c1 or call(rng); c2 = c2 or call(rng); g2 = g2 or grid(rng)
    kind = kind or rng.choice(["cq","cq","grid","grid","rpt","rrpt","rr73","rr73","73","rrr"])
    if kind == "cq": return "CQ %s %s" % (c2, g2)
    if kind == "grid": return "%s %s %s" % (c1, c2, g2)
    if kind == "rpt": return "%s %s %s" % (c1, c2, rpt(rng))
    if kind == "rrpt": return "%s %s R%s" % (c1, c2, rpt(rng))
    if kind == "rr73": return "%s %s RR73" % (c1, c2)
    if kind == "73": return "%s %s 73" % (c1, c2)
    return "%s %s RRR" % (c1, c2)
