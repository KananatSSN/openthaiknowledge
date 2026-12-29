"""Q33: the knee jerk is run by the spinal cord (ข)."""

PICTURE = {
    'direct': 'knee',
    'relay': 'hand',
    'willed': 'kick',
    'light': 'pupil',
}
# answer: (place that decides, cells between sense and muscle there)
FACTS = {
    'knee': ('spinal cord', 0),
    'hand': ('spinal cord', 1),
    'kick': ('cerebrum', 9),
    'pupil': ('brainstem', 2),
}
WANTED = {
    'direct': lambda f: f == ("spinal cord", 0),
    'relay': lambda f: f == ("spinal cord", 1),
    'willed': lambda f: f[0] == "cerebrum",
    'light': lambda f: f[0] == "brainstem",
}


def solve(case='direct', parts=('knee', 'hand', 'kick', 'pupil')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='direct', parts=('knee', 'hand', 'kick', 'pupil')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'direct', "parts": ('knee', 'hand', 'kick', 'pupil')}
VARIANTS = [{"case": c, "parts": ('kick', 'knee', 'pupil', 'hand')} for c in PICTURE if c != 'direct']
ANSWER = solve(**PARAMS)
