"""ข้อ 11 — 6 = 4 + 2 is not less. The answer is the option number.

``check`` tests the statements one by one; n lists mango, orange, banana and apple."""
PARAMS = {'n': (8, 4, 6, 2)}
ANSWER = 5
VARIANTS = [{'n': (8, 5, 5, 2)}]


def solve(n=(8, 4, 6, 2)):
    m, r, b, a = n
    true = (min(n) == a, max(n) == m, sum(n) == 20, r == 2 * a, b < r + a)
    return true.index(False) + 1 if sum(true) == 4 else None


def check(n=(8, 4, 6, 2)):
    m, r, b, a = n
    wrong = []
    if any(v < a for v in n):
        wrong.append(1)
    if any(v > m for v in n):
        wrong.append(2)
    if m + r + b + a - 20:
        wrong.append(3)
    if r - a - a:
        wrong.append(4)
    if b - a >= r:
        wrong.append(5)
    return wrong[0] if len(wrong) == 1 else None

