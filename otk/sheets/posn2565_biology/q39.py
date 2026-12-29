"""Q39: slime moulds take in bacteria whole by endocytosis (ง)."""

PICTURE = {
    'eat': 'amoeba',
    'sheet': 'plasmodium',
    'spores': 'stalks',
    'water': 'water_mould',
}
# picture: what it shows
FACTS = {
    'amoeba': 'one cell takes in bacteria',
    'plasmodium': 'one great sheet with many nuclei',
    'stalks': 'stalked cases of spores',
    'water_mould': 'threads on a dead fish',
}
WANTED = {
    'eat': lambda f: "takes in" in f,
    'sheet': lambda f: "sheet" in f,
    'spores': lambda f: "stalked" in f,
    'water': lambda f: "threads" in f,
}


def solve(case='eat', parts=('amoeba', 'plasmodium', 'stalks', 'water_mould')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='eat', parts=('amoeba', 'plasmodium', 'stalks', 'water_mould')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'eat', "parts": ('amoeba', 'plasmodium', 'stalks', 'water_mould')}
VARIANTS = [{"case": c, "parts": ('stalks', 'amoeba', 'water_mould', 'plasmodium')} for c in PICTURE if c != 'eat']
ANSWER = solve(**PARAMS)
