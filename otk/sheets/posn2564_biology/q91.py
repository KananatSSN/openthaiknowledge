"""Q91: camouflage, drug resistance and finch beaks are all inherited adaptations (ง)."""

PICTURE = {
    'trained': 'arm',
    'hidden': 'moth',
    'resist': 'germs',
    'beaks': 'finch',
}
# change: (what changed, passed on to the young)
FACTS = {
    'moth': ('hidden by its colours', True),
    'germs': ('lives beside the medicine', True),
    'finch': ('beak shaped for its food', True),
    'arm': ('grown big by training', False),
}
WANTED = {
    'trained': lambda f: not f[1],
    'hidden': lambda f: "hidden" in f[0],
    'resist': lambda f: "medicine" in f[0],
    'beaks': lambda f: "beak" in f[0],
}


def solve(case='trained', parts=('moth', 'germs', 'finch', 'arm')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='trained', parts=('moth', 'germs', 'finch', 'arm')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Every example that the young inherit counts; the last option takes all three."""
    shown = {"ก": "moth", "ข": "germs", "ค": "finch"}
    good = [mark for mark, name in shown.items() if FACTS[name][1]]
    return ["ง"] if len(good) == len(shown) else good


PARAMS = {"case": 'trained', "parts": ('moth', 'germs', 'finch', 'arm')}
VARIANTS = [{"case": c, "parts": ('finch', 'moth', 'arm', 'germs')} for c in PICTURE if c != 'trained']
ANSWER = solve(**PARAMS)
