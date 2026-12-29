"""Q34: cortisone is a hormone, not a neurotransmitter: c only (ค)."""

PICTURE = {
    'synapse': 'transmitter',
    'cortex': 'steroid',
    'both': 'neurohormone',
    'near': 'local',
}
# messenger: (made by a nerve cell, carried in blood, where the receptor is)
FACTS = {
    'transmitter': (True, False, 'membrane'),
    'steroid': (False, True, 'inside'),
    'neurohormone': (True, True, 'membrane'),
    'local': (False, False, 'membrane'),
}
WANTED = {
    'synapse': lambda f: f[0] and not f[1],
    'cortex': lambda f: f[2] == "inside",
    'both': lambda f: f[0] and f[1],
    'near': lambda f: not f[0] and not f[1],
}


def solve(case='synapse', parts=('transmitter', 'steroid', 'neurohormone', 'local')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='synapse', parts=('transmitter', 'steroid', 'neurohormone', 'local')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'synapse', "parts": ('transmitter', 'steroid', 'neurohormone', 'local')}
VARIANTS = [{"case": c, "parts": ('neurohormone', 'transmitter', 'local', 'steroid')} for c in PICTURE if c != 'synapse']
ANSWER = solve(**PARAMS)
