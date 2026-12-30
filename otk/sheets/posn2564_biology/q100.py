"""Q100: without a thyroid a tadpole never turns into a frog (ก)."""

PICTURE = {
    'removed': 'removed',
    'early': 'early',
    'rescued': 'rescued',
    'normal': 'normal',
}
# group: (own thyroid, thyroxine added, what they become)
FACTS = {
    'normal': (True, False, 'frog of normal size'),
    'removed': (False, False, 'large tadpole'),
    'early': (True, True, 'tiny frog'),
    'rescued': (False, True, 'frog of normal size'),
}
WANTED = {
    'removed': lambda f: "tadpole" in f[2],
    'early': lambda f: "tiny" in f[2],
    'rescued': lambda f: not f[0] and f[1],
    'normal': lambda f: f[0] and not f[1],
}


def solve(case='removed', parts=('normal', 'removed', 'early', 'rescued')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='removed', parts=('normal', 'removed', 'early', 'rescued')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """What follows when the gland is cut out."""
    _, _, end = FACTS["removed"]
    follows = {"ก": "tadpole" in end,                       # stays a tadpole
               "ข": False,                                  # the body's burning slows without thyroxine
               "ค": False,                                  # calcium uptake is parathyroid work
               "ง": False}                                  # holding back early growth is pineal work
    return [mark for mark, holds in follows.items() if holds]


PARAMS = {"case": 'removed', "parts": ('normal', 'removed', 'early', 'rescued')}
VARIANTS = [{"case": c, "parts": ('early', 'normal', 'rescued', 'removed')} for c in PICTURE if c != 'removed']
ANSWER = solve(**PARAMS)
