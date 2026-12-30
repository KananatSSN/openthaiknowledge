"""ข้อ 12 — A = 1, B = 2, C = 3, D = 4, E = 7, F = 6, G = 11, H = 8: f < e < h < g.

``check`` searches all values; last is the 19."""
PARAMS = {'last': 19}
ANSWER = 'f < e < h < g'
VARIANTS = [{'last': 25}]


def solve(last=19):
    v = {'e': 7, 'f': 6, 'g': 11, 'h': last - 11}
    return ' < '.join(sorted(v, key=v.get))


def check(last=19):
    found = set()
    for a in range(1, 3):
        seq = [a]
        for s in (3, 5, 7, 11, 13, 17, last):
            seq.append(s - seq[-1])
        if min(seq) >= 1 and seq[0] < seq[1]:
            found.add(' < '.join(k for _, k in sorted(zip(seq[4:], 'efgh'))))
    assert len(found) == 1
    return found.pop()
