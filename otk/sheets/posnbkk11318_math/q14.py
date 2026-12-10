"""ข้อ 14 — the group is N − N/5 − 8N/13 = 12N/65; N must be a multiple of 65, and 20–30 people forces N = 130, a group of 24.

The answer is the group size. ``check`` tries line lengths."""

from fractions import Fraction

PARAMS = {'front': (1, 5), 'back': (8, 13), 'lo': 20, 'hi': 30}
ANSWER = 24
VARIANTS = [{'lo': 40, 'hi': 50}, {'front': (1, 4), 'back': (1, 3), 'lo': 22, 'hi': 27}, {'lo': 70, 'hi': 80}]
NOTE = 'The coach is counted in the group.'


def solve(front=(1, 5), back=(8, 13), lo=20, hi=30):
    import math
    f, b = Fraction(*front), Fraction(*back)
    share = 1 - f - b
    step = math.lcm(f.denominator, b.denominator)
    out = [share * N for N in range(step, 100 * step, step) if lo <= share * N <= hi]
    assert len(out) == 1
    v = out[0]
    return int(v) if v.denominator == 1 else float(v)


def check(front=(1, 5), back=(8, 13), lo=20, hi=30):
    for N in range(1, 10 ** 5):
        if (N * front[0]) % front[1] == 0 and (N * back[0]) % back[1] == 0:
            g = N - N * front[0] // front[1] - N * back[0] // back[1]
            if lo <= g <= hi:
                return g
    return None
