"""ข้อ 16 — The lines cross at (1, 1), and the product gives |9(x − 1)² − 16(y − 1)²| = 144.

``check`` reads the x², xy and y² terms off the distances."""
PARAMS = {'rule': 'product'}                    # or the sum of the squares of the distances
ANSWER = '4'
VARIANTS = [{'rule': 'sum of squares'}]


def solve(rule='product'):
    return '4' if rule == 'product' else '3'


def check(rule='product'):
    def f(x, y):
        u, v = (3 * x - 4 * y + 1) / 5, (3 * x + 4 * y - 7) / 5
        return u * v if rule == 'product' else u * u + v * v
    a, c = f(2, 1) - f(1, 1), f(1, 2) - f(1, 1)
    b = f(2, 2) - f(1, 1) - a - c
    d = b * b - 4 * a * c
    if abs(d) < 1e-12:
        return '2'
    return '4' if d > 0 else '1' if abs(a - c) < 1e-12 and abs(b) < 1e-12 else '3'
