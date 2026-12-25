"""ข้อ 45 — 3 + a runs over 4, 5, 6, 7, 8. For 4 and 8 all 25 pairs (b, c) work; for 6 the exponent bᶜ must be at least 2,
b ≥ 2: 20 pairs; odd bases never. 25 + 25 + 20 = 70.

S = {1, …, n} and 3 is ``add``. ``check`` computes each power modulo 4."""
PARAMS = {'n': 5, 'add': 3}
ANSWER = 70
VARIANTS = [{'n': 4}, {'n': 6}, {'add': 1}]


def solve(n, add):
    bases = range(add + 1, add + n + 1)
    fours = sum(v % 4 == 0 for v in bases)
    twos = sum(v % 4 == 2 for v in bases)
    return fours * n * n + twos * (n - 1) * n


def check(n, add):
    S = range(1, n + 1)
    return sum(pow(add + a, b ** c, 4) == 0 for a in S for b in S for c in S)
