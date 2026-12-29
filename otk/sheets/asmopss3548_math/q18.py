"""ข้อ 18 — The height is 3 m at 1 m and at 5 m, so the top is at 3 m: y = −0.24x² + 1.44x + 1.8 and y(3) = 3.96.

``check`` interpolates through the three points and looks for the largest height."""
PARAMS = {'h': 1.8}
ANSWER = 3.96
VARIANTS = [{'h': 2}]


def solve(h=1.8):
    a = (h - 3) / 5                             # y = 3 + a(x − 1)(x − 5)
    return 3 - 4 * a


def check(h=1.8):
    pts = ((0, h), (1, 3), (5, 3))

    def y(x):
        total = 0
        for i, (p, v) in enumerate(pts):
            for j, (q, _) in enumerate(pts):
                if i != j:
                    v *= (x - q) / (p - q)
            total += v
        return total
    return max(y(k / 100) for k in range(501))
