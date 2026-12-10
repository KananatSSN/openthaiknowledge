"""ข้อ 20 — the pond is 17 × 22 × 5 = 1870 m³, at 500 baht each 935000 baht (option 4).

The answer is the cost. The item asks for the way to compute it; the answer records its value. ``check`` multiplies layer by layer."""

PARAMS = {'w': 17, 'ln': 22, 'd': 5, 'rate': 500}
ANSWER = 935000
VARIANTS = [{'d': 3}, {'rate': 350}, {'w': 8, 'ln': 12, 'd': 2, 'rate': 400}]


def solve(w=17, ln=22, d=5, rate=500):
    return w * ln * d * rate


def check(w=17, ln=22, d=5, rate=500):
    return sum(w * ln for _ in range(d)) * rate
