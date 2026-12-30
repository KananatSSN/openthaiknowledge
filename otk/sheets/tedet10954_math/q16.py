"""ข้อ 16 — What depends on the order of the lessons.

``check`` reads the days as pairs of lessons; t lists the lessons of the days, T for Thai and M for mathematics."""
PARAMS = {'t': ['TMAA', 'STTMMP', 'MPPS', 'MTAA', 'TSSMT']}
ANSWER = 234
VARIANTS = [{'t': ['TMAA', 'STMTMP', 'MPPS', 'MTAA', 'TSSMT']}]


def solve(t=['TMAA', 'STTMMP', 'MPPS', 'MTAA', 'TSSMT']):
    follows = [k for k, d in enumerate(t) if 'TM' in d] == [0, 1]
    true = [follows, any('TT' in d for d in t), sum('T' in d and 'M' in d for d in t) == 4]
    return int(''.join(str(k) for k, x in enumerate(true, 2) if x))


def check(t=['TMAA', 'STTMMP', 'MPPS', 'MTAA', 'TSSMT']):
    pairs = [set(zip(d, d[1:])) for d in t]
    true = {2: [k for k, p in enumerate(pairs) if ('T', 'M') in p] == [0, 1], 3: any(('T', 'T') in p for p in pairs), 4: len([d for d in t if {'T', 'M'} <= set(d)]) == 4}
    out = 0
    for k in (2, 3, 4):
        if true[k]:
            out = 10 * out + k
    return out

