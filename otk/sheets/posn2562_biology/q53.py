"""Q53: the epidermis is outermost and guards what is inside (ก)."""

PICTURE = {
    'skin': 'skin',
    'corner': 'corner',
    'wood': 'wood',
    'ground': 'ground',
}
# tissue: its build and job
FACTS = {
    'skin': 'outer layer that guards',
    'corner': 'living cells with walls thick at the corners',
    'wood': 'dead pipes that carry water',
    'ground': 'thin-walled cells that store food',
}
WANTED = {
    'skin': lambda f: "guards" in f,
    'corner': lambda f: "corners" in f,
    'wood': lambda f: "water" in f,
    'ground': lambda f: "store" in f,
}


def solve(case='skin', parts=('skin', 'corner', 'wood', 'ground')):
    return parts.index(PICTURE[case]) + 1


def check(case='skin', parts=('skin', 'corner', 'wood', 'ground')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Test the claims about plant tissues."""
    claims = {"ก": "outer" in FACTS["skin"] and "guards" in FACTS["skin"], "ข": "food" in FACTS["wood"],
              "ค": False, "ง": False}      # collenchyma has only a first wall; parenchyma has no lignin
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'skin', "parts": ('skin', 'corner', 'wood', 'ground')}
VARIANTS = [{"case": c, "parts": ('wood', 'skin', 'ground', 'corner')} for c in PICTURE if c != 'skin']
ANSWER = solve(**PARAMS)
