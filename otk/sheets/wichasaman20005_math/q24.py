"""ข้อ 24 — d = 3 and 121 = 4 + 3(n − 1) gives n = 40. f′(−1) = Σ k(−1)^(k−1) + Σ aₖ = −20 + 40·125/2 = 2480.

``check`` stores f's coefficients and differentiates the coefficient list."""
from fractions import Fraction

PARAMS = {'a1': 4, 'a2': 7, 'an': 121}
ANSWER = 2480
VARIANTS = [{'a1': 1, 'a2': 3, 'an': 39}, {'a1': 2, 'a2': 7, 'an': 97}, {'a1': 5, 'a2': 3, 'an': -35}]


def solve(a1=4, a2=7, an=121):
    d = a2 - a1
    if d == 0 or (an - a1) % d:
        return None
    n = (an - a1) // d + 1
    alt = -n // 2 if n % 2 == 0 else (n + 1) // 2
    return alt + n * (a1 + an) // 2 if n * (a1 + an) % 2 == 0 else alt + Fraction(n * (a1 + an), 2)


def check(a1=4, a2=7, an=121):
    d = a2 - a1
    terms = [a1]
    while terms[-1] != an and len(terms) < 10 ** 4:
        terms.append(terms[-1] + d)
    n = len(terms)
    coef = [0] * (n + 1)              # coef[j] is the coefficient of x^j
    for k, a in enumerate(terms, 1):
        coef[k] += 1
        coef[1] += a
    deriv = [j * coef[j] for j in range(1, n + 1)]     # coefficient of x^(j−1)
    return sum(c * (-1) ** j for j, c in enumerate(deriv))
