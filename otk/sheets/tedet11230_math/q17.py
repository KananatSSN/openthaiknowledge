"""ข้อ 17 — (2 · 100)². The answer is the option number.

``check`` adds the rings of the pattern; o lists the options."""
PARAMS = {'o': (10000, 14400, 22500, 40000, 44100)}
ANSWER = 4
VARIANTS = [{'o': (10000, 40000, 22500, 14400, 44100)}]


def solve(o=(10000, 14400, 22500, 40000, 44100)):
    return o.index((2 * 100) ** 2) + 1


def check(o=(10000, 14400, 22500, 40000, 44100)):
    total = 0
    for k in range(1, 101):
        side = 2 * k
        total += 4 * (side - 1)                  # the new ring
    return next(k for k, v in enumerate(o, 1) if v == total)

