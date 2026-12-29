"""Q86: a eukaryotic flagellum is covered by the cell membrane (ก). It is also found on sperm of many-celled animals, is
built of tubulin and dynein, and the tails of many sperm beat in three dimensions."""

PICTURE = {
    'inside membrane': 'sperm',
    'cilia': 'paramecium',
    'turns': 'bacterium',
    'flows': 'amoeba',
}
# cell: (organelle, moved by, eukaryote?)
FACTS = {
    'sperm': ('one flagellum', 'dynein', True),
    'paramecium': ('many cilia', 'dynein', True),
    'bacterium': ('one flagellum', 'motor in the wall', False),
    'amoeba': ('pseudopod', 'actin', True),
}
WANTED = {
    'inside membrane': lambda f: f[0] == "one flagellum" and f[2],
    'cilia': lambda f: "cilia" in f[0],
    'turns': lambda f: not f[2],
    'flows': lambda f: f[1] == "actin",
}


def solve(case='inside membrane', parts=('sperm', 'paramecium', 'bacterium', 'amoeba')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='inside membrane', parts=('sperm', 'paramecium', 'bacterium', 'amoeba')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'inside membrane', "parts": ('sperm', 'paramecium', 'bacterium', 'amoeba')}
VARIANTS = [{"case": c, "parts": ('bacterium', 'sperm', 'amoeba', 'paramecium')} for c in PICTURE if c != 'inside membrane']
ANSWER = solve(**PARAMS)
