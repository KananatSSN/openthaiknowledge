"""ข้อ 6 — the tangent at −1 gives f(−1) = 1 and f′(−1) = −6, so f = 2x³ + 6x² − 3, highest near by at x = −2.

``check`` tries whole a and b and scans f for a local top."""
PARAMS = {'slope': -6, 'cut': -5, 'k': -3}
ANSWER = 5
VARIANTS = [{'slope': -3, 'cut': -4}, {'k': -5, 'cut': -7}]


def solve(slope=-6, cut=-5, k=-3):
    d = -slope + cut - k                # b − a
    a = slope + 2 * d
    b = a + d
    x = -2 * b / (3 * a)
    return max(k, a * x ** 3 + b * x * x + k)


def check(slope=-6, cut=-5, k=-3):
    a, b = next((a, b) for a in range(-40, 41) for b in range(-40, 41)
                if a and -a + b + k == -slope + cut and 3 * a - 2 * b == slope)
    ys = [(a * i ** 3 + 100 * b * i * i) / 10 ** 6 + k for i in range(-1000, 1001)]
    tops = [y for p, y, q in zip(ys, ys[1:], ys[2:]) if p < y > q]
    return tops[0]
