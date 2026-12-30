"""ข้อ 29 — 6,600 ml = 3 · 1,200 + 4 · 750.

``check`` builds up the amounts bottle by bottle; n is the number of people."""
PARAMS = {'n': 20}
ANSWER = 7
VARIANTS = [{'n': 15}]


def solve(n=20):
    need = 330 * n
    return min(a + b + (need - 1200 * a - 750 * b) // 450 for a in range(need // 1200 + 1) for b in range((need - 1200 * a) // 750 + 1) if (need - 1200 * a - 750 * b) % 450 == 0)


def check(n=20):
    reach, bottles = {0}, 0
    while 330 * n not in reach:
        bottles += 1
        reach = {v + b for v in reach for b in (1200, 750, 450) if v + b <= 330 * n}
    return bottles

