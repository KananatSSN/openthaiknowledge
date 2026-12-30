"""Q28: cytokinin delays the ageing of leaves (ค)."""

PICTURE = {
    'leaf': 'leaf',
    'cutting': 'cutting',
    'dwarf': 'dwarf',
    'seed': 'seed',
}
# picture: (hormone, what it did)
FACTS = {
    'cutting': ('auxin', 'roots grow from the cut stem'),
    'dwarf': ('gibberellin', 'the stem grows long'),
    'leaf': ('cytokinin', 'the leaf stays green'),
    'seed': ('abscisic acid', 'the seed does not sprout'),
}
WANTED = {
    'leaf': lambda f: "green" in f[1],
    'cutting': lambda f: "roots" in f[1],
    'dwarf': lambda f: "long" in f[1],
    'seed': lambda f: "not sprout" in f[1],
}


def solve(case='leaf', parts=('cutting', 'dwarf', 'leaf', 'seed')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='leaf', parts=('cutting', 'dwarf', 'leaf', 'seed')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Each choice claims one effect for one hormone."""
    did = dict(FACTS.values())
    claims = {"ก": "not sprout" not in did["abscisic acid"], "ข": "roots" not in did["auxin"], "ค": "green" in did["cytokinin"], "ง": "long" not in did["gibberellin"]}
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'leaf', "parts": ('cutting', 'dwarf', 'leaf', 'seed')}
VARIANTS = [{"case": c, "parts": ('leaf', 'cutting', 'seed', 'dwarf')} for c in PICTURE if c != 'leaf']
ANSWER = solve(**PARAMS)
