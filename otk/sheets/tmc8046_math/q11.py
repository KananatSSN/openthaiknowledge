"""ข้อ 11 — 2y + 6 · 3y = 20y, so the change is 100 − 20y.

``check`` tests the options for several prices; rulers is the 6."""
PARAMS = {'rulers': 6}
ANSWER = (1,)
VARIANTS = [{'rulers': 5}]


def solve(rulers=6):
    # options 100 − 20y, 1000 − 20y, 1000 − 4y, 100 − 4y as (money, price)
    return tuple(k for k, o in enumerate(((100, 20), (1000, 20), (1000, 4), (100, 4)), 1) if o == (100, 2 + 3 * rulers))


def check(rulers=6):
    good = {1, 2, 3, 4}
    for y in (1, 2, 3, 4):
        change = 100
        for _ in range(2):
            change -= y
        for _ in range(rulers):
            change -= 3 * y
        good &= {k for k, v in enumerate((100 - 20 * y, 1000 - 20 * y, 1000 - 4 * y, 100 - 4 * y), 1) if v == change}
    return tuple(sorted(good))

