"""Q46: the salt gradient, ADH and aldosterone all act on how strong urine is (ง)."""

PICTURE = {
    'strong': 'both',
    'no_hormone': 'no_adh',
    'washed': 'no_salt',
    'none': 'neither',
}
# duct: (kidney salty at depth, ADH present)
FACTS = {
    'both': (True, True),
    'no_adh': (True, False),
    'no_salt': (False, True),
    'neither': (False, False),
}
WANTED = {
    'strong': lambda f: all(f),
    'no_hormone': lambda f: f == (True, False),
    'washed': lambda f: f == (False, True),
    'none': lambda f: not any(f),
}


def solve(case='strong', parts=('both', 'no_adh', 'no_salt', 'neither')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='strong', parts=('both', 'no_adh', 'no_salt', 'neither')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'strong', "parts": ('both', 'no_adh', 'no_salt', 'neither')}
VARIANTS = [{"case": c, "parts": ('no_salt', 'both', 'neither', 'no_adh')} for c in PICTURE if c != 'strong']
ANSWER = solve(**PARAMS)
