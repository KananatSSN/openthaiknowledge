"""Q44: gymnosperms have true roots, stems and leaves (A wrong) and no sori (D wrong), so ค."""

PICTURE = {
    'naked': 'cone',
    'sorus': 'frond',
    'fruit': 'fruit',
    'false_leaf': 'moss',
}
# plant: (has pipes?, what carries the seeds or spores)
FACTS = {
    'cone': (True, 'naked seeds on cone scales'),
    'frond': (True, 'spore dots under the leaf'),
    'fruit': (True, 'seeds inside a fruit'),
    'moss': (False, 'spore case on a stalk'),
}
WANTED = {
    'naked': lambda f: "naked" in f[1],
    'sorus': lambda f: "dots" in f[1],
    'fruit': lambda f: "inside" in f[1],
    'false_leaf': lambda f: not f[0],
}


def solve(case='naked', parts=('cone', 'frond', 'fruit', 'moss')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='naked', parts=('cone', 'frond', 'fruit', 'moss')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The false claims about gymnosperms."""
    pipes, carrier = FACTS["cone"]
    claims = {"A": not pipes, "B": "seeds" in carrier, "C": "fruit" not in carrier, "D": "spore dots" in carrier}
    wrong = {name for name, true in claims.items() if not true}
    options = {"ก": {"A", "B"}, "ข": {"C", "D"}, "ค": {"A", "D"}, "ง": {"B", "C"}}
    return [mark for mark, pair in options.items() if pair == wrong]


PARAMS = {"case": 'naked', "parts": ('cone', 'frond', 'fruit', 'moss')}
VARIANTS = [{"case": c, "parts": ('fruit', 'cone', 'moss', 'frond')} for c in PICTURE if c != 'naked']
ANSWER = solve(**PARAMS)
