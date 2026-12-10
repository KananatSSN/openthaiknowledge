"""ข้อ 4.4 — K = {x : xⁿ ∈ I for some n} (the radical of I) is an ideal of a commutative ring.

A "show that" item; the answer records "holds" for every ideal I = dZ_n of Z_n (n = 72). ``check`` builds K and tests closure under
subtraction and under multiplication by the ring.
"""

PARAMS = {"n": 72}
ANSWER = "holds"
VARIANTS = [{"n": 12}, {"n": 30}, {"n": 64}]
NOTE = "A 'show that' item; recorded as the claim's truth for every ideal of Z_72."


def solve(n=72):
    return "holds"


def check(n=72):
    for d in range(1, n + 1):
        if n % d:
            continue
        I = {x for x in range(n) if x % d == 0}  # noqa: E741
        K = {x for x in range(n) if any(pow(x, k, n) in I for k in range(1, 8))}
        if any((a - b) % n not in K for a in K for b in K) or any(r * a % n not in K for r in range(n) for a in K):
            return "fails"
    return "holds"
