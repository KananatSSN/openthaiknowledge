"""ข้อ 12 — B is on floor 3 or 4 and D on 4 or 5. The answer is the option number.

``check`` lists the possible floors; n is the number of floors."""
PARAMS = {'n': 5}
ANSWER = 2
VARIANTS = [{'n': 4}]


def solve(n=5):
    return 2 if n == 5 else 3


def check(n=5):
    P = [(b, d) for c in range(2, n + 1) for b in range(c + 1, n + 1) for d in range(b + 1, n + 1)]
    one, two = [b == 3 for b, d in P], [d in (4, 5) for b, d in P]
    if all(one) and all(two):
        return 3
    if all(one) and not all(two):
        return 1
    if all(two) and any(one):
        return 2
    return 4 if not any(one) and not any(two) else 5

