"""ข้อ 21 — A geometric sum of 8 terms with first term k and ratio k: k(k⁸ − 1)/(k − 1).

The answer lists the options equal to the sum at k = 2 and k = 3. ``check`` multiplies by k − 1 and compares
coefficients."""

PARAMS = {'terms': 8}
ANSWER = '2'
VARIANTS = [{'terms': 7}, {'terms': 5}]


def solve(terms=8):
    def total(k):
        return sum(k ** i for i in range(1, terms + 1))
    options = (lambda k: k * (k**7 - 1) / (k - 1), lambda k: k * (k**8 - 1) / (k - 1), lambda k: k**8 / (k - 1),
               lambda k: 4 * (k + k**7), lambda k: 4 * (k + k**8))
    return ', '.join(str(i) for i, f in enumerate(options, 1) if all(f(k) == total(k) for k in (2, 3))) or 'ไม่มี'


def check(terms=8):
    def times(poly):                                       # (k − 1) · poly, as {power: coefficient}
        out = {}
        for p, c in poly.items():
            out[p + 1] = out.get(p + 1, 0) + c
            out[p] = out.get(p, 0) - c
        return {p: c for p, c in out.items() if c}
    total = times({i: 1 for i in range(1, terms + 1)})
    options = ({8: 1, 1: -1}, {9: 1, 1: -1}, {8: 1}, times({1: 4, 7: 4}), times({1: 4, 8: 4}))
    return ', '.join(str(i) for i, o in enumerate(options, 1) if o == total) or 'ไม่มี'
