"""ข้อ 21 — 240 = K + 95 + 120 − 17 − 22 − 20 + 2 gives K = 82; only โขน: 82 − 17 − 22 + 2 = 45.

``check`` takes the students of the other two away from the total."""

PARAMS = {'n': 240, 'dance': 95, 'music': 120, 'kd': 17, 'km': 22, 'dm': 20, 'all3': 2}
ANSWER = 45
VARIANTS = [{'n': 260}, {'dm': 30}, {'dance': 100, 'music': 110}]


def solve(n=240, dance=95, music=120, kd=17, km=22, dm=20, all3=2):
    khon = n - dance - music + kd + km + dm - all3
    return khon - kd - km + all3


def check(n=240, dance=95, music=120, kd=17, km=22, dm=20, all3=2):
    regions = [dance - kd - dm + all3, music - km - dm + all3, kd - all3, km - all3, dm - all3, all3]
    return n - sum(regions)
