"""Q40: lotus, tamarind and sunflower keep their food in the cotyledons; castor, maize and rice keep endosperm (ค)."""

PICTURE = {
    'pod': 'bean',
    'hull': 'sunflower',
    'oil': 'castor',
    'grain': 'maize',
}
# seed: (cotyledons, endosperm in the ripe seed, dry fruit wall kept around it)
FACTS = {
    'bean': (2, False, False),
    'castor': (2, True, False),
    'maize': (1, True, True),
    'sunflower': (2, False, True),
}
WANTED = {
    'pod': lambda f: not f[1] and not f[2],
    'hull': lambda f: not f[1] and f[2],
    'oil': lambda f: f[0] == 2 and f[1],
    'grain': lambda f: f[0] == 1,
}


def solve(case='pod', parts=('bean', 'castor', 'maize', 'sunflower')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='pod', parts=('bean', 'castor', 'maize', 'sunflower')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The option in which no seed keeps endosperm."""
    keeps = {"mung bean": False, "sunflower": False, "castor": True, "maize": True, "stink bean": False,
             "lotus": False, "tamarind": False, "rice": True}
    options = {"ก": ("mung bean", "sunflower", "castor"), "ข": ("maize", "mung bean", "stink bean"),
               "ค": ("lotus", "tamarind", "sunflower"), "ง": ("maize", "rice", "castor")}
    return [mark for mark, seeds in options.items() if not any(keeps[seed] for seed in seeds)]


PARAMS = {"case": 'pod', "parts": ('bean', 'castor', 'maize', 'sunflower')}
VARIANTS = [{"case": c, "parts": ('maize', 'bean', 'sunflower', 'castor')} for c in PICTURE if c != 'pod']
ANSWER = solve(**PARAMS)
