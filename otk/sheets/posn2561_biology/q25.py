"""Q25: the swollen part of a sweet potato is a root, not a stem (ข)."""

PICTURE = {
    'root': 'tuber',
    'float': 'float',
    'thorn': 'thorn',
    'hook': 'hook',
}
# part: (organ it grew from, new job)
FACTS = {
    'float': ('stem', 'holds air to float'),
    'thorn': ('stem', 'keeps animals off'),
    'hook': ('stem', 'holds on to a support'),
    'tuber': ('root', 'stores starch'),
}
WANTED = {
    'root': lambda f: f[0] == "root",
    'float': lambda f: "air" in f[1],
    'thorn': lambda f: "animals" in f[1],
    'hook': lambda f: "support" in f[1],
}


def solve(case='root', parts=('float', 'thorn', 'hook', 'tuber')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='root', parts=('float', 'thorn', 'hook', 'tuber')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The plant whose special part is not a stem."""
    plants = {"ก": "float", "ข": "tuber", "ค": "hook", "ง": "thorn"}
    return [mark for mark, part in plants.items() if FACTS[part][0] != "stem"]


PARAMS = {"case": 'root', "parts": ('float', 'thorn', 'hook', 'tuber')}
VARIANTS = [{"case": c, "parts": ('hook', 'float', 'tuber', 'thorn')} for c in PICTURE if c != 'root']
ANSWER = solve(**PARAMS)
