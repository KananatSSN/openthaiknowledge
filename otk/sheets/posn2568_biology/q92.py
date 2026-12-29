"""Q92: truffles make ascospores and smuts make basidiospores (ข)."""

PICTURE = {
    'sac': 'truffle',
    'club': 'smut',
    'swim': 'chytrid',
    'black': 'bread_mould',
}
# fungus: (group, spore shown)
FACTS = {
    'truffle': ('ascomycete', 'ascospore'),
    'smut': ('basidiomycete', 'basidiospore'),
    'bread_mould': ('zygomycete', 'sporangiospore'),
    'chytrid': ('chytrid', 'zoospore'),
}
WANTED = {
    'sac': lambda f: f[1] == "ascospore",
    'club': lambda f: f[1] == "basidiospore",
    'swim': lambda f: f[1] == "zoospore",
    'black': lambda f: f[1] == "sporangiospore",
}


def solve(case='sac', parts=('truffle', 'smut', 'bread_mould', 'chytrid')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='sac', parts=('truffle', 'smut', 'bread_mould', 'chytrid')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'sac', "parts": ('truffle', 'smut', 'bread_mould', 'chytrid')}
VARIANTS = [{"case": c, "parts": ('bread_mould', 'truffle', 'chytrid', 'smut')} for c in PICTURE if c != 'sac']
ANSWER = solve(**PARAMS)
