"""Q63: the recipient's CD4 and CD8 T cells recognise foreign MHC and start acute rejection (ง)."""

PICTURE = {
    'kill': 'killer_t',
    'help': 'helper_t',
    'body': 'plasma',
    'eat': 'macrophage',
}
# cell: (recognises MHC itself, what it does)
FACTS = {
    'killer_t': (True, 'kills'),
    'helper_t': (True, 'signals'),
    'plasma': (False, 'antibody'),
    'macrophage': (False, 'engulfs'),
}
WANTED = {
    'kill': lambda f: f[0] and f[1] == "kills",
    'help': lambda f: f[1] == "signals",
    'body': lambda f: f[1] == "antibody",
    'eat': lambda f: f[1] == "engulfs",
}


def solve(case='kill', parts=('killer_t', 'helper_t', 'plasma', 'macrophage')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='kill', parts=('killer_t', 'helper_t', 'plasma', 'macrophage')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'kill', "parts": ('killer_t', 'helper_t', 'plasma', 'macrophage')}
VARIANTS = [{"case": c, "parts": ('plasma', 'killer_t', 'macrophage', 'helper_t')} for c in PICTURE if c != 'kill']
ANSWER = solve(**PARAMS)
