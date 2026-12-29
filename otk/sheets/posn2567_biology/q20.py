"""Q20: air sac 104, blood arriving 40, blood leaving 104 mmHg (ข)."""

PICTURE = {
    'low': 'arriving',
    'bright': 'leaving',
    'sac': 'alveolus',
    'sky': 'outside',
}
# place: (blood or air, oxygen in mmHg)
FACTS = {
    'outside': ('air', 160),
    'alveolus': ('air', 104),
    'arriving': ('blood', 40),
    'leaving': ('blood', 104),
}
WANTED = {
    'low': lambda f: f[1] == 40,
    'bright': lambda f: f == ("blood", 104),
    'sac': lambda f: f == ("air", 104),
    'sky': lambda f: f[1] == 160,
}


def solve(case='low', parts=('outside', 'alveolus', 'arriving', 'leaving')):
    return parts.index(PICTURE[case]) + 1


def check(case='low', parts=('outside', 'alveolus', 'arriving', 'leaving')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Air sac, then the arterial and the venous end of the lung capillary."""
    wanted = tuple(FACTS[place][1] for place in ("alveolus", "arriving", "leaving"))
    options = {"ก": (40, 104, 104), "ข": (104, 40, 104), "ค": (104, 104, 40), "ง": (104, 40, 40)}
    return [mark for mark, values in options.items() if values == wanted]


PARAMS = {"case": 'low', "parts": ('outside', 'alveolus', 'arriving', 'leaving')}
VARIANTS = [{"case": c, "parts": ('arriving', 'outside', 'leaving', 'alveolus')} for c in PICTURE if c != 'low']
ANSWER = solve(**PARAMS)
