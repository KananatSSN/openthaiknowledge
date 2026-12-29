"""Q52: companion cells keep their nuclei, so statement 2 is wrong; 1, 3 and 4 hold (ง)."""

PICTURE = {
    'corners': 'collenchyma',
    'water': 'xylem',
    'food': 'phloem',
    'skin': 'epidermis',
}
# tissue: its main work
FACTS = {
    'xylem': 'carries water',
    'phloem': 'carries food',
    'epidermis': 'covers',
    'collenchyma': 'supports, walls uneven',
}
WANTED = {
    'corners': lambda f: "uneven" in f,
    'water': lambda f: f == "carries water",
    'food': lambda f: f == "carries food",
    'skin': lambda f: f == "covers",
}


def solve(case='corners', parts=('xylem', 'phloem', 'epidermis', 'collenchyma')):
    return parts.index(PICTURE[case]) + 1


def check(case='corners', parts=('xylem', 'phloem', 'epidermis', 'collenchyma')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The option whose three statements all hold."""
    companion_has_nucleus = True
    said = {1: FACTS["xylem"] == "carries water", 2: not companion_has_nucleus,
            3: FACTS["epidermis"] == "covers", 4: "uneven" in FACTS["collenchyma"]}
    options = {"ก": (1, 2, 3), "ข": (2, 3, 4), "ค": (1, 2, 4), "ง": (1, 3, 4)}
    return [mark for mark, trio in options.items() if all(said[n] for n in trio)]


PARAMS = {"case": 'corners', "parts": ('xylem', 'phloem', 'epidermis', 'collenchyma')}
VARIANTS = [{"case": c, "parts": ('epidermis', 'xylem', 'collenchyma', 'phloem')} for c in PICTURE if c != 'corners']
ANSWER = solve(**PARAMS)
