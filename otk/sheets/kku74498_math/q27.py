"""ข้อ 27 — (11…1)² with n ones reads 1 2 … n … 2 1 while n ≤ 9; at n = 10 the digit sums carry, so 1111111111² (option 3) is the
first to break the pattern.

The answer is the option. ``solve`` uses the largest digit n ≤ 9; ``check`` squares each option."""

PARAMS = {'options': (8, 9, 10, 11)}
ANSWER = 3
VARIANTS = [{'options': (7, 10, 11, 12)}, {'options': (5, 6, 7, 10)}, {'options': (10, 11, 12, 13)}]


def solve(options=(8, 9, 10, 11)):
    hits = [i + 1 for i, n in enumerate(options) if n == 10]
    return hits[0] if hits else None


def check(options=(8, 9, 10, 11)):
    def fits(n):
        want = "".join(str(k) for k in range(1, n + 1)) + "".join(str(k) for k in range(n - 1, 0, -1))
        return str(int("1" * n) ** 2) == want

    first = next(n for n in range(1, 40) if not fits(n))
    hits = [i + 1 for i, n in enumerate(options) if n == first]
    return hits[0] if hits else None
