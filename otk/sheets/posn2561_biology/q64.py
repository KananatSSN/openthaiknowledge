"""Q64: sperm that cannot swim must be put into the egg: ICSI (ค)."""

PICTURE = {
    'icsi': 'icsi',
    'ai': 'ai',
    'gift': 'gift',
    'zift': 'zift',
}
# method: (what goes in, where, must the sperm swim to the egg?)
FACTS = {
    'icsi': ('one sperm', 'into the egg itself', False),
    'ai': ('sperm', 'into the womb', True),
    'gift': ('eggs and sperm', 'into the egg tube', True),
    'zift': ('zygote', 'into the egg tube', True),
}
WANTED = {
    'icsi': lambda f: not f[2],
    'ai': lambda f: "womb" in f[1],
    'gift': lambda f: "eggs" in f[0],
    'zift': lambda f: f[0] == "zygote",
}


def solve(case='icsi', parts=('icsi', 'ai', 'gift', 'zift')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='icsi', parts=('icsi', 'ai', 'gift', 'zift')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The method for a man whose sperm have faulty tails."""
    options = {"ก": "gift", "ข": "ai", "ค": "icsi", "ง": "zift"}
    return [mark for mark, name in options.items() if not FACTS[name][2]]


PARAMS = {"case": 'icsi', "parts": ('icsi', 'ai', 'gift', 'zift')}
VARIANTS = [{"case": c, "parts": ('gift', 'icsi', 'zift', 'ai')} for c in PICTURE if c != 'icsi']
ANSWER = solve(**PARAMS)
