"""Q95: hours of muscle work lower blood sugar and so raise glucagon (ข)."""

PICTURE = {
    'run': 'run',
    'meal': 'meal',
    'shot': 'shot',
    'rest': 'rest',
}
# state: (blood sugar, glucagon)
FACTS = {
    'run': ('down', 'up'),
    'meal': ('up', 'down'),
    'shot': ('up', 'up'),
    'rest': ('level', 'level'),
}
WANTED = {
    'run': lambda f: f == ("down", "up"),
    'meal': lambda f: f == ("up", "down"),
    'shot': lambda f: f == ("up", "up"),
    'rest': lambda f: set(f) == {"level"},
}


def solve(case='run', parts=('run', 'meal', 'shot', 'rest')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='run', parts=('run', 'meal', 'shot', 'rest')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Working muscle takes sugar; the pancreas answers the fall."""
    sugar = "down"
    glucagon = {"down": "up", "up": "down"}[sugar]
    rows = {"ก": ("down", "down"), "ข": ("down", "up"), "ค": ("up", "down"), "ง": ("up", "up")}
    return [mark for mark, row in rows.items() if row == (sugar, glucagon) == FACTS["run"]]


PARAMS = {"case": 'run', "parts": ('run', 'meal', 'shot', 'rest')}
VARIANTS = [{"case": c, "parts": ('shot', 'run', 'rest', 'meal')} for c in PICTURE if c != 'run']
ANSWER = solve(**PARAMS)
