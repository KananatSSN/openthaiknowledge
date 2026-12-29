"""Q72: ladder-like cross nerves belong to flatworms, not squid (ง is wrong)."""

PICTURE = {
    'ladder': 'flatworm',
    'net': 'hydra',
    'chain': 'shrimp',
    'brain': 'squid',
}
# animal: (plan, main cords)
FACTS = {
    'hydra': ('net', 0),
    'flatworm': ('ladder', 2),
    'shrimp': ('ventral chain', 1),
    'squid': ('large brain', 0),
}
WANTED = {
    'ladder': lambda f: f[0] == "ladder",
    'net': lambda f: f[0] == "net",
    'chain': lambda f: f[0] == "ventral chain",
    'brain': lambda f: f[0] == "large brain",
}


def solve(case='ladder', parts=('hydra', 'flatworm', 'shrimp', 'squid')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='ladder', parts=('hydra', 'flatworm', 'shrimp', 'squid')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'ladder', "parts": ('hydra', 'flatworm', 'shrimp', 'squid')}
VARIANTS = [{"case": c, "parts": ('shrimp', 'hydra', 'squid', 'flatworm')} for c in PICTURE if c != 'ladder']
ANSWER = solve(**PARAMS)
