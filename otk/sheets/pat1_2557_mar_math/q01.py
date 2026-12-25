"""ข้อ 1 — n(A − B) = n(𝒰) − 30 and n(B − A) = n(𝒰) − 18, so n(𝒰) = 2n(𝒰) − 48 + 3 + 8 and n(𝒰) = 37.

``check`` tries the sizes of the two one-set regions."""
PARAMS = {'first': 30, 'second': 18, 'both': 3, 'none': 8}
ANSWER = 37
VARIANTS = [{'first': 25}, {'none': 5}, {'second': 20, 'both': 6}]


def solve(first, second, both, none):
    return first + second - both - none


def check(first, second, both, none):
    found = {a + b + both + none for a in range(100) for b in range(100)
             if b + both + none == first and a + both + none == second}
    return found.pop() if len(found) == 1 else None
