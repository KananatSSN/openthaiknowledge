"""Q92: polyploidy comes from failed division, not from blocked gene flow (ง is false)."""

PICTURE = {
    'same': 'same',
    'joined': 'joined',
    'three': 'three',
    'plain': 'plain',
}
# plant: sets of chromosomes (from species 1, from species 2)
FACTS = {
    'plain': (2, 0),
    'three': (3, 0),
    'same': (4, 0),
    'joined': (2, 2),
}
WANTED = {
    'same': lambda f: sum(f) == 4 and 0 in f,
    'joined': lambda f: all(f),
    'three': lambda f: sum(f) == 3,
    'plain': lambda f: sum(f) == 2,
}


def solve(case='same', parts=('plain', 'three', 'same', 'joined')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='same', parts=('plain', 'three', 'same', 'joined')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Test the claims about polyploidy."""
    causes = {"meiosis fails": True, "gene flow stops": False}
    claims = {"ก": True, "ข": True, "ค": causes["meiosis fails"], "ง": causes["gene flow stops"]}
    return [mark for mark, holds in claims.items() if not holds]


PARAMS = {"case": 'same', "parts": ('plain', 'three', 'same', 'joined')}
VARIANTS = [{"case": c, "parts": ('same', 'plain', 'joined', 'three')} for c in PICTURE if c != 'same']
ANSWER = solve(**PARAMS)
