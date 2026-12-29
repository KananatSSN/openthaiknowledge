"""Q75: inflammation, with neutrophils and monocytes, is innate immunity (ก). Antiserum, breast milk and antibodies are
specific."""

PICTURE = {
    'from blood': 'neutrophil',
    'histamine': 'mast_cell',
    'swallows': 'macrophage',
    'barrier': 'skin',
}
# part: what it does in inflammation
FACTS = {
    'skin': 'keeps germs out',
    'mast_cell': 'releases histamine',
    'neutrophil': 'leaves the blood first',
    'macrophage': 'swallows germs in the tissue',
}
WANTED = {
    'from blood': lambda f: f == "leaves the blood first",
    'histamine': lambda f: "histamine" in f,
    'swallows': lambda f: "swallows" in f,
    'barrier': lambda f: "out" in f,
}


def solve(case='from blood', parts=('skin', 'mast_cell', 'neutrophil', 'macrophage')):
    return parts.index(PICTURE[case]) + 1


def check(case='from blood', parts=('skin', 'mast_cell', 'neutrophil', 'macrophage')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'from blood', "parts": ('skin', 'mast_cell', 'neutrophil', 'macrophage')}
VARIANTS = [{"case": c, "parts": ('neutrophil', 'skin', 'macrophage', 'mast_cell')} for c in PICTURE if c != 'from blood']
ANSWER = solve(**PARAMS)
