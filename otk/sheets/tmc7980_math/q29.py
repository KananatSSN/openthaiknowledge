"""ข้อ 29 — 7ⁿ must end in 3, so n leaves 3 when divided by 4: 2023, …, 2563 are 136 numbers.

``check`` multiplies step by step; r is the added number 17."""
PARAMS = {'r': 17}
ANSWER = 136
VARIANTS = [{'r': 17 * 2}]


def solve(r=17):
    want = -r % 10
    return sum((7, 9, 3, 1)[(n - 1) % 4] == want for n in range(2020, 2564))


def check(r=17):
    unit, count = 1, 0
    for n in range(1, 2564):
        unit = unit * 17 % 10
        count += n >= 2020 and (unit + r) % 10 == 0
    return count
