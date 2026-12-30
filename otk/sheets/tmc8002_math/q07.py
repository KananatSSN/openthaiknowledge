"""ข้อ 7 — 12 has six sizes r × c, each with 12! arrangements: 6 × 12!. The answer is the factor of 12!.

``check`` lists the shapes; n is the number of elements."""
PARAMS = {'n': 12}
ANSWER = 6
VARIANTS = [{'n': 16}]


def solve(n=12):
    count, m, p = 1, n, 2
    while m > 1:
        e = 0
        while m % p == 0:
            m //= p
            e += 1
        count *= e + 1
        p += 1
    return count


def check(n=12):
    return sum(r * c == n for r in range(1, n + 1) for c in range(1, n + 1))
