"""ข้อ 7 — The sums end in 2, 6, 4, 0 in turn, so n leaves 3 when divided by 4: 2011.

``check`` adds the powers; end is the last digit."""
PARAMS = {'end': 4}
ANSWER = (2011,)
VARIANTS = [{'end': 6}]


def solve(end=4):
    return tuple(n for n in range(2008, 2013) if (0, 2, 6, 4)[n % 4] == end)


def check(end=4):
    total, power, out = 0, 1, []
    for n in range(1, 2013):
        power = power * 2 % 10
        total = (total + power) % 10
        if n >= 2008 and total == end:
            out.append(n)
    return tuple(out)

