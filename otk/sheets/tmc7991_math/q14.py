"""ข้อ 14 — The parabola lies above the X axis, so c = P(0) > 0 and 1 + t + m + c = P(1) > 0; their product is c + c(t + m + c).

``check`` tests the four expressions for many values; touch = True also allows a parabola that touches the axis."""
PARAMS = {'touch': False}
ANSWER = 'ข'
VARIANTS = [{'touch': True}]


def solve(touch=False):
    # when the parabola may touch the axis, P(0) or P(1) can be 0
    return 'ไม่มี' if touch else 'ข'


def check(touch=False):
    good = [True] * 4
    for i in range(-40, 41):
        for j in range(-40, 81):
            s, c = i / 4, j / 8                                # s = t + m
            d = s * s - 4 * c
            if d < 0 or touch and d == 0:
                rows = (c * (s + c) > 0, c + c * (s + c) > 0, c + c * (s - c) > 0, c * (s - c) > 0)
                good = [p and q for p, q in zip(good, rows)]
    return ', '.join(k for k, ok in zip('กขคง', good) if ok) or 'ไม่มี'
