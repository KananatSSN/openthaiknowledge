"""ข้อ 7 — At c after 6, 18, 30, … s and at b after 10, 20, 30, … s.

``check`` watches both second by second; w is the 50 m/s."""
PARAMS = {'w': 50}
ANSWER = 30
VARIANTS = [{'w': 20}]


def solve(w=50):
    half, whole, other = 150 // 25, 300 // 25, 500 // w
    k = 0
    while (half + k * whole) % other:
        k += 1
    return half + k * whole


def check(w=50):
    t = 1
    while (25 * t) % 300 != 150 or (w * t) % 500:
        t += 1
    return t

