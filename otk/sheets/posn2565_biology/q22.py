"""Q22: the plant needs 16 unbroken dark hours; a black cloth from 18:00 to 10:00 gives just that (ง)."""

PICTURE = {
    'flower': 'long_night',
    'flash': 'broken',
    'single': 'short_night',
    'cover': 'nap',
}
# treatment: spells of (hours, light) in one day
FACTS = {
    'long_night': ((8, True), (16, False)),
    'short_night': ((15, True), (9, False)),
    'broken': ((8, True), (7.5, False), (0.5, True), (8, False)),
    'nap': ((6, True), (2, False), (7, True), (9, False)),
}
WANTED = {
    'flower': lambda f: max(dark(f)) >= 12,
    'flash': lambda f: sum(dark(f)) >= 12 > max(dark(f)),
    'single': lambda f: len(dark(f)) == 1 and max(dark(f)) < 12,
    'cover': lambda f: len(dark(f)) == 2 and sum(dark(f)) < 12,
}


def solve(case='flower', parts=('long_night', 'short_night', 'broken', 'nap')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='flower', parts=('long_night', 'short_night', 'broken', 'nap')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def dark(day):
    """Lengths of the dark spells."""
    return [hours for hours, light in day if not light]


def paper():
    """Hours under the cloth from 18:00 to 10:00, against the critical night of 16."""
    covered = 24 - 18 + 10
    summer_night, flash_adds_dark, red_makes_pr = 11, False, False
    claims = {"ก": summer_night >= 16, "ข": red_makes_pr, "ค": flash_adds_dark, "ง": covered >= 16}
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'flower', "parts": ('long_night', 'short_night', 'broken', 'nap')}
VARIANTS = [{"case": c, "parts": ('broken', 'long_night', 'nap', 'short_night')} for c in PICTURE if c != 'flower']
ANSWER = solve(**PARAMS)
