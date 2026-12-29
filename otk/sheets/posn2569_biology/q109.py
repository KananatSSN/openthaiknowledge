"""Q109: a Bryde's whale bears young fed through a placenta, and a guppy bears live young without one (ค)."""

PICTURE = {
    'no placenta': 'guppy',
    'placenta': 'whale',
    'sand': 'turtle',
    'water': 'frog',
}
# animal: (born as, placenta?, eggs laid in)
FACTS = {
    'whale': ('live young', True, None),
    'guppy': ('live young', False, None),
    'turtle': ('eggs', False, 'sand'),
    'frog': ('eggs', False, 'water'),
}
WANTED = {
    'no placenta': lambda f: f[0] == "live young" and not f[1],
    'placenta': lambda f: f[1],
    'sand': lambda f: f[2] == "sand",
    'water': lambda f: f[2] == "water",
}


def solve(case='no placenta', parts=('whale', 'guppy', 'turtle', 'frog')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='no placenta', parts=('whale', 'guppy', 'turtle', 'frog')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Which printed pair of claims is right for both animals?"""
    true = {"platypus": "eggs", "dolphin": "placenta", "turtle": "eggs", "spider": "eggs", "whale": "placenta", "guppy": "no placenta", "dugong": "placenta", "frog": "eggs"}
    says = {"ก": {"platypus": "eggs", "dolphin": "no placenta"}, "ข": {"turtle": "eggs", "spider": "no placenta"}, "ค": {"whale": "placenta", "guppy": "no placenta"},
            "ง": {"dugong": "placenta", "frog": "no placenta"}}
    return [option for option, claims in says.items() if all(true[animal] == way for animal, way in claims.items())]


PARAMS = {"case": 'no placenta', "parts": ('whale', 'guppy', 'turtle', 'frog')}
VARIANTS = [{"case": c, "parts": ('turtle', 'whale', 'frog', 'guppy')} for c in PICTURE if c != 'no placenta']
ANSWER = solve(**PARAMS)
