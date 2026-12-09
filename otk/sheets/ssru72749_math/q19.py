"""ข้อ 19 — 11 in Z₆₁*: 11² = 121 ≡ −1, so ∘(11) = 4 and the left cosets number 60/4 = 15.

The answer is the count. ``check`` builds ⟨g⟩ and collects the cosets g'·⟨g⟩.
"""

PARAMS = {"g": 11, "p": 61}
ANSWER = 15
VARIANTS = [{"g": 2}, {"g": 3, "p": 13}, {"g": 4, "p": 7}]


def solve(g=11, p=61):
    n, k = p - 1, 1
    while pow(g, k, p) != 1:
        k += 1
    return n // k


def check(g=11, p=61):
    H, x = set(), 1
    while x not in H:
        H.add(x)
        x = x * g % p
    return len({frozenset(a * h % p for h in H) for a in range(1, p)})
