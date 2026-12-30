"""Q100: the thin stretch A has resting long muscles, the thick stretch B resting ring muscles (ง)."""

PICTURE = {
    'thin': 'thin',
    'thick': 'thick',
    'bristle': 'bristle',
    'fluid': 'fluid',
}
# spot: what is there
FACTS = {
    'thin': 'ring muscles shorten and long muscles rest',
    'thick': 'long muscles shorten and ring muscles rest',
    'bristle': 'grips the soil',
    'fluid': 'body fluid that keeps its volume',
}
WANTED = {
    'thin': lambda f: f.startswith("ring"),
    'thick': lambda f: f.startswith("long"),
    'bristle': lambda f: "grips" in f,
    'fluid': lambda f: "fluid" in f,
}


def solve(case='thin', parts=('thin', 'thick', 'bristle', 'fluid')):
    return parts.index(PICTURE[case]) + 1


def check(case='thin', parts=('thin', 'thick', 'bristle', 'fluid')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Long muscle in the thin stretch, ring muscle in the thick one."""
    long_in_thin = "rests" if "long muscles rest" in FACTS["thin"] else "shortens"
    ring_in_thick = "rests" if "ring muscles rest" in FACTS["thick"] else "shortens"
    rows = {"ก": ("shortens", "shortens"), "ข": ("shortens", "rests"), "ค": ("rests", "shortens"), "ง": ("rests", "rests")}
    return [mark for mark, row in rows.items() if row == (long_in_thin, ring_in_thick)]


PARAMS = {"case": 'thin', "parts": ('thin', 'thick', 'bristle', 'fluid')}
VARIANTS = [{"case": c, "parts": ('bristle', 'thin', 'fluid', 'thick')} for c in PICTURE if c != 'thin']
ANSWER = solve(**PARAMS)
