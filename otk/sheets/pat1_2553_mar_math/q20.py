"""ข้อ 20 — ก is always true. P(B − A) = 1 − 0.7 = 0.3, P(A ∩ B) = 0.3 and P(A − B) = 0.2, not 0.4: ข is wrong.

The values are tenths. The answer is (ก, ข). ``check`` builds 10 equal outcomes."""
PARAMS = {'a': 5, 'b': 6, 'cover': 7, 'claim': 4}
ANSWER = (True, False)
VARIANTS = [{'claim': 2}, {'a': 4, 'cover': 6, 'claim': 2}, {'b': 3, 'cover': 9}]


def solve(a, b, cover, claim):
    return True, a - (b - (10 - cover)) == claim


def check(a, b, cover, claim):
    U = set(range(10))
    B = set(range(b))
    A = set(range(10 - cover, 10 - cover + a))            # leaves 10 − cover of B outside
    assert len(A | (U - B)) == cover and len(A) == a
    return len(A) == len(A & B) + len(A - B), len(A - B) == claim
