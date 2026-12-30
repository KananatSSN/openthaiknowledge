"""Q58: plants send sucrose through the sieve tubes (ค)."""

PICTURE = {
    'travel': 'sucrose',
    'store': 'starch',
    'leaves': 'triose',
    'fuel': 'glucose',
}
# carbohydrate: what it is and does
FACTS = {
    'triose': 'three carbons, leaves the chloroplast',
    'glucose': 'one ring, fuel of respiration',
    'sucrose': 'two rings, travels in the sieve tubes',
    'starch': 'long chain, kept as a store',
}
WANTED = {
    'travel': lambda f: "sieve tubes" in f,
    'store': lambda f: "store" in f,
    'leaves': lambda f: "chloroplast" in f,
    'fuel': lambda f: "respiration" in f,
}


def solve(case='travel', parts=('triose', 'glucose', 'sucrose', 'starch')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='travel', parts=('triose', 'glucose', 'sucrose', 'starch')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The options that travel in the sieve tubes."""
    travel = {name for name, work in FACTS.items() if "sieve tubes" in work}
    options = {"ก": {"triose"}, "ข": {"glucose"}, "ค": {"sucrose"}, "ง": {"triose", "glucose", "sucrose"}}
    return [mark for mark, names in options.items() if names == travel]


PARAMS = {"case": 'travel', "parts": ('triose', 'glucose', 'sucrose', 'starch')}
VARIANTS = [{"case": c, "parts": ('sucrose', 'triose', 'starch', 'glucose')} for c in PICTURE if c != 'travel']
ANSWER = solve(**PARAMS)
