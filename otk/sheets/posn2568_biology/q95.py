"""Q95: carrying capacity depends on the place, not only on the species (ค is wrong)."""

PICTURE = {
    'zero': 'empty',
    'changed': 'drops',
    'over': 'falls',
    'under': 'rises',
}
# place: (size at the start, sizes the place can hold in turn)
FACTS = {
    'rises': (15, (80,)),
    'falls': (110, (60,)),
    'drops': (20, (90, 45)),
    'empty': (70, (0,)),
}
WANTED = {
    'zero': lambda f: f[1] == (0,),
    'changed': lambda f: len(f[1]) == 2,
    'over': lambda f: len(f[1]) == 1 and f[0] > f[1][0] > 0,
    'under': lambda f: len(f[1]) == 1 and f[0] < f[1][0],
}


def solve(case='zero', parts=('rises', 'falls', 'drops', 'empty')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='zero', parts=('rises', 'falls', 'drops', 'empty')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'zero', "parts": ('rises', 'falls', 'drops', 'empty')}
VARIANTS = [{"case": c, "parts": ('drops', 'rises', 'empty', 'falls')} for c in PICTURE if c != 'zero']
ANSWER = solve(**PARAMS)
