"""Q27: a root's answer to gravity follows the direction of the signal (ข)."""

PICTURE = {
    'pull': 'pull',
    'warm': 'warm',
    'sun': 'sun',
    'wet': 'wet',
}
# movement: (signal, does its direction depend on the signal's direction)
FACTS = {
    'pull': ('gravity', True),
    'wet': ('water', True),
    'sun': ('light', True),
    'warm': ('warmth', False),
}
WANTED = {
    'pull': lambda f: f[0] == "gravity",
    'warm': lambda f: not f[1],
    'sun': lambda f: f[0] == "light",
    'wet': lambda f: f[0] == "water",
}


def solve(case='pull', parts=('pull', 'wet', 'sun', 'warm')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='pull', parts=('pull', 'wet', 'sun', 'warm')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Test the claims on movements that do or do not follow the signal."""
    flytrap = False
    claims = {"ก": not FACTS["sun"][1], "ข": FACTS["pull"][1], "ค": not FACTS["wet"][1], "ง": flytrap}
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'pull', "parts": ('pull', 'wet', 'sun', 'warm')}
VARIANTS = [{"case": c, "parts": ('sun', 'pull', 'warm', 'wet')} for c in PICTURE if c != 'pull']
ANSWER = solve(**PARAMS)
