"""Q4: glucose and NADH take part with or without oxygen (ก)."""

PICTURE = {
    'nadh': 'both',
    'co2': 'with_air',
    'lactate': 'without_air',
    'ethanol': 'never',
}
# pattern: (found with oxygen, found without oxygen)
FACTS = {
    'both': (True, True),
    'with_air': (True, False),
    'without_air': (False, True),
    'never': (False, False),
}
WANTED = {
    'nadh': lambda f: f == (True, True),
    'co2': lambda f: f == (True, False),
    'lactate': lambda f: f == (False, True),
    'ethanol': lambda f: f == (False, False),
}


def solve(case='nadh', parts=('both', 'with_air', 'without_air', 'never')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='nadh', parts=('both', 'with_air', 'without_air', 'never')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The option whose molecules all appear with and without oxygen."""
    with_air = {"a", "b", "c"}
    without_air = {"a", "b", "d"}
    options = {"ก": "ab", "ข": "ac", "ค": "acd", "ง": "bce"}
    return [mark for mark, letters in options.items() if set(letters) <= with_air & without_air]


PARAMS = {"case": 'nadh', "parts": ('both', 'with_air', 'without_air', 'never')}
VARIANTS = [{"case": c, "parts": ('without_air', 'both', 'never', 'with_air')} for c in PICTURE if c != 'nadh']
ANSWER = solve(**PARAMS)
