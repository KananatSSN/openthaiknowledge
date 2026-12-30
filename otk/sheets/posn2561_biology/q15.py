"""Q15: Bb is bald in men but not in women (ข)."""

def _genotypes(sex, bald):
    """Genotypes that give this head: one B is enough in a man, two are needed in a woman."""
    need = 1 if sex == "man" else 2
    return [g for g in ("BB", "Bb", "bb") if (g.count("B") >= need) == bald]


PICTURE = {
    'BB': 'bald_woman',
    'bb': 'hairy_man',
    'BB_Bb': 'bald_man',
    'Bb_bb': 'hairy_woman',
}
# person: (sex, bald?)
FACTS = {
    'bald_woman': ('woman', True),
    'hairy_man': ('man', False),
    'bald_man': ('man', True),
    'hairy_woman': ('woman', False),
}
WANTED = {
    'BB': lambda f: _genotypes(*f) == ["BB"],
    'bb': lambda f: _genotypes(*f) == ["bb"],
    'BB_Bb': lambda f: _genotypes(*f) == ["BB", "Bb"],
    'Bb_bb': lambda f: _genotypes(*f) == ["Bb", "bb"],
}


def solve(case='BB', parts=('bald_woman', 'hairy_man', 'bald_man', 'hairy_woman')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='BB', parts=('bald_woman', 'hairy_man', 'bald_man', 'hairy_woman')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """True claims about each genotype."""
    bald = {(sex, g): g in _genotypes(sex, True) for sex in ("man", "woman") for g in ("BB", "Bb", "bb")}
    claims = {"ก": bald["man", "BB"] and not bald["woman", "BB"], "ข": bald["man", "Bb"] and not bald["woman", "Bb"], "ค": bald["woman", "bb"] and not bald["man", "bb"]}
    claims["ง"] = all(claims.values())
    return [mark for mark, true in claims.items() if true]


PARAMS = {"case": 'BB', "parts": ('bald_woman', 'hairy_man', 'bald_man', 'hairy_woman')}
VARIANTS = [{"case": c, "parts": ('bald_man', 'bald_woman', 'hairy_woman', 'hairy_man')} for c in PICTURE if c != 'BB']
ANSWER = solve(**PARAMS)
