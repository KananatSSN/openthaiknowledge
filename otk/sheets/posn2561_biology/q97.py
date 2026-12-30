"""Q97: lymph has less protein than plasma (ง)."""

PICTURE = {
    'lymph': 'lymph',
    'plasma': 'plasma',
    'blood': 'blood',
    'filtrate': 'filtrate',
}
# fluid: (protein in grams per litre, rounded; red cells?)
FACTS = {
    'plasma': (70, False),
    'lymph': (30, False),
    'blood': (70, True),
    'filtrate': (0, False),
}
WANTED = {
    'lymph': lambda f: 0 < f[0] < 50,
    'plasma': lambda f: f == (70, False),
    'blood': lambda f: f[1],
    'filtrate': lambda f: f[0] == 0,
}


def solve(case='lymph', parts=('plasma', 'lymph', 'blood', 'filtrate')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='lymph', parts=('plasma', 'lymph', 'blood', 'filtrate')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The true difference between lymph and plasma."""
    # Small solutes pass capillary walls freely and lymph drains tissue that holds enzymes, so neither fluid lacks them.
    claims = {"ก": False, "ข": False, "ค": False, "ง": FACTS["lymph"][0] < FACTS["plasma"][0]}
    return [mark for mark, true in claims.items() if true]


PARAMS = {"case": 'lymph', "parts": ('plasma', 'lymph', 'blood', 'filtrate')}
VARIANTS = [{"case": c, "parts": ('blood', 'plasma', 'filtrate', 'lymph')} for c in PICTURE if c != 'lymph']
ANSWER = solve(**PARAMS)
