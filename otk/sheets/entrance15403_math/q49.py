"""ข้อ 49 — The means are 15.2/0.47 = 32.3 and 14.5/0.58 = 25. A pass needs 62.7 marks in ก. but only 54 in ข.

``check`` compares cross products and looks for a pass below 62."""
PARAMS = {'v': (47, 58)}                        # the coefficients in per cent
ANSWER = '3'
VARIANTS = [{'v': (70, 58)}]


def solve(v=(47, 58)):
    a, b = 1520 / v[0], 1450 / v[1]
    return '3' if a > b + 1 else '1' if b > a + 1 else '2'


def check(v=(47, 58)):
    d = 152 * v[1] - 145 * v[0]                 # the sign of 15.2/v₁ − 14.5/v₂
    low = min(1520 / v[0] + 2 * 15.2, 1450 / v[1] + 2 * 14.5)
    if low >= 62:
        return '4'
    return '3' if d > 0 else '1' if d < 0 else '2'
