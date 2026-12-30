"""Q40: a chitin shell, jointed legs and open blood flow mark an arthropod (ก)."""

PICTURE = {
    'jointed': 'crab',
    'closed': 'worm',
    'foot': 'snail',
    'water': 'star',
}
# animal: (outer cover, limbs, blood)
FACTS = {
    'crab': ('chitin shell', 'jointed legs', 'open'),
    'snail': ('lime shell', 'one foot', 'open'),
    'worm': ('thin moist skin', 'tiny bristles', 'closed'),
    'star': ('spiny skin', 'tube feet', 'water canals'),
}
WANTED = {
    'jointed': lambda f: f == ("chitin shell", "jointed legs", "open"),
    'closed': lambda f: f[2] == "closed",
    'foot': lambda f: f[1] == "one foot",
    'water': lambda f: "water" in f[2],
}


def solve(case='jointed', parts=('crab', 'snail', 'worm', 'star')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='jointed', parts=('crab', 'snail', 'worm', 'star')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Match the described animal with the four groups."""
    described = ("chitin shell", "jointed legs", "open")
    group = {"ก": "crab", "ข": "snail", "ค": "worm", "ง": "star"}
    return [mark for mark, animal in group.items() if FACTS[animal] == described]


PARAMS = {"case": 'jointed', "parts": ('crab', 'snail', 'worm', 'star')}
VARIANTS = [{"case": c, "parts": ('worm', 'crab', 'star', 'snail')} for c in PICTURE if c != 'jointed']
ANSWER = solve(**PARAMS)
