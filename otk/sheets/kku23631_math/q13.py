"""ข้อ 13 — the hands' angle is |30h − 5.5m|: 06.35 gives 17.5°, 08.45 gives 7.5°, 14.15 gives 22.5° and 20.40 gives 20°; the smallest is
08.45 (option 2).

The answer is the time. ``solve`` uses the formula; ``check`` turns both hands minute by minute from 00.00."""

PARAMS = {'times': ('06.35', '08.45', '14.15', '20.40')}
ANSWER = "08.45"
VARIANTS = [{'times': ('06.35', '09.50', '14.15', '20.40')}, {'times': ('01.05', '03.15', '05.30', '10.55')}, {'times': ('12.00', '08.45', '14.15', '20.40')}]


def solve(times=('06.35', '08.45', '14.15', '20.40')):
    def ang(t):
        h, m = map(int, t.split("."))
        d = abs(30 * (h % 12) - 5.5 * m)
        return min(d, 360 - d)

    return min(times, key=ang)


def check(times=('06.35', '08.45', '14.15', '20.40')):
    def ang(t):
        h, m = map(int, t.split("."))
        hour, minute = 0.0, 0.0
        for _ in range(60 * h + m):
            hour = (hour + 0.5) % 360
            minute = (minute + 6) % 360
        d = abs(hour - minute)
        return min(d, 360 - d)

    return min(times, key=ang)
