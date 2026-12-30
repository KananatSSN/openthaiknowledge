"""ข้อ 11 — In 2033 the three are 100 + 24 years together and the baby 8: 132/4 = 33.

``check`` lets the years pass; year is the 2033."""
PARAMS = {'year': 2033}
ANSWER = 33
VARIANTS = [{'year': 2030}]


def solve(year=2033):
    return (100 + 4 * (year - 2025)) / 4


def check(year=2033):
    ages = [42, 40, 18, 0]
    for _ in range(2025, year):
        ages = [a + 1 for a in ages]
    return sum(ages) / len(ages)

