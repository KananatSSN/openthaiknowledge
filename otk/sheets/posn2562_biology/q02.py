"""Q2: sugars are first joined in the endoplasmic reticulum and finished in the Golgi body (ค)."""

PICTURE = {
    'start': 'rough',
    'finish': 'golgi',
    'gene': 'nucleus',
    'show': 'skin',
}
# place: its part in the story
FACTS = {
    'nucleus': 'keeps the gene for the protein',
    'rough': 'joins the first sugars to the new protein',
    'golgi': 'trims and finishes the sugars',
    'skin': 'shows the finished sugars outside',
}
WANTED = {
    'start': lambda f: "first sugars" in f,
    'finish': lambda f: "finishes" in f,
    'gene': lambda f: "gene" in f,
    'show': lambda f: "shows" in f,
}


def solve(case='start', parts=('nucleus', 'rough', 'golgi', 'skin')):
    return parts.index(PICTURE[case]) + 1


def check(case='start', parts=('nucleus', 'rough', 'golgi', 'skin')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """First and last places that change the sugars."""
    route = tuple(part for part in ("nucleus", "rough", "golgi", "skin") if "joins" in FACTS[part] or "finishes" in FACTS[part])
    rows = {"ก": ("nucleus", "golgi"), "ข": ("ribosome", "skin"), "ค": ("rough", "golgi"), "ง": ("ribosome", "golgi")}
    return [mark for mark, row in rows.items() if row == route]


PARAMS = {"case": 'start', "parts": ('nucleus', 'rough', 'golgi', 'skin')}
VARIANTS = [{"case": c, "parts": ('golgi', 'nucleus', 'skin', 'rough')} for c in PICTURE if c != 'start']
ANSWER = solve(**PARAMS)
