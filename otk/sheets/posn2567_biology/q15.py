"""Q15: these painkillers thin the mucus and harm the stomach lining: 1 and 2 (ก)."""

PICTURE = {
    'pill': 'painkiller',
    'germ': 'bacteria',
    'stopped': 'pump_stopped',
    'well': 'usual',
}
# stomach: (mucus thick, bacteria there, acid pumped)
FACTS = {
    'painkiller': (False, False, True),
    'usual': (True, False, True),
    'bacteria': (False, True, True),
    'pump_stopped': (True, False, False),
}
WANTED = {
    'pill': lambda f: f == (False, False, True),
    'germ': lambda f: f[1],
    'stopped': lambda f: not f[2],
    'well': lambda f: f == (True, False, True),
}


def solve(case='pill', parts=('painkiller', 'usual', 'bacteria', 'pump_stopped')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='pill', parts=('painkiller', 'usual', 'bacteria', 'pump_stopped')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'pill', "parts": ('painkiller', 'usual', 'bacteria', 'pump_stopped')}
VARIANTS = [{"case": c, "parts": ('bacteria', 'painkiller', 'pump_stopped', 'usual')} for c in PICTURE if c != 'pill']
ANSWER = solve(**PARAMS)
