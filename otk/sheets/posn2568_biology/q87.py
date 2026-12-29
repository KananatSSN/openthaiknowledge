"""Q87: Gnetum, Selaginella and Pinus are all heterosporous and none has an ovary (ก)."""

PICTURE = {
    'unsown': 'spike_moss',
    'naked': 'pine',
    'closed': 'flower',
    'same': 'fern',
}
# plant: (heterosporous, makes seeds, has an ovary)
FACTS = {
    'fern': (False, False, False),
    'spike_moss': (True, False, False),
    'pine': (True, True, False),
    'flower': (True, True, True),
}
WANTED = {
    'unsown': lambda f: f == (True, False, False),
    'naked': lambda f: f == (True, True, False),
    'closed': lambda f: f[2],
    'same': lambda f: not f[0],
}


def solve(case='unsown', parts=('fern', 'spike_moss', 'pine', 'flower')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='unsown', parts=('fern', 'spike_moss', 'pine', 'flower')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The option that lists just the traits Gnetum, Selaginella and Pinus share."""
    plants = [FACTS["pine"], FACTS["spike_moss"], FACTS["pine"]]
    # D, a gametophyte kept on the sporophyte, fails for Selaginella, which sheds its spores.
    shared = {"A": all(p[0] for p in plants), "B": all(p[1] for p in plants), "C": not any(p[2] for p in plants), "D": False}
    options = {"ก": "AC", "ข": "BC", "ค": "ABC", "ง": "BCD"}
    return [mark for mark, letters in options.items() if set(letters) == {k for k, v in shared.items() if v}]


PARAMS = {"case": 'unsown', "parts": ('fern', 'spike_moss', 'pine', 'flower')}
VARIANTS = [{"case": c, "parts": ('pine', 'fern', 'flower', 'spike_moss')} for c in PICTURE if c != 'unsown']
ANSWER = solve(**PARAMS)
