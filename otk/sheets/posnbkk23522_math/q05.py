"""ข้อ 5 — S((10ⁿ − 1)³) = 18n, so 18n = 486 gives n = 27.

The answer is n for S(N³) = T. ``check`` cubes the repunits of nines and adds their digits."""

PARAMS = {'T': 486}
ANSWER = 27
VARIANTS = [{'T': 18}, {'T': 900}, {'T': 360}]


def solve(T=486):
    assert T % 18 == 0
    return T // 18


def check(T=486):
    for n in range(1, 200):
        if sum(map(int, str((10 ** n - 1) ** 3))) == T:
            return n
    return None
