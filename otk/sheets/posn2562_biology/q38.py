"""Q38: a bacterium, like an archaeon, keeps one ring of DNA with no nucleus (ข)."""

PICTURE = {
    'archaeon': 'archaeon',
    'bacterium': 'bacterium',
    'nucleus': 'nucleus',
    'phage': 'phage',
}
# kind: (shape of the DNA, wound on histone-like protein, inside a nucleus)
FACTS = {
    'bacterium': ('one ring', False, False),
    'archaeon': ('one ring', True, False),
    'nucleus': ('several rods', True, True),
    'phage': ('one rod in a coat', False, False),
}
WANTED = {
    'archaeon': lambda f: f[0] == "one ring" and f[1],
    'bacterium': lambda f: f == ("one ring", False, False),
    'nucleus': lambda f: f[2],
    'phage': lambda f: "coat" in f[0],
}


def solve(case='archaeon', parts=('bacterium', 'archaeon', 'nucleus', 'phage')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='archaeon', parts=('bacterium', 'archaeon', 'nucleus', 'phage')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Count shared genome features with an archaeon."""
    options = {"ก": "phage", "ข": "bacterium", "ค": "nucleus", "ง": "nucleus"}      # phage, bacterium, mushroom, Paramecium
    weight = (2, 1, 1)                                      # the ring form counts most
    alike = lambda kind: sum(w for w, a, b in zip(weight, FACTS[kind], FACTS["archaeon"]) if a == b)
    best = max(map(alike, options.values()))
    return [mark for mark, kind in options.items() if alike(kind) == best]


PARAMS = {"case": 'archaeon', "parts": ('bacterium', 'archaeon', 'nucleus', 'phage')}
VARIANTS = [{"case": c, "parts": ('nucleus', 'bacterium', 'phage', 'archaeon')} for c in PICTURE if c != 'archaeon']
ANSWER = solve(**PARAMS)
