"""ข้อ 24 — The first two cards cannot both fit into the last picture. The answer is the option number.

``check`` lays all three cards in all positions; o lists the options."""
from itertools import product

PARAMS = {'o': ('.XX XXX XX.', '.X. XXX XXX', 'X.X XXX .X.', 'X.. XXX .XX', 'XX. .X. .XX')}
ANSWER = 5
VARIANTS = [{'o': ('.XX XXX XX.', 'XX. .X. .XX', 'X.X XXX .X.', 'X.. XXX .XX', '.X. XXX XXX')}]


CARDS = ('.X. .X. XX.', '..X X.. .X.', '.X. .XX ...')


def cells(text):
    return frozenset((r - 1, c - 1) for r, row in enumerate(text.split()) for c, x in enumerate(row) if x == 'X')


def positions(card):
    out = set()
    for a, b, c, d in ((1, 0, 0, 1), (-1, 0, 0, 1), (1, 0, 0, -1), (-1, 0, 0, -1), (0, 1, 1, 0), (0, -1, 1, 0), (0, 1, -1, 0), (0, -1, -1, 0)):
        out.add(frozenset((a * x + b * y, c * x + d * y) for x, y in cells(card)))
    return out


def solve(o=('.XX XXX XX.', '.X. XXX XXX', 'X.X XXX .X.', 'X.. XXX .XX', 'XX. .X. .XX')):
    made = {a | b | c for a in positions(CARDS[0]) for b in positions(CARDS[1]) for c in positions(CARDS[2])}
    wrong = [k for k, x in enumerate(o, 1) if cells(x) not in made]
    return wrong[0] if len(wrong) == 1 else None


def check(o=('.XX XXX XX.', '.X. XXX XXX', 'X.X XXX .X.', 'X.. XXX .XX', 'XX. .X. .XX')):
    wrong = []
    for k, x in enumerate(o, 1):
        goal = cells(x)
        inside = [[p for p in positions(card) if p <= goal] for card in CARDS]
        if not any(len(goal - a - b - c) == 0 for a, b, c in product(*inside)):
            wrong.append(k)
    return wrong[0] if len(wrong) == 1 else None

