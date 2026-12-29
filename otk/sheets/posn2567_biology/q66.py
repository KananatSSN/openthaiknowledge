"""Q66: with a placenta, estrogen, progesterone and hCG are all high (ค)."""

PICTURE = {
    'placenta': 'pregnant',
    'surge': 'midcycle',
    'luteal': 'after_release',
    'stopped': 'menopause',
}
# woman: levels from 0 to 4 of LH, FSH, estrogen, progesterone, hCG
FACTS = {
    'pregnant': (0, 0, 4, 4, 3),
    'midcycle': (4, 2, 3, 0, 0),
    'after_release': (1, 1, 2, 3, 0),
    'menopause': (4, 4, 0, 0, 0),
}
WANTED = {
    'placenta': lambda f: f[4] > 0,
    'surge': lambda f: f[0] == 4 and f[2] > 0,
    'luteal': lambda f: f[3] > 0 and f[4] == 0,
    'stopped': lambda f: f[0] == 4 and f[2] == 0,
}


def solve(case='placenta', parts=('pregnant', 'midcycle', 'after_release', 'menopause')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='placenta', parts=('pregnant', 'midcycle', 'after_release', 'menopause')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'placenta', "parts": ('pregnant', 'midcycle', 'after_release', 'menopause')}
VARIANTS = [{"case": c, "parts": ('after_release', 'pregnant', 'menopause', 'midcycle')} for c in PICTURE if c != 'placenta']
ANSWER = solve(**PARAMS)
