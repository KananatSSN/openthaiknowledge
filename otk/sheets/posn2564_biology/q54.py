"""Q54: plants of wet places have a thin cuticle and much air tissue (ค)."""

PICTURE = {
    'floating': 'floating',
    'sunk': 'sunk',
    'desert': 'desert',
    'land': 'land',
}
# leaf: (cuticle, where the pores are, air spaces)
FACTS = {
    'floating': ('thin', 'top', 'large'),
    'sunk': ('thin', 'none', 'large'),
    'land': ('medium', 'bottom', 'small'),
    'desert': ('thick', 'pits below', 'small'),
}
WANTED = {
    'floating': lambda f: f[1] == "top",
    'sunk': lambda f: f[1] == "none",
    'desert': lambda f: f[0] == "thick",
    'land': lambda f: f[:2] == ("medium", "bottom"),
}


def solve(case='floating', parts=('floating', 'sunk', 'land', 'desert')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='floating', parts=('floating', 'sunk', 'land', 'desert')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Which of the three traits suit wet places, and the option that lists them."""
    wet = [FACTS["floating"], FACTS["sunk"]]
    sclerenchyma_under_skin = "dry places"
    true = {n for n, holds in {1: sclerenchyma_under_skin == "wet places", 2: all(f[0] == "thin" for f in wet), 3: all(f[2] == "large" for f in wet)}.items() if holds}
    return [mark for mark, said in {"ก": {1, 2}, "ข": {1, 3}, "ค": {2, 3}, "ง": {1, 2, 3}}.items() if said == true]


PARAMS = {"case": 'floating', "parts": ('floating', 'sunk', 'land', 'desert')}
VARIANTS = [{"case": c, "parts": ('land', 'floating', 'desert', 'sunk')} for c in PICTURE if c != 'floating']
ANSWER = solve(**PARAMS)
