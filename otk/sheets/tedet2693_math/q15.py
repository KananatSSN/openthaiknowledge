"""ข้อ 15 — The mean is 440 cm.

``check`` balances the three weeks; h lists the heights."""
PARAMS = {'h': (440, 500, 380)}
ANSWER = 460
VARIANTS = [{'h': (470, 500, 380)}]


def solve(h=(440, 500, 380)):
    return sum(h) // 3 + 20


def check(h=(440, 500, 380)):
    mean = next(m for m in range(1000) if sum(x - m for x in h) == 0)
    return mean + 20

