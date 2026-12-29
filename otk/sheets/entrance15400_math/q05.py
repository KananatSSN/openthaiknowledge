"""ข้อ 5 — Rainy mornings N − 6 and rainy evenings N − 5 never share a day, so they add to 7: N = 9.

``check`` counts the kinds of days."""
PARAMS = {'rain': 7}
ANSWER = 9
VARIANTS = [{'rain': 5}]


def solve(rain=7):
    return (rain + 6 + 5) / 2


def check(rain=7):
    r = [m + e + dry for m in range(20) for e in range(20) for dry in range(20) if m + e == rain and e + dry == 6 and m + dry == 5]
    return r[0] if len(r) == 1 else None
