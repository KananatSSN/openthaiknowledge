"""ข้อ 29 — With s = tens + units the hundreds are s and the thousands 2s ≤ 9, so s = 1, …, 4: 2 + 3 + 4 + 5 = 14.

``check`` tests all numbers with the given number of digits' worth of thousands; top is the largest thousands digit allowed."""
PARAMS = {'top': 9}
ANSWER = 14
VARIANTS = [{'top': 5}]


def solve(top=9):
    return sum(s + 1 for s in range(1, top // 2 + 1))


def check(top=9):
    count = 0
    for n in range(1000, 1000 * (top + 1)):
        a, b, c, d = map(int, str(n))
        count += b == c + d and a == b + c + d
    return count
