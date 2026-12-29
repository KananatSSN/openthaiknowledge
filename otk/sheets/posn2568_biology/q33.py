"""Q33: a mutation is a change in base sequence that arises by itself and can be passed on (ข)."""

PICTURE = {
    'same': 'silent',
    'swap': 'missense',
    'stop': 'nonsense',
    'shift': 'frameshift',
}
# change: (amino acids made, how many differ from the original, bases added)
FACTS = {
    'silent': (4, 0, 0),
    'missense': (4, 1, 0),
    'nonsense': (2, 0, 0),
    'frameshift': (4, 3, 1),
}
WANTED = {
    'same': lambda f: f[0] == 4 and f[1] == 0,
    'swap': lambda f: f[1] == 1,
    'stop': lambda f: f[0] < 4,
    'shift': lambda f: f[2] == 1,
}


def solve(case='same', parts=('silent', 'missense', 'nonsense', 'frameshift')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='same', parts=('silent', 'missense', 'nonsense', 'frameshift')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'same', "parts": ('silent', 'missense', 'nonsense', 'frameshift')}
VARIANTS = [{"case": c, "parts": ('nonsense', 'silent', 'frameshift', 'missense')} for c in PICTURE if c != 'same']
ANSWER = solve(**PARAMS)
