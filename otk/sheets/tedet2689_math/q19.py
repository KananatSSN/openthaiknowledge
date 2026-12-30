"""ข้อ 19 — 18 kg a day for one horse, 576 kg for 32.

``check`` feeds day by day; f is the 9,216 kg."""
PARAMS = {'f': 9216}
ANSWER = 16
VARIANTS = [{'f': 6912}]


def solve(f=9216):
    return f // (32 * (360 // (5 * 4)))


def check(f=9216):
    eaten = days = 0
    while eaten < f:
        eaten += 8 * 72                        # 8 times 4 horses, 72 kg a day
        days += 1
    return days if eaten == f else None

