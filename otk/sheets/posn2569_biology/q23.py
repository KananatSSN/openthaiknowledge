"""Q23: a chromosome that has lost its centromere cannot be drawn to a pole in anaphase (ค): the centromere
is where the kinetochore holds the spindle fibres."""

PICTURE = {
    'lost centromere': 'no_centromere',
    'two centromeres': 'two_centromeres',
    'sisters did not part': 'sisters_stuck',
    'as usual': 'normal',
}
# cell: centromeres of the red chromosome reaching (upper pole, lower pole), and red pieces left in the middle
FACTS = {
    'normal': (1, 1, 0),
    'no_centromere': (0, 0, 2),
    'two_centromeres': (2, 2, 2),
    'sisters_stuck': (2, 0, 0),
}
WANTED = {
    'lost centromere': lambda f: f[0] + f[1] == 0,
    'two centromeres': lambda f: f[0] + f[1] == 4,
    'sisters did not part': lambda f: abs(f[0] - f[1]) == 2,
    'as usual': lambda f: f == (1, 1, 0),
}


def solve(case='lost centromere', parts=('normal', 'no_centromere', 'two_centromeres', 'sisters_stuck')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='lost centromere', parts=('normal', 'no_centromere', 'two_centromeres', 'sisters_stuck')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'lost centromere', "parts": ('normal', 'no_centromere', 'two_centromeres', 'sisters_stuck')}
VARIANTS = [{"case": c, "parts": ('two_centromeres', 'normal', 'sisters_stuck', 'no_centromere')} for c in PICTURE if c != 'lost centromere']
ANSWER = solve(**PARAMS)
