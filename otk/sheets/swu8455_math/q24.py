"""ข้อ 24 — after the four moves 10/12 × 2/4 × 8/10 × 2/8 = 1/12 of the way is left; 50 cm is that twelfth, so the whole way is 600 cm =
6.00 m (option 1).

The answer is the whole distance in metres, as the key reads it. ``check`` walks the snail."""

from fractions import Fraction

PARAMS = {'moves': ((2, 12), (2, 4), (2, 10), (6, 8)), 'left': 50}
ANSWER = 6.0
VARIANTS = [{'left': 25}, {'moves': ((2, 12), (2, 4), (2, 10))}, {'left': 100}]
TOL = 1e-9
NOTE = 'The key takes the whole route (including the last 50 cm) as the distance asked.'


def solve(moves=((2, 12), (2, 4), (2, 10), (6, 8)), left=50):
    rest = Fraction(1)
    for a, b in moves:
        rest *= 1 - Fraction(a, b)
    return float(left / rest / 100)


def check(moves=((2, 12), (2, 4), (2, 10), (6, 8)), left=50):
    for D in range(1, 10 ** 5):
        x = Fraction(D)
        for a, b in moves:
            x -= x * a / b
        if x == left:
            return D / 100
    return None
