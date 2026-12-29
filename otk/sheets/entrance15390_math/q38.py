"""ข้อ 38 — all means are 150, so 20 · 9 = 12 · 4 + 8s² and s² = 16.5 for the girls.

``check`` searches for the girls' variance."""
PARAMS = {'boys': 2}                            # the standard deviation of the boys
ANSWER = '1'
VARIANTS = [{'boys': 3}, {'boys': 3.5}]


def solve(boys=2):
    v = (180 - 12 * boys ** 2) / 8
    return '3' if v == boys ** 2 else '1' if v > boys ** 2 else '2'


def check(boys=2):
    # the 12 boys lie at 150 ± boys; find the ± of the 8 girls that makes the class have variance 9
    g = min((k / 1000 for k in range(10000)), key=lambda g: abs(sum([boys ** 2] * 12 + [g * g] * 8) / 20 - 9))
    return '3' if abs(g - boys) < 1e-3 else '1' if g > boys else '2'
