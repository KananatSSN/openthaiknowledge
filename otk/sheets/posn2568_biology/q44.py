"""Q44: leaves, stems, flowers and fruits all transpire (1), and transpiration pulls water up tall plants (4), so ค."""

PICTURE = {
    'fast': 'fan',
    'slow': 'no_leaves',
    'damp': 'bagged',
    'control': 'still_air',
}
# set-up: (leaves on, moving air, damp air round the leaves)
FACTS = {
    'still_air': (True, False, False),
    'fan': (True, True, False),
    'bagged': (True, False, True),
    'no_leaves': (False, False, False),
}
WANTED = {
    'fast': lambda f: f[1],
    'slow': lambda f: not f[0],
    'damp': lambda f: f[2],
    'control': lambda f: f == (True, False, False),
}


def solve(case='fast', parts=('still_air', 'fan', 'bagged', 'no_leaves')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='fast', parts=('still_air', 'fan', 'bagged', 'no_leaves')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'fast', "parts": ('still_air', 'fan', 'bagged', 'no_leaves')}
VARIANTS = [{"case": c, "parts": ('bagged', 'still_air', 'no_leaves', 'fan')} for c in PICTURE if c != 'fast']
ANSWER = solve(**PARAMS)
