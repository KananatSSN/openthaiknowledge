"""ข้อ 1 — 2 clouds of smoke and 4 wheels.

``check`` takes the other shapes away; p lists the shapes (c circle, s square, t triangle)."""
PARAMS = {'p': 'ccstsscccct'}
ANSWER = 6
VARIANTS = [{'p': 'cccstsscccct'}]


def solve(p='ccstsscccct'):
    return p.count('c')


def check(p='ccstsscccct'):
    return len(p) - p.count('s') - p.count('t')

