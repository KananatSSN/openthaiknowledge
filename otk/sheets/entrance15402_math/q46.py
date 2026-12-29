"""ข้อ 46 — A needs 75 + 2.5·6 = 90 or more, so a B is below 90: only 85.

``check`` finds the standard mark of each option."""
PARAMS = {'z': 2.5}
ANSWER = '1'
VARIANTS = [{'z': 3}]
_O = ((85, 85), (90, 90), (95, 95), (91, 94), (96, 99))


def solve(z=2.5):
    return ', '.join(str(i) for i, (a, b) in enumerate(_O, 1) if b < 75 + z * 6)


def check(z=2.5):
    return ', '.join(str(i) for i, (a, b) in enumerate(_O, 1) if all((x - 75) ** 2 < z * z * 36 for x in range(a, b + 1)))
