"""Q24: this tobacco flowers when days are shorter than the critical length: a short-day plant (ข is wrong)."""

PICTURE = {
    'short_day': 'tobacco_short',
    'long_day': 'henbane_long',
    'summer': 'tobacco_long',
    'winter': 'henbane_short',
}
# plant: (kind, hours of light in a day, in flower)
FACTS = {
    'tobacco_short': ('tobacco', 10, True),
    'tobacco_long': ('tobacco', 17, False),
    'henbane_long': ('henbane', 17, True),
    'henbane_short': ('henbane', 10, False),
}
WANTED = {
    'short_day': lambda f: f[1] < 14 and f[2],
    'long_day': lambda f: f[1] > 14 and f[2],
    'summer': lambda f: f[1] > 14 and not f[2],
    'winter': lambda f: f[1] < 14 and not f[2],
}


def solve(case='short_day', parts=('tobacco_short', 'tobacco_long', 'henbane_long', 'henbane_short')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='short_day', parts=('tobacco_short', 'tobacco_long', 'henbane_long', 'henbane_short')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'short_day', "parts": ('tobacco_short', 'tobacco_long', 'henbane_long', 'henbane_short')}
VARIANTS = [{"case": c, "parts": ('henbane_long', 'tobacco_short', 'henbane_short', 'tobacco_long')} for c in PICTURE if c != 'short_day']
ANSWER = solve(**PARAMS)
