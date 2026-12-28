"""Q34: gene D is put into the ScaI site of pUC18, inside ampR. The cell loses its resistance, while lacZ still
works: no growth on ampicillin, and the colony colour would be blue (ค)."""

PICTURE = {
    'no resistance': 'in_amp',
    'white': 'in_lacz',
    'no copies': 'in_ori',
    'still blue': 'in_spare',
}
# place cut: (grows on ampicillin?, lacZ still works?, plasmid still copied?)
FACTS = {
    'in_amp': (False, True, True),
    'in_lacz': (True, False, True),
    'in_ori': (False, True, False),
    'in_spare': (True, True, True),
}
WANTED = {
    'no resistance': lambda f: not f[0] and f[2],
    'white': lambda f: f[0] and not f[1],
    'no copies': lambda f: not f[2],
    'still blue': lambda f: all(f),
}


def solve(case='no resistance', parts=('in_amp', 'in_lacz', 'in_ori', 'in_spare')):
    return parts.index(PICTURE[case]) + 1


def check(case='no resistance', parts=('in_amp', 'in_lacz', 'in_ori', 'in_spare')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'no resistance', "parts": ('in_amp', 'in_lacz', 'in_ori', 'in_spare')}
VARIANTS = [{"case": c, "parts": ('in_ori', 'in_amp', 'in_spare', 'in_lacz')} for c in PICTURE if c != 'no resistance']
ANSWER = solve(**PARAMS)
