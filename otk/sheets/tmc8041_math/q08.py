"""ข้อ 8 — r₁ gives 2 three partners; r₂ and r₄ are empty and r₃ = {(9, 3)}: three functions, the empty ones included.

``check`` builds the relations; first and second are the two smallest elements of B."""
PARAMS = {'first': 4, 'second': 5}
ANSWER = 3
VARIANTS = [{'first': 1, 'second': 3}]


def solve(first=4, second=5):
    # r₂ stays a function while no element of A exceeds two elements of B; 1 and 3 are both below 4
    return 3 if second >= 4 else 2


def check(first=4, second=5):
    A, B = (2, 3, 4), (first, second, 8, 9, 10)
    r1 = [(a, b) for a in A for b in B if b % a == 0]
    r2 = [(a, b) for a in A for b in B if a > b]
    r3 = [(b, a) for a in A for b in B if b == 3 * a]
    r4 = [(b, a) for a in A for b in B if b * b == a]
    return sum(len({p for p, _ in r}) == len(r) for r in (r1, r2, r3, r4))
