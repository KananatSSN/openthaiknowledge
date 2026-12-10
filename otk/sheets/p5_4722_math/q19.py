"""ข้อ 19 — the line graph is lowest at 04.00 (24 °C) (option 2).

The answer is the time of the lowest reading. ``check`` compares each reading with every other."""

PARAMS = {'times': ['02.00', '04.00', '06.00', '08.00', '10.00'], 'temps': [26, 24, 26, 29, 30]}
ANSWER = "04.00"
VARIANTS = [{'temps': [23, 24, 26, 29, 30]}, {'temps': [26, 27, 25, 29, 30]}, {'temps': [31, 30, 29, 28, 27]}]


def solve(times=['02.00', '04.00', '06.00', '08.00', '10.00'], temps=[26, 24, 26, 29, 30]):
    return times[temps.index(min(temps))]


def check(times=['02.00', '04.00', '06.00', '08.00', '10.00'], temps=[26, 24, 26, 29, 30]):
    for t, v in zip(times, temps):
        if all(v <= w for w in temps):
            return t
    return None
