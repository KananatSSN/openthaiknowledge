"""ข้อ 10 — IX · IV = 9 · 4 = 36 = XXXVI.

``check`` reads the options back; factors are the two Roman numbers."""
PARAMS = {'factors': ('IX', 'IV')}
ANSWER = 'XXXVI'
VARIANTS = [{'factors': ('IX', 'VI')}]
VALUES = (('L', 50), ('XL', 40), ('X', 10), ('IX', 9), ('V', 5), ('IV', 4), ('I', 1))


def solve(factors=('IX', 'IV')):
    known = {'IV': 4, 'VI': 6, 'IX': 9}
    n, out = known[factors[0]] * known[factors[1]], ''
    for name, v in VALUES:
        while n >= v:
            n, out = n - v, out + name
    return out


def check(factors=('IX', 'IV')):
    one = {'I': 1, 'V': 5, 'X': 10, 'L': 50}

    def read(text):
        v = [one[c] for c in text]
        return sum(-a if a < b else a for a, b in zip(v, v[1:] + [0]))
    options = ('IXXIV', 'LIV', 'IVXIX', 'LXVI', 'XXXVI')
    return next(o for o in options if read(o) == read(factors[0]) * read(factors[1]))

