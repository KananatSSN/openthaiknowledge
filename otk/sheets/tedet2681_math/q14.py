"""ข้อ 14 — Dan won 28 and lost 22, so Mark is at 22 · 5 − 28 · 3.

``check`` uses that every decided game adds 2 steps in total; s is where Dan ends."""
PARAMS = {'s': 74}
ANSWER = 26
VARIANTS = [{'s': 66}]


def solve(s=74):
    won = (s + 3 * 50) // 8
    return abs((50 - won) * 5 - won * 3)


def check(s=74):
    wins = [w for w in range(51) if 5 * w - 3 * (50 - w) == s]
    assert len(wins) == 1
    return abs((75 - 25) * (5 - 3) - s)

