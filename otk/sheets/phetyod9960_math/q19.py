"""ข้อ 19 — The rule gives a geometric sequence of ratio 1/2, whose sum is (1/2)/(1 − 1/2) = 1.

``check`` runs the recurrence."""
PARAMS = {'a2': 0.25}
ANSWER = 1
VARIANTS = [{'a2': 0.3}]


def solve(a2=0.25):
    return 0.5 / (1 - a2 / 0.5)


def check(a2=0.25):
    a, b, total = 0.5, a2, 0.5
    for _ in range(100):
        total += b
        a, b = b, b * b / a
    return total
