"""ข้อ 1 — 3x² − 4x − 4 = (3x + 2)(x − 2) < 0 for every x in (1, 2), and Q holds for x > √2. So ก is right; the statement in ข
is true, not false: only ก.

The universe is lo < x < hi (lo > 0) and Q is x² > |x² − c|. ``check`` samples the universe."""
PARAMS = {'lo': 1, 'hi': 2, 'c': 4}
ANSWER = 'ก'
VARIANTS = [{'hi': 3}, {'c': 9}, {'hi': 1.2}]


def solve(lo, hi, c):
    all_p = hi <= 2
    first = not all_p or min(hi, 2) ** 2 > c / 2         # Q is x² > c/2
    second = hi ** 2 > c / 2 and not all_p
    return ('ก' if first else '') + ('ข' if second else '') or 'ไม่มี'


def check(lo, hi, c):
    xs = [lo + (hi - lo) * k / 5000 for k in range(1, 5000)]
    P = [3 * x * x - 4 * x - 4 < 0 for x in xs]
    Q = [x * x > abs(x * x - c) for x in xs]
    first = not all(P) or any(p and q for p, q in zip(P, Q))
    second = not (not any(Q) or all(P))
    return ('ก' if first else '') + ('ข' if second else '') or 'ไม่มี'
