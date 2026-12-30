"""ข้อ 13 — 30 coins of 2 baht give 60 baht, the missing 60 baht are 20 coins of 5 baht: 10 coins of 2 baht.

``check`` tries all numbers; the answer lists the true options, value is the 120."""
PARAMS = {'value': 120}
ANSWER = (1,)
VARIANTS = [{'value': 84}]


def facts(twos, fives):
    return tuple(k for k, ok in enumerate((twos == 10, fives < twos, fives == 8, 5 * fives == 70, 2 * twos == 40), 1) if ok)


def solve(value=120):
    fives = (value - 60) // 3
    return facts(30 - fives, fives)


def check(value=120):
    for twos in range(31):
        if 2 * twos + 5 * (30 - twos) == value:
            return facts(twos, 30 - twos)

