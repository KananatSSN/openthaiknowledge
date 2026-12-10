"""ข้อ 8 — the long hand on 6 and the short hand halfway between 9 and 10 read 9 นาฬิกา 30 นาที (option 2).

The clock is given by the number the long hand points at and the number the short hand has passed. The answer is (hours, minutes). ``check`` turns the hands into angles."""

PARAMS = {'long_on': 6, 'short_past': 9}
ANSWER = (9, 30)
VARIANTS = [{'long_on': 3}, {'short_past': 6}, {'long_on': 9, 'short_past': 10}]


def solve(long_on=6, short_past=9):
    return (short_past, 5 * long_on % 60)


def check(long_on=6, short_past=9):
    minutes = 30 * long_on % 360 // 6
    h_angle = 30 * short_past + minutes / 2
    return (int(h_angle // 30) % 12 or 12, int(minutes))
