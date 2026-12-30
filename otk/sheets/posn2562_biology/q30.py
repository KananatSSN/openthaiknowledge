"""Q30: hypothalamus, medulla and pons all bear on heartbeat and breathing (ข)."""

PICTURE = {
    'below': 'below',
    'high': 'high',
    'low': 'low',
    'middle': 'middle',
}
# cut: breathing afterwards
FACTS = {
    'high': 'regular',
    'middle': 'long breaths held in',
    'low': 'irregular gasps',
    'below': 'stops',
}
WANTED = {
    'below': lambda f: f == "stops",
    'high': lambda f: f == "regular",
    'low': lambda f: "gasps" in f,
    'middle': lambda f: "held" in f,
}


def solve(case='below', parts=('high', 'middle', 'low', 'below')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='below', parts=('high', 'middle', 'low', 'below')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Structures that change heartbeat or breathing."""
    helps = {4: FACTS["below"] != FACTS["low"], 5: FACTS["low"] != FACTS["high"], 3: True, 1: False, 2: False, 6: False}
    rows = {"ก": {1, 2, 3}, "ข": {3, 4, 5}, "ค": {1, 5, 6}, "ง": {4, 5, 6}}
    return [mark for mark, row in rows.items() if row == {n for n, does in helps.items() if does}]


PARAMS = {"case": 'below', "parts": ('high', 'middle', 'low', 'below')}
VARIANTS = [{"case": c, "parts": ('low', 'high', 'below', 'middle')} for c in PICTURE if c != 'below']
ANSWER = solve(**PARAMS)
