"""ข้อ 11 — The digit sum is odd, so it is 9 (ten numbers) or 27 (999): 11.

``check`` tests all three-digit numbers; m is the 9."""
PARAMS = {'m': 9}
ANSWER = 11
VARIANTS = [{'m': 5}]


def solve(m=9):
    odd = (1, 3, 5, 7, 9)
    return sum((100 * a + 10 * b + c) % m == 0 for a in odd for b in odd for c in odd)


def check(m=9):
    return sum(set(str(n)) <= set('13579') for n in range(100 + -100 % m, 1000, m))

