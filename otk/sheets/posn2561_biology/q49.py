"""Q49: secondary growth comes from the cambium (ค)."""

PICTURE = {
    'longer': 'tip',
    'thicker': 'cambium',
    'wood': 'wood',
    'cork': 'cork_maker',
}
# part: what it makes or does
FACTS = {
    'tip': 'makes the twig longer',
    'cambium': 'makes wood inwards and food pipes outwards',
    'wood': 'dead pipes that carry water',
    'cork_maker': 'makes cork for the bark',
}
WANTED = {
    'longer': lambda f: "longer" in f,
    'thicker': lambda f: "inwards" in f,
    'wood': lambda f: "water" in f,
    'cork': lambda f: "cork" in f,
}


def solve(case='longer', parts=('tip', 'cambium', 'wood', 'cork_maker')):
    return parts.index(PICTURE[case]) + 1


def check(case='longer', parts=('tip', 'cambium', 'wood', 'cork_maker')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The claim about secondary growth that always holds."""
    thickens = {name for name, job in FACTS.items() if job.startswith("makes") and "longer" not in job}
    claims = {"ก": False, "ข": False, "ค": thickens == {"cambium", "cork_maker"}, "ง": False}
    # ก: some soft-stemmed plants thicken with hardly any wood; ข: a tip still lengthens above; ง: most monocots never thicken.
    return [mark for mark, true in claims.items() if true]


PARAMS = {"case": 'longer', "parts": ('tip', 'cambium', 'wood', 'cork_maker')}
VARIANTS = [{"case": c, "parts": ('wood', 'tip', 'cork_maker', 'cambium')} for c in PICTURE if c != 'longer']
ANSWER = solve(**PARAMS)
