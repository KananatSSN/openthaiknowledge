"""ข้อ 7 — all 2⁹ subsets without the 2⁷ that hold neither 1 nor 9.

``check`` lists the subsets as binary numbers."""
PARAMS = {'n': 9, 'named': 2}
ANSWER = 384
VARIANTS = [{'n': 7}, {'named': 3}]


def solve(n=9, named=2):
    return 2 ** n - 2 ** (n - named)


def check(n=9, named=2):
    mask = 2 ** named - 1
    return sum(k & mask != 0 for k in range(2 ** n))
