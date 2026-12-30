"""ข้อ 26 — 63 + 112 + 97.

``check`` writes the numbers as numerals until they match; t lists the numerals."""
PARAMS = {'t': ['LXIII', 'CXII', 'XCVII']}
ANSWER = 272
VARIANTS = [{'t': ['LXIV', 'CXII', 'XCVII']}]


def solve(t=['LXIII', 'CXII', 'XCVII']):
    v = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100}
    total = 0
    for s in t:
        n = [v[c] for c in s] + [0]
        total += sum(-a if a < b else a for a, b in zip(n, n[1:]))
    return total


def check(t=['LXIII', 'CXII', 'XCVII']):
    def roman(n):
        s = ''
        for x, c in ((100, 'C'), (90, 'XC'), (50, 'L'), (40, 'XL'), (10, 'X'), (9, 'IX'), (5, 'V'), (4, 'IV'), (1, 'I')):
            s, n = s + n // x * c, n % x
        return s
    return sum(next(n for n in range(1, 400) if roman(n) == s) for s in t)

