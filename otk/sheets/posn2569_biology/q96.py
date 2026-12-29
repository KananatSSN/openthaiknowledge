"""Q96: the chick's eyes are still shut; a round object touching its back is the sign stimulus (ง)."""

PICTURE = {
    'pushes': 'touch',
    'sight': 'sight',
    'sound': 'sound',
    'hunger': 'hunger',
}
# test: (sense used, does the chick push?)
FACTS = {
    'touch': ('touch', True),
    'sight': ('sight', False),
    'sound': ('hearing', False),
    'hunger': ('hunger', False),
}
WANTED = {
    'pushes': lambda f: f[1],
    'sight': lambda f: f[0] == "sight",
    'sound': lambda f: f[0] == "hearing",
    'hunger': lambda f: f[0] == "hunger",
}


def solve(case='pushes', parts=('touch', 'sight', 'sound', 'hunger')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='pushes', parts=('touch', 'sight', 'sound', 'hunger')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'pushes', "parts": ('touch', 'sight', 'sound', 'hunger')}
VARIANTS = [{"case": c, "parts": ('sound', 'touch', 'hunger', 'sight')} for c in PICTURE if c != 'pushes']
ANSWER = solve(**PARAMS)
