"""ข้อ 8 — From the centre (−2, 3) to (2, 0) the slope is −3/4, so the line has slope 4/3: 4x − 3y + 17 = 0.
((2, 0) is on the circle only with −12 in place of the printed −38; the line does not depend on it.)

``check`` tests the options: through the centre, and square to the radius."""
PARAMS = {'e': -6}                              # the coefficient of y
ANSWER = '3'
VARIANTS = [{'e': 6}]
_O = ((3, -4, 18), (4, 3, -17), (4, -3, 17), (4, -3, -1))


def solve(e=-6):
    k = -e / 2
    p = (4, -k, 4 * 2 + k * k)                  # 4(x + 2) − k(y − k) = 0
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if o == p) or 'ไม่มี'


def check(e=-6):
    h, k = -2, -e / 2
    return ', '.join(str(i) for i, (a, b, c) in enumerate(_O, 1) if a * h + b * k + c == 0 and b * (2 - h) - a * (0 - k) == 0) or 'ไม่มี'
