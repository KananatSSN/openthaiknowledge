"""Q76: an Anopheles mosquito feeds on blood, houses the malaria parasite and carries it (ก)."""

PICTURE = {
    'all': 'mosquito',
    'inside': 'tapeworm',
    'carrier': 'carp',
    'nest': 'koel',
}
# living thing: its roles
FACTS = {
    'mosquito': ('host', 'parasite', 'vector'),
    'tapeworm': ('parasite',),
    'carp': ('host',),
    'koel': ('brood parasite',),
}
WANTED = {
    'all': lambda f: set(f) == {"host", "parasite", "vector"},
    'inside': lambda f: f == ("parasite",),
    'carrier': lambda f: f == ("host",),
    'nest': lambda f: "brood" in f[0],
}


def solve(case='all', parts=('mosquito', 'tapeworm', 'carp', 'koel')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='all', parts=('mosquito', 'tapeworm', 'carp', 'koel')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'all', "parts": ('mosquito', 'tapeworm', 'carp', 'koel')}
VARIANTS = [{"case": c, "parts": ('carp', 'mosquito', 'koel', 'tapeworm')} for c in PICTURE if c != 'all']
ANSWER = solve(**PARAMS)
