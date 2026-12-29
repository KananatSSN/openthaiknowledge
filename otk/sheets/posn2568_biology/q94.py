"""Q94: 40 marked, 30 caught again and 12 of them marked gives 40 x 30 / 12 = 100 (ข)."""

PICTURE = {
    'hundred': 'paper',
    'sixty': 'many_marked',
    'most': 'few_marked',
    'eighty': 'small_catch',
}
# place: (marked first, caught again, of those marked)
FACTS = {
    'paper': (40, 30, 12),
    'many_marked': (40, 30, 20),
    'few_marked': (40, 30, 5),
    'small_catch': (40, 20, 10),
}
WANTED = {
    'hundred': lambda f: f[0] * f[1] == 100 * f[2],
    'sixty': lambda f: f[0] * f[1] == 60 * f[2],
    'most': lambda f: f[0] * f[1] == 240 * f[2],
    'eighty': lambda f: f[0] * f[1] == 80 * f[2],
}


def solve(case='hundred', parts=('paper', 'many_marked', 'few_marked', 'small_catch')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='hundred', parts=('paper', 'many_marked', 'few_marked', 'small_catch')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """8 females and 4 males marked; 5 males and 13 females not marked."""
    marked, bare = 8 + 4, 5 + 13
    return [mark for mark, size in {"ก": 80, "ข": 100, "ค": 160, "ง": 240}.items() if size * marked == 40 * (marked + bare)]


PARAMS = {"case": 'hundred', "parts": ('paper', 'many_marked', 'few_marked', 'small_catch')}
VARIANTS = [{"case": c, "parts": ('few_marked', 'paper', 'small_catch', 'many_marked')} for c in PICTURE if c != 'hundred']
ANSWER = solve(**PARAMS)
