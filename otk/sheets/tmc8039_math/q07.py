"""ข้อ 7 — The sums end in 3, 2, 9, 0 in turn, so n leaves 2 when divided by 4: 2554.

``check`` adds the powers; end is the last digit."""
PARAMS = {'end': 2}
ANSWER = (2554,)
VARIANTS = [{'end': 9}]


def solve(end=2):
    return tuple(n for n in range(2551, 2556) if (0, 3, 2, 9)[n % 4] == end)


def check(end=2):
    total, power, out = 0, 1, []
    for n in range(1, 2556):
        power = power * 3 % 10
        total = (total + power) % 10
        if n >= 2551 and total == end:
            out.append(n)
    return tuple(out)

