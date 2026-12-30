"""ข้อ 14 — 750 + 750 + 600 + 20,000 baht buy 442 units.

``check`` works in satang and buys one unit at a time; f is the number of four-digit prizes 5."""
PARAMS = {'f': 5}
ANSWER = 442
VARIANTS = [{'f': 8}]


def solve(f=5):
    return (1000 * 3 // 4 + 150 * f + 300 * 2 + 20000) // 50


def check(f=5):
    satang = 1000 * 75 + f * 15000 + 2 * 30000 + 2000000
    units = 0
    while satang >= 5000:
        satang -= 5000
        units += 1
    return units

