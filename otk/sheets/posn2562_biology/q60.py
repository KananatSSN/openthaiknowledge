"""Q60: transpiration pull lifts most of the water in a tall tree (ข)."""

PICTURE = {
    'leaves': 'leaves',
    'roots': 'roots',
    'tubes': 'tubes',
    'pump': 'pump',
}
# way: (what drives it, metres it can manage)
FACTS = {
    'leaves': ('water leaving the leaves pulls', 100),
    'roots': ('the root pushes', 10),
    'tubes': ('water creeps up a thin tube', 1),
    'pump': ('air pressure pushes under a pump', 10),
}
WANTED = {
    'leaves': lambda f: f[1] == 100,
    'roots': lambda f: "root" in f[0],
    'tubes': lambda f: "tube" in f[0],
    'pump': lambda f: "air" in f[0],
}


def solve(case='leaves', parts=('leaves', 'roots', 'tubes', 'pump')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='leaves', parts=('leaves', 'roots', 'tubes', 'pump')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Check each lift against a tall tree of sixty metres."""
    thin = 2 * 0.072 / (1000 * 9.8 * 25e-6)                 # Jurin height in a pipe 25 micrometres in radius
    assert thin < FACTS["tubes"][1]
    reach = {"ก": FACTS["roots"][1], "ข": FACTS["leaves"][1], "ค": thin}
    return [mark for mark, metres in reach.items() if metres >= 60]


PARAMS = {"case": 'leaves', "parts": ('leaves', 'roots', 'tubes', 'pump')}
VARIANTS = [{"case": c, "parts": ('tubes', 'leaves', 'pump', 'roots')} for c in PICTURE if c != 'leaves']
ANSWER = solve(**PARAMS)
