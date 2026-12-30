"""Q26: in freezing cold plants change their membrane lipids, they do not cut them down (ง is the false claim)."""

PICTURE = {
    'cold': 'cold',
    'dry': 'drought',
    'wet': 'flood',
    'salt': 'salt',
}
# stress: how the plant answers
FACTS = {
    'drought': 'pores shut',
    'flood': 'air spaces form in the root',
    'salt': 'solutes gather in root cells',
    'cold': 'membrane lipids with more bends',
}
WANTED = {
    'cold': lambda f: "lipids" in f,
    'dry': lambda f: "pores" in f,
    'wet': lambda f: "air" in f,
    'salt': lambda f: "solutes" in f,
}


def solve(case='cold', parts=('drought', 'flood', 'salt', 'cold')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='cold', parts=('drought', 'flood', 'salt', 'cold')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Test each claim against how the plant answers."""
    claims = {"ก": "shut" in FACTS["drought"], "ข": "air spaces" in FACTS["flood"], "ค": "solutes" in FACTS["salt"],
              "ง": "fewer lipids" in FACTS["cold"]}
    return [mark for mark, holds in claims.items() if not holds]


PARAMS = {"case": 'cold', "parts": ('drought', 'flood', 'salt', 'cold')}
VARIANTS = [{"case": c, "parts": ('salt', 'drought', 'cold', 'flood')} for c in PICTURE if c != 'cold']
ANSWER = solve(**PARAMS)
