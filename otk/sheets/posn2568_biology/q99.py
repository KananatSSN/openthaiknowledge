"""Q99: waste water rich in nutrients makes algae bloom (ข)."""

PICTURE = {
    'green': 'bloom',
    'rot': 'decay',
    'start': 'nutrients',
    'end': 'fish_kill',
}
# stage: (order, what marks it)
FACTS = {
    'nutrients': (1, 'salts pour in'),
    'bloom': (2, 'algae cover the top'),
    'decay': (3, 'bacteria use oxygen'),
    'fish_kill': (4, 'fish die'),
}
WANTED = {
    'green': lambda f: f[0] == 2,
    'rot': lambda f: f[0] == 3,
    'start': lambda f: f[0] == 1,
    'end': lambda f: f[0] == 4,
}


def solve(case='green', parts=('nutrients', 'bloom', 'decay', 'fish_kill')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='green', parts=('nutrients', 'bloom', 'decay', 'fish_kill')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'green', "parts": ('nutrients', 'bloom', 'decay', 'fish_kill')}
VARIANTS = [{"case": c, "parts": ('decay', 'nutrients', 'fish_kill', 'bloom')} for c in PICTURE if c != 'green']
ANSWER = solve(**PARAMS)
