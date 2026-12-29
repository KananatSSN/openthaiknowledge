"""Q1: the cell membrane bounds the cell, controls passage and links neighbours; dividing up the inside is the work of inner membranes (ค)."""

PICTURE = {
    'bound': 'barrier',
    'control': 'gate',
    'hear': 'signal',
    'neighbour': 'junction',
}
# picture: what the membrane does in it
FACTS = {
    'barrier': 'keeps things out',
    'gate': 'lets chosen things through',
    'signal': 'passes a message in',
    'junction': 'joins two cells',
}
WANTED = {
    'bound': lambda f: "out" in f,
    'control': lambda f: "through" in f,
    'hear': lambda f: "message" in f,
    'neighbour': lambda f: "two cells" in f,
}


def solve(case='bound', parts=('barrier', 'gate', 'signal', 'junction')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='bound', parts=('barrier', 'gate', 'signal', 'junction')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The option holding only work of the surface membrane, never the dividing-up of the inside."""
    inner_only = {"b"}
    options = {"ก": "abc", "ข": "bcd", "ค": "ace", "ง": "bde"}
    return [mark for mark, letters in options.items() if not inner_only & set(letters)]


PARAMS = {"case": 'bound', "parts": ('barrier', 'gate', 'signal', 'junction')}
VARIANTS = [{"case": c, "parts": ('signal', 'barrier', 'junction', 'gate')} for c in PICTURE if c != 'bound']
ANSWER = solve(**PARAMS)
