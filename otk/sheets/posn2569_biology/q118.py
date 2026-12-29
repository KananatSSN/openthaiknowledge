"""Q118: the egret gains and the buffalo is unaffected, which is commensalism; both sides gain in the other three (ค)."""

PICTURE = {
    'odd': 'egret_buffalo',
    'lichen': 'lichen',
    'ants': 'ant_acacia',
    'termite': 'termite_gut',
}
# pair: (gain of one, gain of the other, what is given)
FACTS = {
    'egret_buffalo': (1, 0, 'stirred-up insects'),
    'lichen': (1, 1, 'sugar for shelter'),
    'ant_acacia': (1, 1, 'nectar for defence'),
    'termite_gut': (1, 1, 'digests wood'),
}
WANTED = {
    'odd': lambda f: 0 in f[:2],
    'lichen': lambda f: "shelter" in f[2],
    'ants': lambda f: "defence" in f[2],
    'termite': lambda f: "wood" in f[2],
}


def solve(case='odd', parts=('egret_buffalo', 'lichen', 'ant_acacia', 'termite_gut')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='odd', parts=('egret_buffalo', 'lichen', 'ant_acacia', 'termite_gut')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Which printed pair has a different kind of bond from the rest?"""
    bonds = {"ก": FACTS["termite_gut"][:2], "ข": FACTS["lichen"][:2], "ค": FACTS["egret_buffalo"][:2], "ง": FACTS["ant_acacia"][:2]}
    return [option for option, bond in bonds.items() if list(bonds.values()).count(bond) == 1]


PARAMS = {"case": 'odd', "parts": ('egret_buffalo', 'lichen', 'ant_acacia', 'termite_gut')}
VARIANTS = [{"case": c, "parts": ('ant_acacia', 'egret_buffalo', 'termite_gut', 'lichen')} for c in PICTURE if c != 'odd']
ANSWER = solve(**PARAMS)
