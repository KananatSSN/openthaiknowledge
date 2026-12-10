"""ข้อ 1 — the long hand on 8 and the short hand just before 8 read 7.40 (option 4).

The clock is given by the number the long hand points at and the number the short hand has passed. The answer is (hours, minutes). ``check`` turns the hands into angles: the minutes from the long hand's angle, the hour from the short hand's angle, which has moved on by half a degree a minute."""

PARAMS = {'long_on': 8, 'short_past': 7}
ANSWER = (7, 40)
VARIANTS = [{'long_on': 3}, {'short_past': 10}, {'long_on': 11, 'short_past': 2}]


def solve(long_on=8, short_past=7):
    return (short_past, 5 * long_on % 60)


def check(long_on=8, short_past=7):
    m_angle = 30 * long_on % 360
    minutes = m_angle // 6
    h_angle = 30 * short_past + minutes / 2
    return (int(h_angle // 30) % 12 or 12, int(minutes))
