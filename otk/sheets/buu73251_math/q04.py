"""ข้อ 4 — ตัวประกอบปริพันธ์ของ (p xy + 4y² + 1)dx + (x² + 2xy)dy = 0 (p = 5): (M_y − N_x)/N = ((p − 2)x + 6y)/(x(x + 2y))
= 3/x when p = 5, so μ = x³. The answer is the power 3. Generally (p − 2)x + 6y over x(x + 2y) is a function of x
alone only when p − 2 = 3; the variants vary the y² and constant terms instead, which leave μ = x³.

``check`` tries μ = xⁿ, n = 0…8, with a finite-difference exactness test.
"""

PARAMS = {"q": 4.0, "r": 1.0}
ANSWER = 3.0
VARIANTS = [{"r": 3.0}, {"r": -2.0}, {"r": 0.0}]


def solve(q=4.0, r=1.0):
    # M_y − N_x = 5x + 2q y − 2x − 2y; with N = x(x + 2y) this is 3/x exactly when q = 4
    return 3.0 if q == 4.0 else None


def check(q=4.0, r=1.0):
    h = 1e-6
    for n in range(9):
        def m(x, y, n=n):
            return x ** n * (5 * x * y + q * y * y + r)

        def nn(x, y, n=n):
            return x ** n * (x * x + 2 * x * y)

        if all(abs((m(x, y + h) - m(x, y - h)) / (2 * h) - (nn(x + h, y) - nn(x - h, y)) / (2 * h)) < 1e-5
               for x, y in ((0.7, 0.3), (1.3, -0.8), (0.4, 1.1))):
            return float(n)
    return None
