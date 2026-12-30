"""Q9: plasmolysis, turgor and the two names of the liquids are right; osmosis needs no ATP (ข)."""

PICTURE = {
    'pulled': 'pulled',
    'firm': 'firm',
    'burst': 'burst',
    'shrunk': 'shrunk',
}
# cell: (kind, liquid)
FACTS = {
    'shrunk': ('red cell', 'sucrose'),
    'burst': ('red cell', 'water'),
    'pulled': ('plant', 'sucrose'),
    'firm': ('plant', 'water'),
}
WANTED = {
    'pulled': lambda f: state(*f) == "plasmolysed",
    'firm': lambda f: state(*f) == "turgid",
    'burst': lambda f: state(*f) == "burst",
    'shrunk': lambda f: state(*f) == "shrunk",
}


def solve(case='pulled', parts=('shrunk', 'burst', 'pulled', 'firm')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='pulled', parts=('shrunk', 'burst', 'pulled', 'firm')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def state(kind, liquid, outside={"sucrose": 0.6, "water": 0.0}, inside=0.3):
    """Water moves towards the stronger side; a wall holds the cell's shape."""
    leaves = outside[liquid] > inside
    if kind == "plant":
        return "plasmolysed" if leaves else "turgid"
    return "shrunk" if leaves else "burst"


def paper():
    """Which numbered claims hold."""
    true = {1: state("plant", "sucrose") == "plasmolysed", 2: state("plant", "water") == "turgid", 3: state("red cell", "sucrose") == "shrunk", 4: False}
    rows = {"ก": {1, 2}, "ข": {1, 2, 3}, "ค": {1, 3, 4}, "ง": {2, 3, 4}}
    return [mark for mark, row in rows.items() if row == {n for n, holds in true.items() if holds}]


PARAMS = {"case": 'pulled', "parts": ('shrunk', 'burst', 'pulled', 'firm')}
VARIANTS = [{"case": c, "parts": ('pulled', 'shrunk', 'firm', 'burst')} for c in PICTURE if c != 'pulled']
ANSWER = solve(**PARAMS)
