"""ข้อ 31 — ช่วงที่ f ลดลง: x > 0 except x = 2: [0, 2) ∪ (2, ∞). The answer is ("x>", 0, (2,))."""

from ._curve import grid, slope

PARAMS = {"p": 1.0, "q": 2.0}
ANSWER = ("x>", 0.0, (2.0,))
VARIANTS = [{"p": 3.0}, {"q": 1.0}, {"p": -2.0, "q": 3.0}]
TOL = 1e-2


def solve(p=1.0, q=2.0):
    return ("x>", 0.0, (q,))


def check(p=1.0, q=2.0):
    xs = grid(q)
    down = [x for x in xs if slope(p, q, x) < 0]
    side = "x>" if min(down) > -0.01 else "x<"
    return (side, round(min(down), 2) + 0.0, (q,))
