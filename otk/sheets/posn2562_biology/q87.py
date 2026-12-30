"""Q87: red and white washed together to pink is like incomplete dominance (ก)."""

PICTURE = {
    'blend': 'blend',
    'both': 'both',
    'red': 'red',
    'white': 'white',
}
# child: its flower
FACTS = {
    'red': 'all red',
    'white': 'all white',
    'blend': 'pink all over',
    'both': 'red patches and white patches',
}
WANTED = {
    'blend': lambda f: "pink" in f,
    'both': lambda f: "patches" in f,
    'red': lambda f: f == "all red",
    'white': lambda f: f == "all white",
}


def solve(case='blend', parts=('red', 'white', 'blend', 'both')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='blend', parts=('red', 'white', 'blend', 'both')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Liken each everyday change to a pattern."""
    likeness = {"ก": "blend", "ข": "both", "ค": "both", "ง": "red"}     # mixed, spotted, stitched, covered
    return [mark for mark, name in likeness.items() if "pink" in FACTS[name]]


PARAMS = {"case": 'blend', "parts": ('red', 'white', 'blend', 'both')}
VARIANTS = [{"case": c, "parts": ('blend', 'red', 'both', 'white')} for c in PICTURE if c != 'blend']
ANSWER = solve(**PARAMS)
