"""Q13: a man has one X, so a single recessive allele on it always shows (ค)."""

PICTURE = {
    'one_enough': 'son_shows',
    'carrier': 'carrier',
    'daughter': 'daughter_shows',
    'clear': 'son_clear',
}
# person: alleles on (first X, second X or None for a Y)
FACTS = {
    'son_shows': ('a', None),
    'carrier': ('A', 'a'),
    'daughter_shows': ('a', 'a'),
    'son_clear': ('A', None),
}
WANTED = {
    'one_enough': lambda f: f == ("a", None),
    'carrier': lambda f: set(f) == {"A", "a"},
    'daughter': lambda f: f == ("a", "a"),
    'clear': lambda f: f == ("A", None),
}


def solve(case='one_enough', parts=('son_shows', 'carrier', 'daughter_shows', 'son_clear')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='one_enough', parts=('son_shows', 'carrier', 'daughter_shows', 'son_clear')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Why the trait is commoner in men."""
    shows = {name: all(x == "a" for x in alleles if x) for name, alleles in FACTS.items()}
    claims = {"ก": False, "ข": False, "ค": shows["son_shows"] and not shows["carrier"], "ง": False}  # the Y carries no copy
    return [mark for mark, true in claims.items() if true]


PARAMS = {"case": 'one_enough', "parts": ('son_shows', 'carrier', 'daughter_shows', 'son_clear')}
VARIANTS = [{"case": c, "parts": ('daughter_shows', 'son_shows', 'son_clear', 'carrier')} for c in PICTURE if c != 'one_enough']
ANSWER = solve(**PARAMS)
