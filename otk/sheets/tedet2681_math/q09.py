"""ข้อ 9 — 16 kg a day for one cow, 384 kg for 24.

``check`` milks day by day; m is the 6,144 kg."""
PARAMS = {'m': 6144}
ANSWER = 16
VARIANTS = [{'m': 5376}]


def solve(m=6144):
    return m // (24 * (320 // (4 * 5)))


def check(m=6144):
    got = days = 0
    while got < m:
        got += 24 * 16
        days += 1
    return days if got == m and 16 * 5 * 4 == 320 else None

