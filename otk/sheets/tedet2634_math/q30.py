"""ข้อ 30 — One dot is left out each time.

``check`` picks four dots out of the five; n is the 5."""
PARAMS = {'n': 5}
ANSWER = 5
VARIANTS = [{'n': 6}]


def solve(n=5):
    return n * (n - 1) * (n - 2) * (n - 3) // 24


def check(n=5):
    return sum(bin(m).count('1') == 4 for m in range(2 ** n))
