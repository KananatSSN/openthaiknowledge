"""ข้อ 11 — Cooking takes 36%, so cleaning takes 100 − 23 − 12 − 36 = 29% and 0.29 · 360° = 104.4°.

``check`` adds the angles; dust is the 12%."""
PARAMS = {'dust': 12}
ANSWER = 104.4
TOL = 1e-6
VARIANTS = [{'dust': 10}]


def solve(dust=12):
    return (100 - 23 - 4 * dust) * 3.6


def check(dust=12):
    used = 0.0
    for part in (23, dust, dust, dust, dust):
        used += 360 * part / 100
    return 360 - used

