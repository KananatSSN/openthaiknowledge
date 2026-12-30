"""ข้อ 4 — tx² + m|x| + c ≥ c > 0, so there is no real solution.

``check`` counts zeros and sign changes for several positive t, m, c; s is the sign put before m."""
PARAMS = {'s': 1}
ANSWER = 0
VARIANTS = [{'s': -1}]


def solve(s=1):
    # with −m|x| the number of solutions depends on m² − 4tc
    return 0 if s > 0 else 'ข้อมูลไม่เพียงพอ'


def check(s=1):
    counts = set()
    for t, m, c in ((1, 1, 1), (1, 5, 6), (2, 7, 3), (1, 2, 1), (3, 1, 4)):
        v = [t * (k / 16) ** 2 + s * m * abs(k / 16) + c for k in range(-160, 161)]
        counts.add(sum(a == 0 for a in v) + sum(a * b < 0 for a, b in zip(v, v[1:])))
    return counts.pop() if len(counts) == 1 else 'ข้อมูลไม่เพียงพอ'
