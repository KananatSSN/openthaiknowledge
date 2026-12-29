"""ข้อ 14 — A ∗ B = {3, 5, 6, 7, 8, 9} and D = {2, 6, 7, 8, 9, 10, 11}, whose sum is 53.

``check`` keeps the numbers that lie in an odd number of the sets."""
PARAMS = {'C': (2, 3, 5, 10, 11)}
ANSWER = 53
VARIANTS = [{'C': (2, 3, 5, 10, 12)}]
A, B = (2, 3, 4, 6, 7), (2, 4, 5, 8, 9)


def solve(C=PARAMS['C']):
    return sum(set(A) ^ set(B) ^ set(C))


def check(C=PARAMS['C']):
    return sum(n for n in range(100) if ((n in A) + (n in B) + (n in C)) % 2)
