"""Q97: insulin speeds the uptake of sugar from the blood into cells (ค)."""

PICTURE = {
    'muscle': 'muscle',
    'pancreas': 'pancreas',
    'liver': 'liver',
    'gut': 'gut',
}
# organ: its part after a meal
FACTS = {
    'gut': 'takes sugar in from food',
    'pancreas': 'sends insulin',
    'muscle': 'draws sugar from the blood into its cells',
    'liver': 'stores sugar as glycogen',
}
WANTED = {
    'muscle': lambda f: "draws" in f,
    'pancreas': lambda f: "insulin" in f,
    'liver': lambda f: "glycogen" in f,
    'gut': lambda f: "food" in f,
}


def solve(case='muscle', parts=('gut', 'pancreas', 'muscle', 'liver')):
    return parts.index(PICTURE[case]) + 1


def check(case='muscle', parts=('gut', 'pancreas', 'muscle', 'liver')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Keep the claims that lower blood sugar the way insulin does."""
    effect = {"ก": ("breaks glycogen", +1), "ข": ("gut uptake", +1), "ค": ("into cells", -1), "ง": ("burning", -1)}
    main = "into cells" if "into its cells" in FACTS["muscle"] else None
    return [mark for mark, (name, change) in effect.items() if change < 0 and name == main]


PARAMS = {"case": 'muscle', "parts": ('gut', 'pancreas', 'muscle', 'liver')}
VARIANTS = [{"case": c, "parts": ('muscle', 'gut', 'liver', 'pancreas')} for c in PICTURE if c != 'muscle']
ANSWER = solve(**PARAMS)
