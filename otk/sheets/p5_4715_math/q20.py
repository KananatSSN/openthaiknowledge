"""ข้อ 20 — 15 laps of a 45-m square are 2,700 m = 2 km 700 m (option 1).

The answer is (kilometres, metres). ``check`` walks lap by lap and carries every 1,000 m into a kilometre."""

PARAMS = {'side': 45, 'laps': 15}
ANSWER = (2, 700)
VARIANTS = [{'laps': 12}, {'side': 60}, {'side': 125, 'laps': 8}]


def solve(side=45, laps=15):
    return divmod(4 * side * laps, 1000)


def check(side=45, laps=15):
    km, m = 0, 0
    for _ in range(laps):
        for _ in range(4):
            m += side
            if m >= 1000:
                km, m = km + 1, m - 1000
    return (km, m)
