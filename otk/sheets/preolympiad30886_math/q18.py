"""ข้อ 18 — The amount is 2 short of a multiple of 60: 118 baht, which leaves 6 on division by 7.

``last`` is the final number of people. ``check`` counts every amount."""

PARAMS = {'last': 7}
ANSWER = 6
VARIANTS = [{'last': 8}, {'last': 11}, {'last': 9}]


def solve(last=7):
    return (2 * 60 - 2) % last


def check(last=7):
    amounts = [n for n in range(101, 151) if n % 3 == 1 and n % 4 == 2 and n % 5 == 3]
    assert len(amounts) == 1
    return amounts[0] - last * (amounts[0] // last)
