"""ข้อ 15 — three 3 cm squares stack to a big square's side, 9 cm. Four big squares and three small: 324 + 27 = 351; each white
triangle is ½·9·9, four of them 162: shaded 189.

The answer is the shaded area. ``check`` counts unit cells of a fine grid."""

PARAMS = {'small': 3, 'k': 3, 'big_n': 4}
ANSWER = 189.0
VARIANTS = [{'small': 2}, {'k': 4}, {'big_n': 3}]
TOL = 0.5


def solve(small=3, k=3, big_n=4):
    s = small * k
    return float(big_n * s * s + k * small * small - big_n * s * s / 2)


def check(small=3, k=3, big_n=4):
    s = small * k
    n = 60
    inside = 0
    for i in range(n):
        for j in range(n):
            x, y = (i + 0.5) * s / n, (j + 0.5) * s / n
            in_white = y <= s * (1 - abs(2 * x / s - 1))        # base on y = 0, apex at (s/2, s)
            inside += not in_white
    big_black = inside * (s / n) ** 2
    return round(big_n * big_black + k * small * small, 6)
