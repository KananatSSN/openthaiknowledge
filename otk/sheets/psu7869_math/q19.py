"""ข้อ 19 — 505 m + 125,000 mm + 2,500 cm = 505 + 125 + 25 = 655 m = 0.655 km.

The answer is OC in km. ``check`` converts everything to millimetres."""

PARAMS = {'m': 505, 'mm': 125000, 'cm': 2500}
ANSWER = 0.655
VARIANTS = [{'m': 1000}, {'cm': 100}, {'mm': 5000, 'cm': 7000}]
TOL = 1e-12


def solve(m=505, mm=125000, cm=2500):
    return m / 1000 + mm / 1000000 + cm / 100000


def check(m=505, mm=125000, cm=2500):
    return (m * 1000 + mm + cm * 10) / 1000000
