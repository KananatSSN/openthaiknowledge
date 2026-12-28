"""Q4: which polysaccharide should the enzymes of Trichoderma reesei be tested on, to make bioethanol from rice
straw? Straw is mostly cellulose, and the fungus makes cellulase: glucose joined by beta-1,4 bonds,
unbranched and insoluble (ก)."""

PICTURE = {
    'cellulase': 'cellulose',
    'starch without branches': 'amylose',
    'animal store': 'glycogen',
    'pentose sugars': 'arabinoxylan',
}
# polymer: (bond of the main chain, branched?, made of glucose?)
FACTS = {
    'cellulose': ('beta', False, True),
    'amylose': ('alpha', False, True),
    'glycogen': ('alpha', True, True),
    'arabinoxylan': ('beta', True, False),
}
WANTED = {
    'cellulase': lambda f: f[0] == "beta" and f[2],
    'starch without branches': lambda f: f[0] == "alpha" and not f[1],
    'animal store': lambda f: f[0] == "alpha" and f[1],
    'pentose sugars': lambda f: not f[2],
}


def solve(case='cellulase', parts=('cellulose', 'amylose', 'glycogen', 'arabinoxylan')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='cellulase', parts=('cellulose', 'amylose', 'glycogen', 'arabinoxylan')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'cellulase', "parts": ('cellulose', 'amylose', 'glycogen', 'arabinoxylan')}
VARIANTS = [{"case": c, "parts": ('glycogen', 'cellulose', 'arabinoxylan', 'amylose')} for c in PICTURE if c != 'cellulase']
ANSWER = solve(**PARAMS)
