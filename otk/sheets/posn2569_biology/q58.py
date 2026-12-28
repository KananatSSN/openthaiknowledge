"""Q58: the compound acts like auxin (cells lengthen, side buds held back), and auxin sprayed on flowers sets fruit
without fertilisation (ง). Callus needs cytokinin with it, not gibberellin."""

PICTURE = {
    'auxin like': 'roots',
    'cytokinin': 'shoots',
    'both': 'callus',
    'neither': 'no_growth',
}
# culture: (auxin, cytokinin), mg per litre
FACTS = {
    'callus': (2.0, 2.0),
    'roots': (2.0, 0.02),
    'shoots': (0.02, 2.0),
    'no_growth': (0.0, 0.0),
}
WANTED = {
    'auxin like': lambda f: f[0] > 10 * f[1],
    'cytokinin': lambda f: f[1] > 10 * f[0],
    'both': lambda f: f[0] == f[1] > 0,
    'neither': lambda f: f == (0, 0),
}


def solve(case='auxin like', parts=('callus', 'roots', 'shoots', 'no_growth')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='auxin like', parts=('callus', 'roots', 'shoots', 'no_growth')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'auxin like', "parts": ('callus', 'roots', 'shoots', 'no_growth')}
VARIANTS = [{"case": c, "parts": ('shoots', 'callus', 'no_growth', 'roots')} for c in PICTURE if c != 'auxin like']
ANSWER = solve(**PARAMS)
