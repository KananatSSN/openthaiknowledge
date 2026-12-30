"""Q56: water is the electron donor of photosynthesis (ก)."""

PICTURE = {
    'donor': 'water',
    'taker': 'carrier',
    'atp': 'atp',
    'again': 'second',
}
# part: what happens there
FACTS = {
    'water': 'water is split and gives its electrons',
    'second': 'light lifts the electrons again',
    'carrier': 'NADP+ takes the electrons',
    'atp': 'protons flow back and ATP is made',
}
WANTED = {
    'donor': lambda f: "gives its electrons" in f,
    'taker': lambda f: "takes" in f,
    'atp': lambda f: "ATP" in f,
    'again': lambda f: "again" in f,
}


def solve(case='donor', parts=('water', 'second', 'carrier', 'atp')):
    return parts.index(PICTURE[case]) + 1


def check(case='donor', parts=('water', 'second', 'carrier', 'atp')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """What water does in photosynthesis."""
    role = "donor" if "gives its electrons" in FACTS["water"] else "other"
    return [mark for mark, name in {"ก": "donor", "ข": "acceptor", "ค": "carrier", "ง": "medium"}.items() if name == role]


PARAMS = {"case": 'donor', "parts": ('water', 'second', 'carrier', 'atp')}
VARIANTS = [{"case": c, "parts": ('carrier', 'water', 'atp', 'second')} for c in PICTURE if c != 'donor']
ANSWER = solve(**PARAMS)
