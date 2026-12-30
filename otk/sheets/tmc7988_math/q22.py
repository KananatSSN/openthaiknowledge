"""ข้อ 22 — The odd digits leave 0 twice, 1 twice and 2 once: 8 + 8 + 1 + 6 · 4 = 41 numbers, so none of A to D is right.

``check`` lists the numbers; n is the number of digits."""
PARAMS = {'n': 3}
ANSWER = 41
VARIANTS = [{'n': 2}]


def solve(n=3):
    count = [1, 0, 0]
    for _ in range(n):
        count = [sum(count[(r - d) % 3] for d in (1, 3, 5, 7, 9)) for r in range(3)]
    return count[0]


def check(n=3):
    return sum(v % 3 == 0 and set(str(v)) <= set('13579') for v in range(10 ** (n - 1), 10 ** n))

