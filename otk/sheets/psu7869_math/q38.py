"""ข้อ 38 — the hundreds digit is the tens digit plus 2: 8 (hundreds, tens) pairs, 9 thousands, 10 units: 720.

The answer is the count. ``check`` tests every four-digit number."""

PARAMS = {'gap': 2}
ANSWER = 720
VARIANTS = [{'gap': 1}, {'gap': 5}, {'gap': 0}]


def solve(gap=2):
    return 9 * (10 - gap) * 10


def check(gap=2):
    return sum(1 for n in range(1000, 10000) if (n // 100) % 10 - (n // 10) % 10 == gap)
