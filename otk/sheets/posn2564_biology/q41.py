"""Q41: Trichonympha and its termite help each other; it is no parasite (ค is the false claim)."""

PICTURE = {
    'partner': 'termite',
    'mass': 'slime',
    'colony': 'volvox',
    'glass': 'diatom',
}
# protist: what it is like
FACTS = {
    'slime': 'a creeping mass with many nuclei and no walls',
    'volvox': 'a ball of many green cells',
    'termite': 'digests wood inside a termite and is fed in return',
    'diatom': 'a glass box with brown pigment',
}
WANTED = {
    'partner': lambda f: "in return" in f,
    'mass': lambda f: "many nuclei" in f,
    'colony': lambda f: "ball" in f,
    'glass': lambda f: "glass" in f,
}


def solve(case='partner', parts=('slime', 'volvox', 'termite', 'diatom')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='partner', parts=('slime', 'volvox', 'termite', 'diatom')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Which claim about protists is false."""
    claims = {"ก": "many nuclei" in FACTS["slime"], "ข": "many green cells" in FACTS["volvox"],
              "ค": "in return" not in FACTS["termite"], "ง": "pigment" in FACTS["diatom"]}
    return [mark for mark, holds in claims.items() if not holds]


PARAMS = {"case": 'partner', "parts": ('slime', 'volvox', 'termite', 'diatom')}
VARIANTS = [{"case": c, "parts": ('termite', 'slime', 'diatom', 'volvox')} for c in PICTURE if c != 'partner']
ANSWER = solve(**PARAMS)
