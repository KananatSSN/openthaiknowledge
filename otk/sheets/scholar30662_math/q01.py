"""ข้อ 1 — The first bracket is A and the second is A′, so the difference is {1, 3, 5}: 3 + 9 + 27 + 81 + 243 = 363.

``check`` builds the set as printed and tests every number."""
PARAMS = {'A': (1, 3, 5)}
ANSWER = 363
VARIANTS = [{'A': (1, 3)}]


def solve(A=(1, 3, 5)):
    return sum(len(A) ** k for k in range(1, 6))


def check(A=(1, 3, 5)):
    U, A, B = set(range(1, 11)), set(A), {1, 2, 3, 4, 5, 9}
    first = U - ((U - A) & (U - (A & B)))
    second = U - ((A | B) & (A | (U - B)))
    allowed = {str(d) for d in first - second}
    return sum(set(str(n)) <= allowed for n in range(1, 100001))
