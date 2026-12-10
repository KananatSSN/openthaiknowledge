"""ข้อ 14 — f คงที่ = H ทางซ้ายของ x₁, ลดเป็นเส้นตรงถึง 0 ที่ x₂, เพิ่มกลับถึง H ที่ x₃, แล้วคงที่ (H = 1; x = 1, 2, 3).

f′ is 0, then −H/(x₂ − x₁), then H/(x₃ − x₂), then 0, with jumps at the joins. The answer is those four
values: (0, −1, 1, 0). ``check`` takes central differences at the middle of each piece.
"""

PARAMS = {"H": 1.0, "x1": 1.0, "x2": 2.0, "x3": 3.0}
ANSWER = (0.0, -1.0, 1.0, 0.0)
VARIANTS = [{"H": 2.0}, {"x2": 1.5}, {"x1": 0.0, "x3": 4.0}]
TOL = 1e-7
NOTE = "The options are pictures; the answer records the derivative on each piece."


def solve(H=1.0, x1=1.0, x2=2.0, x3=3.0):
    return (0.0, -H / (x2 - x1), H / (x3 - x2), 0.0)


def check(H=1.0, x1=1.0, x2=2.0, x3=3.0):
    def f(x):
        if x <= x1:
            return H
        if x <= x2:
            return H * (x2 - x) / (x2 - x1)
        if x <= x3:
            return H * (x - x2) / (x3 - x2)
        return H

    h = 1e-6
    mids = (x1 - 1, (x1 + x2) / 2, (x2 + x3) / 2, x3 + 1)
    return tuple((f(m + h) - f(m - h)) / (2 * h) for m in mids)
