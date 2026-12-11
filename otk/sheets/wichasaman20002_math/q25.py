"""ข้อ 25 — 21(120 − n) + 27n = 25 · 120 gives 6n = 480, n = 80, in [79, 81].

The answer is the option interval [lo, hi] holding n. ``check`` tries every n."""

from fractions import Fraction

OPTIONS = ((70, 72), (73, 75), (76, 78), (79, 81), (82, 84))
PARAMS = {'N': 120, 'mean': 25, 'men': 21, 'women': 27}
ANSWER = (79, 81)
VARIANTS = [{'mean': Fraction(49, 2)}, {'N': 150, 'mean': Fraction(367, 15), 'men': 22}, {'N': 90, 'mean': Fraction(77, 3)}]


def _pick(n):
    hits = [o for o in OPTIONS if o[0] <= n <= o[1]]
    return hits[0] if len(hits) == 1 else None


def solve(N=120, mean=25, men=21, women=27):
    return _pick(Fraction(N * (mean - men), women - men))


def check(N=120, mean=25, men=21, women=27):
    hits = [n for n in range(N + 1) if Fraction(men * (N - n) + women * n, N) == mean]
    return _pick(hits[0]) if len(hits) == 1 else None
