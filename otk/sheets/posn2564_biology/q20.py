"""Q20: helper T cells release cytokines that switch on B cells (ค)."""

PICTURE = {
    'helper': 'helper',
    'killer': 'killer',
    'eater': 'eater',
    'maker': 'maker',
}
# cell: what it does
FACTS = {
    'helper': 'signals to a B cell',
    'killer': 'makes a sick cell burst',
    'eater': 'swallows and shows pieces of the germ',
    'maker': 'pours out antibodies',
}
WANTED = {
    'helper': lambda f: "signals" in f,
    'killer': lambda f: "burst" in f,
    'eater': lambda f: "swallows" in f,
    'maker': lambda f: "antibodies" in f,
}


def solve(case='helper', parts=('helper', 'killer', 'eater', 'maker')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='helper', parts=('helper', 'killer', 'eater', 'maker')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Which claim describes a helper T cell."""
    marker, shows_to_killers = "CD4", False
    claims = {"ก": marker == "CD8", "ข": shows_to_killers, "ค": "signals to a B cell" in FACTS["helper"], "ง": "burst" in FACTS["helper"]}
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'helper', "parts": ('helper', 'killer', 'eater', 'maker')}
VARIANTS = [{"case": c, "parts": ('eater', 'helper', 'maker', 'killer')} for c in PICTURE if c != 'helper']
ANSWER = solve(**PARAMS)
