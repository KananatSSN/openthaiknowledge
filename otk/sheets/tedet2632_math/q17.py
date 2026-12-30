"""ข้อ 17 — The numbers of corners: 8, 3 and 4.

``check`` reads the values from the figures that have a number; f is the row of figures with a letter."""
PARAMS = {'f': 'OTS'}
ANSWER = 15
VARIANTS = [{'f': 'OHS'}]


def solve(f='OTS'):
    corners = {'T': 3, 'S': 4, 'P': 5, 'H': 6, 'O': 8}
    return sum(corners[ch] for ch in f)


def check(f='OTS'):
    known = dict(zip('PTPHSOH', (5, 3, 5, 6, 4, 8, 6)))
    return sum(known[ch] for ch in f)

