"""ข้อ 20 — 15,020 cm.

``check`` marks place by place; n is the number of places."""
PARAMS = {'n': 60}
ANSWER = 50
VARIANTS = [{'n': 48}]


def solve(n=60):
    return (n * (230 + 20) + 20 - 20) // (280 + 20)


def check(n=60):
    wide = 20 + sum(230 + 20 for _ in range(n))
    places, used = 0, 20
    while used + 280 + 20 <= wide:
        used += 280 + 20
        places += 1
    return places

