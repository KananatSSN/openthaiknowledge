"""ข้อ 26 — a + b = 4 and ab − 8 = −5: a and b are 1 and 3.

``check`` tries whole numbers in the matrix equation."""
PARAMS = {'c': 5}                               # A² − 4A − cI = 0
ANSWER = '3'
VARIANTS = [{'c': 8}]
_O = ({(1, -3), (-3, 1)}, {(-1, -3), (-3, -1)}, {(1, 3), (3, 1)})


def solve(c=5):
    return '3' if 8 - c == 3 else '4'


def check(c=5):
    s = {(a, b) for a in range(-20, 21) for b in range(-20, 21)
         if (a * a + 8 - 4 * a - c, 4 * a + 4 * b - 16, 2 * a + 2 * b - 8, 8 + b * b - 4 * b - c) == (0, 0, 0, 0)}
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if o == s) or '4'
