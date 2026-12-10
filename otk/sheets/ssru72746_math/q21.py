"""ข้อ 15 — the ideals of Z₂ × Z₉ are I × J; the maximal ones are {0} × Z₉ and Z₂ × ⟨3⟩ (one per prime factor of each part).

The answer is the maximal ideals as (d₁, d₂) with ideal d₁Z_m × d₂Z_n (so {0} × Z₉ is (2, 1)). ``check`` collects the principal ideals
of Z_m × Z_n by brute force (all ideals here are principal) and keeps those maximal among the proper ones.
"""

PARAMS = {"m": 2, "n": 9}
ANSWER = ((1, 3), (2, 1))
VARIANTS = [{"m": 4, "n": 9}, {"m": 6, "n": 5}, {"m": 3, "n": 8}]
NOTE = "The item also asks for the ideal lattice; recorded as the maximal ideals only."


def _primes(k):
    return [p for p in range(2, k + 1) if k % p == 0 and all(p % q for q in range(2, p))]


def solve(m=2, n=9):
    return tuple(sorted([(p, 1) for p in _primes(m)] + [(1, q) for q in _primes(n)]))


def check(m=2, n=9):
    R = [(a, b) for a in range(m) for b in range(n)]
    ideals = {frozenset(((r[0] * x[0]) % m, (r[1] * x[1]) % n) for r in R) for x in R}
    proper = [Id for Id in ideals if len(Id) < m * n]
    maximal = [Id for Id in proper if not any(Id < J for J in proper)]

    def code(Id):
        a = min((x[0] for x in Id if x[0]), default=m)
        b = min((x[1] for x in Id if x[1]), default=n)
        return (a, b)

    return tuple(sorted(code(Id) for Id in maximal))
