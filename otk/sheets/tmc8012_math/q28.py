"""ข้อ 28 — p² + q² = 50² with p, q = 30, 40 or 14, 48; the least p + q = 62 gives 61 · 62 = 3782.

``check`` adds the odd numbers; last is the 99."""
PARAMS = {'last': 99}
ANSWER = 3782
VARIANTS = [{'last': 49}]


def solve(last=99):
    r = (last + 1) // 2
    s = min(p + q for p in range(1, r) for q in range(1, r) if p * p + q * q == r * r)
    return (s - 1) * s


def check(last=99):
    total, sums = 0, {}
    for m in range(1, last + 1, 2):
        total += m
        sums[total] = m
    best = min(m + sums[total - s] for s, m in sums.items() if total - s in sums)
    return sum(range(2, best + 1, 2))
