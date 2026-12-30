"""Q68: A is FSH and grows the follicle; C and D, progesterone and oestrogen, thicken the lining (ข)."""

PICTURE = {
    'grow': 'grow',
    'burst': 'burst',
    'build': 'build',
    'hold': 'hold',
}
# step: the hormone and its work
FACTS = {
    'grow': 'FSH makes the follicle grow',
    'burst': 'LH bursts the follicle',
    'build': 'oestrogen rebuilds the lining',
    'hold': 'progesterone keeps the lining thick',
}
WANTED = {
    'grow': lambda f: "FSH" in f,
    'burst': lambda f: "LH" in f,
    'build': lambda f: "oestrogen" in f,
    'hold': lambda f: "progesterone" in f,
}


def solve(case='grow', parts=('grow', 'burst', 'build', 'hold')):
    return parts.index(PICTURE[case]) + 1


def check(case='grow', parts=('grow', 'burst', 'build', 'hold')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Name the curves, then pick the row."""
    curves = {"A": "FSH", "B": "LH", "C": "progesterone", "D": "oestrogen"}
    grows = {mark for mark, name in curves.items() if FACTS["grow"].startswith(name)}
    thickens = {mark for mark, name in curves.items() if any(FACTS[step].startswith(name) for step in ("build", "hold"))}
    rows = {"ก": ("B", "C"), "ข": ("A", "CD"), "ค": ("B", "AC"), "ง": ("A", "BD")}
    return [mark for mark, (one, two) in rows.items() if set(one) == grows and set(two) == thickens]


PARAMS = {"case": 'grow', "parts": ('grow', 'burst', 'build', 'hold')}
VARIANTS = [{"case": c, "parts": ('build', 'grow', 'hold', 'burst')} for c in PICTURE if c != 'grow']
ANSWER = solve(**PARAMS)
