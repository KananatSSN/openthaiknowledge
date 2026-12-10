"""ข้อ 25 — สามเหลี่ยมที่ล้อมด้วย y = 1 − x/2, y = x + 1, y = c − 2x (c = 4; vertices (0, 1), (1, 2), (2, 0)):
∫₀¹((x + 1) − (1 − x/2))dx + ∫₁²((c − 2x) − (1 − x/2))dx = 3/4 + 3/4 = 3/2.

The paper asks for the integrals only; the answer records their value, 3/2. ``solve`` integrates in closed form between the
meeting points; ``check`` uses the shoelace formula on the vertices.
"""

PARAMS = {"c": 4.0}
ANSWER = 1.5
VARIANTS = [{"c": 7.0}, {"c": 2.5}, {"c": 10.0}]
TOL = 1e-10
NOTE = "The paper asks for the integral expression only; the recorded answer is its value."


def solve(c=4.0):
    x1 = (c - 1) / 3            # x + 1 = c − 2x
    x2 = 2 * (c - 1) / 3        # 1 − x/2 = c − 2x
    left = 0.75 * x1 * x1                                       # ∫₀^{x1} (3x/2)
    right = (c - 1) * (x2 - x1) - 0.75 * (x2 * x2 - x1 * x1)     # ∫ (c − 1 − 3x/2)
    return left + right


def check(c=4.0):
    pts = [(0.0, 1.0), ((c - 1) / 3, (c - 1) / 3 + 1), (2 * (c - 1) / 3, 1 - (c - 1) / 3)]
    s = sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in zip(pts, pts[1:] + pts[:1]))
    return abs(s) / 2
