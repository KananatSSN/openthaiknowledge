"""ข้อ 24 — The games are independent. Neither event happens with probability 0.1 = 0.3(1 − s), so s = 2/3 = 0.67, whatever happened in basketball.

``check`` divides P(both) by P(Vasu wins in basketball) after finding s by bisection."""
PARAMS = {'either': 0.9}
ANSWER = 0.67
VARIANTS = [{'either': 0.85}]


def solve(either=0.9):
    return round(1 - (1 - either) / 0.3, 2)


def check(either=0.9):
    lo, hi = 0.0, 1.0
    for _ in range(60):
        s = (lo + hi) / 2
        both = s * 0.7
        lo, hi = (s, hi) if s + 0.7 - both < either else (lo, s)
    return round(lo * 0.7 / 0.7, 2)
