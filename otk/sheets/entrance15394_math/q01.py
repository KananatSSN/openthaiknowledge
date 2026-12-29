"""ข้อ 1 — A counterexample needs a < bc with a ≥ b and a ≥ c: −1 < 2, −1 ≥ −1 and −1 ≥ −2.

``check`` evaluates the statement for the four triples."""
PARAMS = {'join': 'or'}
ANSWER = '4'
VARIANTS = [{'join': 'and'}]


def solve(join='or'):
    return '4' if join == 'or' else '1, 2, 4'


def check(join='or'):
    T = ((1, 4, 1), (-1, -2, 0), (1, -1, -1), (-1, -1, -2))
    both = any if join == 'or' else all
    return ', '.join(str(i) for i, (a, b, c) in enumerate(T, 1) if a < b * c and not both((a < b, a < c)))
