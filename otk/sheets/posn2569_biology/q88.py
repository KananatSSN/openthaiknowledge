"""Q88: without ATP the myosin heads stay bound to actin, which is rigor mortis (ข)."""

PICTURE = {
    'dead': 'rigor',
    'lets go': 'released',
    'ready': 'cocked',
    'pulls': 'stroke',
}
# myosin head: (what it carries, on actin?)
FACTS = {
    'rigor': ('nothing', True),
    'released': ('ATP', False),
    'cocked': ('ADP + Pi', False),
    'stroke': ('ADP', True),
}
WANTED = {
    'dead': lambda f: f == ("nothing", True),
    'lets go': lambda f: f[0] == "ATP",
    'ready': lambda f: "Pi" in f[0],
    'pulls': lambda f: f == ("ADP", True),
}


def solve(case='dead', parts=('rigor', 'released', 'cocked', 'stroke')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='dead', parts=('rigor', 'released', 'cocked', 'stroke')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'dead', "parts": ('rigor', 'released', 'cocked', 'stroke')}
VARIANTS = [{"case": c, "parts": ('cocked', 'rigor', 'stroke', 'released')} for c in PICTURE if c != 'dead']
ANSWER = solve(**PARAMS)
