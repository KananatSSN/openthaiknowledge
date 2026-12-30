"""ข้อ 13 — Baseball comes second with 5. The answer is the option number.

``check`` tests the statements one by one; n lists football, table tennis, basketball and baseball."""
PARAMS = {'n': (9, 2, 2, 5)}
ANSWER = 3
VARIANTS = [{'n': (9, 3, 2, 3)}]


def solve(n=(9, 2, 2, 5)):
    true = (max(n) == n[1], sum(n) == 20, sorted(n)[-2] == n[3] and n.count(n[3]) == 1, n[1] > n[2], False)
    return true.index(True) + 1 if sum(true) == 1 else None


def check(n=(9, 2, 2, 5)):
    foot, table, basket, base = n
    right = []
    if all(table >= v for v in n):
        right.append(1)
    if foot + table + basket + base - 20 == 0:
        right.append(2)
    if [v > base for v in n].count(True) == 1 and [v == base for v in n].count(True) == 1:
        right.append(3)
    if table - basket > 0:
        right.append(4)
    return right[0] if len(right) == 1 else None

