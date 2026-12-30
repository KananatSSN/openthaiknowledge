"""ข้อ 26 — The halves of A and C make 360 − 150 − 140 = 70, so B = 360 − 150 − 140.

``check`` works with the triangles AFC, ADC and ABC; f is the angle EFC."""
PARAMS = {'f': 40}
ANSWER = 70
VARIANTS = [{'f': 50}]


def solve(f=40):
    halves = 360 - 150 - (180 - f)
    return 360 - 150 - 2 * halves


def check(f=40):
    afc, adc = f, 180 - 150                   # the two angles at A and C in these triangles
    halves = afc + adc
    return 180 - (halves + afc)

