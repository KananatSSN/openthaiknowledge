"""ข้อ 6 — |x| − x > 0 for x < 0, while x − |x| is never positive: D_f is not empty and D_g is empty.

``check`` tests a net of numbers; m is a factor before |x| in g."""
PARAMS = {'m': 1}
ANSWER = 'D_f ≠ ∅, D_g = ∅'
VARIANTS = [{'m': 0.5}]


def solve(m=1):
    return 'D_f ≠ ∅, D_g = ∅' if m >= 1 else 'D_f ≠ ∅, D_g ≠ ∅'


def check(m=1):
    net = [k / 8 for k in range(-80, 81)]
    f, g = [x for x in net if abs(x) - x > 0], [x for x in net if x - m * abs(x) > 0]
    return f"D_f {'≠' if f else '='} ∅, D_g {'≠' if g else '='} ∅"
