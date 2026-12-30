"""Q42: the filtrate matches blood in osmolarity, filtering comes first, size and charge matter (ง)."""

PICTURE = {
    'minus': 'minus',
    'small': 'small',
    'plus': 'plus',
    'plain': 'plain',
}
# particle: (radius in nanometres, charge, how many of ten pass)
FACTS = {
    'small': (0.4, 0, 10),
    'plus': (3.0, 1, 7),
    'plain': (3.0, 0, 4),
    'minus': (3.0, -1, 0),
}
WANTED = {
    'minus': lambda f: f[1] < 0,
    'small': lambda f: f[0] < 1,
    'plus': lambda f: f[1] > 0,
    'plain': lambda f: f[1] == 0 and f[0] > 1,
}


def solve(case='minus', parts=('small', 'plus', 'plain', 'minus')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='minus', parts=('small', 'plus', 'plain', 'minus')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Judge the three claims from what passes."""
    by_charge = {charge: share for size, charge, share in FACTS.values() if size > 1}
    true = {1: FACTS["small"][2] == 10,                     # small solutes pass freely, so the osmolarity stays
            2: True, 3: FACTS["small"][2] > FACTS["plain"][2] and by_charge[1] > by_charge[0] > by_charge[-1]}
    rows = {"ก": {1, 2}, "ข": {2, 3}, "ค": {1, 3}, "ง": {1, 2, 3}}
    return [mark for mark, row in rows.items() if row == {n for n, holds in true.items() if holds}]


PARAMS = {"case": 'minus', "parts": ('small', 'plus', 'plain', 'minus')}
VARIANTS = [{"case": c, "parts": ('plain', 'small', 'minus', 'plus')} for c in PICTURE if c != 'minus']
ANSWER = solve(**PARAMS)
