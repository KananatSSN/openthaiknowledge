"""ข้อ 13 — 25 fail, 12 of them in ก., so 13 of 20 in ข.: 65%.

``check`` tries every number."""
PARAMS = {'all_': 50}                           # per cent of the two rooms
ANSWER = 65
VARIANTS = [{'all_': 40}]


def solve(all_=50):
    return (all_ * 50 - 40 * 30) / 20


def check(all_=50):
    r = [n for n in range(21) if 100 * (n + 12) == all_ * 50]
    return 100 * r[0] / 20 if len(r) == 1 else None
