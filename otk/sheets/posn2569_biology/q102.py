"""Q102: Euglena and stoneworts both photosynthesise (ข); Paramecium, slime moulds, Amoeba and water moulds do not."""

PICTURE = {
    'euglena': 'euglena',
    'cannot': 'water_mould',
    'ribbon': 'spirogyra',
    'colony': 'volvox',
}
# organism: (chloroplasts?, form, swims?)
FACTS = {
    'euglena': (True, 'single cell', True),
    'spirogyra': (True, 'thread of cells', False),
    'volvox': (True, 'ball of cells', True),
    'water_mould': (False, 'threads without cross walls', False),
}
WANTED = {
    'euglena': lambda f: f[0] and f[1] == "single cell",
    'cannot': lambda f: not f[0],
    'ribbon': lambda f: f[1] == "thread of cells",
    'colony': lambda f: f[1] == "ball of cells",
}


def solve(case='euglena', parts=('euglena', 'spirogyra', 'volvox', 'water_mould')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='euglena', parts=('euglena', 'spirogyra', 'volvox', 'water_mould')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """In which printed pair can both photosynthesise?"""
    green = {"spirogyra", "euglena", "stonewort", "volvox"}
    pairs = {"ก": {"paramecium", "spirogyra"}, "ข": {"euglena", "stonewort"}, "ค": {"volvox", "slime mould"}, "ง": {"amoeba", "water mould"}}
    return [option for option, pair in pairs.items() if pair <= green]


PARAMS = {"case": 'euglena', "parts": ('euglena', 'spirogyra', 'volvox', 'water_mould')}
VARIANTS = [{"case": c, "parts": ('volvox', 'euglena', 'water_mould', 'spirogyra')} for c in PICTURE if c != 'euglena']
ANSWER = solve(**PARAMS)
