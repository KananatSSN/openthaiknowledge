"""Q58: a star of xylem filling the centre inside an endodermis marks a dicot root (ค)."""

PICTURE = {
    'four': 'four',
    'many': 'many',
    'three': 'three',
    'two': 'two',
}
# root: arms of xylem in the slice
FACTS = {
    'two': 2,
    'three': 3,
    'four': 4,
    'many': 12,
}
WANTED = {
    'four': lambda n: n == 4,
    'many': lambda n: n > 6,
    'three': lambda n: n == 3,
    'two': lambda n: n == 2,
}


def solve(case='four', parts=('two', 'three', 'four', 'many')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='four', parts=('two', 'three', 'four', 'many')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Sort the photograph: endodermis shown, large xylem in the very centre, few arms."""
    endodermis, centre_is_xylem, arms = True, True, 4
    organ = "root" if endodermis and centre_is_xylem else "stem"
    group = "dicot" if arms <= 6 else "monocot"
    rows = {"ก": ("stem", "monocot"), "ข": ("stem", "dicot"), "ค": ("root", "dicot"), "ง": ("root", "monocot")}
    return [mark for mark, row in rows.items() if row == (organ, group)]


PARAMS = {"case": 'four', "parts": ('two', 'three', 'four', 'many')}
VARIANTS = [{"case": c, "parts": ('four', 'two', 'many', 'three')} for c in PICTURE if c != 'four']
ANSWER = solve(**PARAMS)
