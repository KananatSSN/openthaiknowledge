"""ข้อ 22 — The halves of A and C make 360 − 150 − 145 = 65, so B = 360 − 150 − 130.

``check`` works with the triangles AFC, ADC and ABC; d and f are the angles D and AFC."""
PARAMS = {'d': 150, 'f': 145}
ANSWER = 80
VARIANTS = [{'f': 140}]


def solve(d=150, f=145):
    return 360 - d - 2 * (360 - d - f)


def check(d=150, f=145):
    afc, adc = 180 - f, 180 - d               # the two angles at A and C in these triangles
    halves = afc + adc
    abc = halves + afc                        # BAC + BCA
    return 180 - abc

