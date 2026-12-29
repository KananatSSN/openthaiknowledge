"""Q71: mast cells, interstitial cells and the glomerulus all come from mesoderm (ง)."""

PICTURE = {
    'histamine': 'mast_cell',
    'gut': 'alveolus',
    'nerve': 'glia',
    'skin': 'lens',
}
# tissue: layer of the embryo it comes from
FACTS = {
    'lens': 'surface ectoderm',
    'glia': 'neural ectoderm',
    'mast_cell': 'mesoderm',
    'alveolus': 'endoderm',
}
WANTED = {
    'histamine': lambda f: f == "mesoderm",
    'gut': lambda f: f == "endoderm",
    'nerve': lambda f: f == "neural ectoderm",
    'skin': lambda f: f == "surface ectoderm",
}


def solve(case='histamine', parts=('lens', 'glia', 'mast_cell', 'alveolus')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='histamine', parts=('lens', 'glia', 'mast_cell', 'alveolus')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'histamine', "parts": ('lens', 'glia', 'mast_cell', 'alveolus')}
VARIANTS = [{"case": c, "parts": ('mast_cell', 'lens', 'alveolus', 'glia')} for c in PICTURE if c != 'histamine']
ANSWER = solve(**PARAMS)
