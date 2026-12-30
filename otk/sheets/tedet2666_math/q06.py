"""ข้อ 6 — 20 minutes and 110 seconds. The answer is the option number.

``check`` adds seconds; w is the time in the queue."""
PARAMS = {'w': (11, 40)}
ANSWER = 2
VARIANTS = [{'w': (12, 40)}]


def solve(w=(11, 40)):
    s = 60 * (w[0] + 5 + 4) + w[1] + 55 + 15
    return ((20, 50), (21, 50), (22, 50), (23, 50), (24, 50)).index((s // 60, s % 60)) + 1


def check(w=(11, 40)):
    m = s = 0
    for a, b in (w, (5, 55), (4, 15)):
        m, s = m + a, s + b
        if s >= 60:
            m, s = m + 1, s - 60
    return m - 19 if s == 50 and 20 <= m <= 24 else None

