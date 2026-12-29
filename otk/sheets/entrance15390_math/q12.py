"""ข้อ 12 — (7 − a)(−4 − a) + 30 = 0 gives a = 1 or 2; a > √3 leaves 2.

``check`` tries whole a and tests both points on each line."""
PARAMS = {'big': True}                          # a > tan 60°, or a < tan 60°
ANSWER = '2'
VARIANTS = [{'big': False}]
_O = ((1, -1, 2), (5, -6, 8), (5, -4, 12), (7, -5, 18))


def solve(big=True):
    a = 2 if big else 1
    return ', '.join(str(i) for i, (p, q, r) in enumerate(_O, 1) if p * a + 3 * q + r == 0 and -4 * p - 2 * q + r == 0)


def check(big=True):
    a, = [a for a in range(-50, 51) if (a > 3 ** 0.5) == big
          and (a - 7) ** 2 + 36 + (a + 4) ** 2 + 25 == 11 ** 2 + 1]
    return ', '.join(str(i) for i, (p, q, r) in enumerate(_O, 1) if p * a + q * 3 + r == p * -4 + q * -2 + r == 0)
