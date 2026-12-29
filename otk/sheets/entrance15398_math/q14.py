"""ข้อ 14 — Taking logs from the outside in: base a, then b, then c, leaves d.

``check`` puts numbers into the options."""
from math import log

PARAMS = {'tower': 'abcd'}                      # a^(b^(c^d)), or c^(b^(a^d))
ANSWER = '3'
VARIANTS = [{'tower': 'cbad'}]


def solve(tower='abcd'):
    return {'cba': '1', 'dcb': '2', 'abc': '3', 'bcd': '4'}[tower[:3]]


def check(tower='abcd'):
    ok = {'1', '2', '3', '4'}
    for vals in ((2, 1.5, 1.2, 1.7), (1.3, 2, 1.6, 0.9)):
        v = dict(zip('abcd', vals))
        p, q, r, s = (v[ch] for ch in tower)
        x0 = p ** (q ** (r ** s))
        for i, (bases, right) in enumerate((('cba', 'd'), ('dcb', 'a'), ('abc', 'd'), ('bcd', 'a')), 1):
            x = x0
            for ch in bases:
                x = log(x) / log(v[ch]) if x is not None and x > 0 else None
            if x is None or abs(x - v[right]) > 1e-9:
                ok.discard(str(i))
    return ', '.join(sorted(ok))
