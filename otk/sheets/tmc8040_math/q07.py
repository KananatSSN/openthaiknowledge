"""ข้อ 7 — The units of the sums repeat 7, 6, 9, 0, so n leaves the remainder 2 when divided by 4: 2554.

``check`` adds the units one by one; u is the unit 6."""
PARAMS = {'u': 6}
ANSWER = (2554,)
VARIANTS = [{'u': 9}]


def solve(u=6):
    r = (0, 7, 6, 9).index(u)
    return tuple(n for n in range(2552, 2557) if n % 4 == r)


def check(u=6):
    unit, power, good = 0, 1, []
    for n in range(1, 2557):
        power = power * 7 % 10
        unit = (unit + power) % 10
        if n >= 2552 and unit == u:
            good.append(n)
    return tuple(good)
