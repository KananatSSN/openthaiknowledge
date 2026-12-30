"""ข้อ 16 — A light coin 1 or 2 contradicts the second weighing, and 3 = 4: coin 9 is heavy.

``check`` tests every coin, heavy and light; right lists the heavier side of the first weighing."""
PARAMS = {'right': (6, 7, 8, 9)}
ANSWER = 9
VARIANTS = [{'right': (6, 7, 8, 11)}]


def solve(right=(6, 7, 8, 9)):
    return (set(right) & {1, 2, 9, 11}).pop()


def check(right=(6, 7, 8, 9)):
    found = set()
    for coin in range(1, 13):
        for w in (0.9, 1.1):
            def side(*c):
                return sum(w if x == coin else 1 for x in c)
            if side(1, 2, 3, 4) < side(*right) - 0.01 and side(1, 2, 9, 11) > side(3, 4, 5, 12) + 0.01 and side(3) == side(4):
                found.add(coin)
    return found.pop() if len(found) == 1 else None

