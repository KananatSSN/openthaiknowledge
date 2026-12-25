"""ข้อ 2 — (x − y)² ≥ y² + 9xy means x ≥ 11y, impossible up to 10: choice 4 is false. The others hold (y = 1, x = 1).

``n`` and ``k`` are the 10 and 9. The answer lists the false sentences. ``check`` runs through all pairs."""
PARAMS = {'n': 10, 'k': 9}
ANSWER = (4,)
VARIANTS = [{'n': 11}, {'k': 8}, {'n': 5}]


def solve(n, k):
    return () if n >= k + 2 else (4,)


def check(n, k):
    U = range(1, n + 1)
    right = (all(x * x != y * y or x == y for x in U for y in U), all(any(x == 1 or x > y * y for y in U) for x in U),
             any(all(x * y <= x + y for y in U) for x in U), any((x - y) ** 2 >= y * y + k * x * y for x in U for y in U))
    return tuple(i for i, r in enumerate(right, 1) if not r)
