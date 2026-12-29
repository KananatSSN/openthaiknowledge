"""ข้อ 34 — g needs −2 ≤ x ≤ 2 and the graphs meet at x = 0 only, so the interval is [−2, 0].

``check`` tests thousandths."""
PARAMS = {'c': 2}                               # f(x) = 2x + c
ANSWER = -2
VARIANTS = [{'c': 4}, {'c': -4}]


def solve(c=2):
    return -2 + (-2 * c + (20 - c * c) ** 0.5) / 5


def check(c=2):
    s = [k / 1000 for k in range(-2000, 2001) if 2 * k / 1000 + c <= (4 - (k / 1000) ** 2) ** 0.5 + 1e-9]
    assert len(s) == round((s[-1] - s[0]) * 1000) + 1
    return s[0] + s[-1]
