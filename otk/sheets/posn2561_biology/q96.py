"""Q96: the kidney never makes red cells (ก)."""

PICTURE = {
    'never': 'kidney',
    'chief': 'liver',
    'life': 'marrow',
    'helper': 'spleen',
}
# organ: (name, makes red cells before birth?, note)
FACTS = {
    'liver': ('liver', True, 'chief maker in the middle months'),
    'spleen': ('spleen', True, 'helps for a few months'),
    'marrow': ('bone marrow', True, 'takes over and goes on for life'),
    'kidney': ('kidney', False, 'makes urine'),
}
WANTED = {
    'never': lambda f: not f[1],
    'chief': lambda f: "chief" in f[2],
    'life': lambda f: "life" in f[2],
    'helper': lambda f: "helps" in f[2],
}


def solve(case='never', parts=('liver', 'spleen', 'marrow', 'kidney')):
    return parts.index(PICTURE[case]) + 1


def check(case='never', parts=('liver', 'spleen', 'marrow', 'kidney')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The organ that makes no red cells before birth."""
    options = {"ก": "kidney", "ข": "spleen", "ค": "marrow", "ง": "liver"}
    return [mark for mark, organ in options.items() if not FACTS[organ][1]]


PARAMS = {"case": 'never', "parts": ('liver', 'spleen', 'marrow', 'kidney')}
VARIANTS = [{"case": c, "parts": ('marrow', 'liver', 'kidney', 'spleen')} for c in PICTURE if c != 'never']
ANSWER = solve(**PARAMS)
