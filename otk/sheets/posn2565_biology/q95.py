"""Q95: acromegaly comes from too much growth hormone from the front pituitary (ข)."""

PICTURE = {
    'late': 'acromegaly',
    'early': 'giant',
    'low': 'dwarf',
    'well': 'normal',
}
# person: growth hormone at ages 5, 15, 30 and 45, where 1 is normal
FACTS = {
    'normal': ((5, 1.0), (15, 1.0), (30, 1.0), (45, 1.0)),
    'giant': ((5, 2.3), (15, 2.4), (30, 1.1), (45, 1.0)),
    'acromegaly': ((5, 1.0), (15, 1.0), (30, 2.1), (45, 2.4)),
    'dwarf': ((5, 0.25), (15, 0.25), (30, 0.3), (45, 0.3)),
}
WANTED = {
    'late': lambda f: f[0][1] == 1 and f[-1][1] > 1.5,
    'early': lambda f: f[0][1] > 1.5,
    'low': lambda f: max(v for _, v in f) < 0.8,
    'well': lambda f: all(v == 1 for _, v in f),
}


def solve(case='late', parts=('normal', 'giant', 'acromegaly', 'dwarf')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='late', parts=('normal', 'giant', 'acromegaly', 'dwarf')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """A disease of too much hormone from the front lobe: (gland, amount)."""
    options = {"ก": ("front pituitary", "little"), "ข": ("front pituitary", "much"), "ค": ("back pituitary", "little"), "ง": ("thyroid", "little")}
    return [mark for mark, cause in options.items() if cause == ("front pituitary", "much")]


PARAMS = {"case": 'late', "parts": ('normal', 'giant', 'acromegaly', 'dwarf')}
VARIANTS = [{"case": c, "parts": ('acromegaly', 'normal', 'dwarf', 'giant')} for c in PICTURE if c != 'late']
ANSWER = solve(**PARAMS)
