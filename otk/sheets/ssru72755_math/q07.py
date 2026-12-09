"""ข้อ 1.7 — ⟨p⟩ is maximal in Z iff p is prime: between 40 and 50, p = 41, 43, 47.

The answer is the tuple of p. ``solve`` uses trial division; ``check`` tests that Z/pZ is a field (every nonzero residue invertible).
"""

PARAMS = {"lo": 40, "hi": 50}
ANSWER = (41, 43, 47)
VARIANTS = [{"lo": 1, "hi": 10}, {"lo": 90, "hi": 100}, {"lo": 20, "hi": 30}]


def solve(lo=40, hi=50):
    return tuple(p for p in range(lo + 1, hi) if p > 1 and all(p % q for q in range(2, int(p ** 0.5) + 1)))


def check(lo=40, hi=50):
    return tuple(p for p in range(lo + 1, hi) if p > 1 and all(any(a * b % p == 1 for b in range(1, p)) for a in range(1, p)))
