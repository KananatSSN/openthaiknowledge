"""Q7: metaphase II, metaphase I and anaphase, read from micrographs of microspore making (ข)."""

PICTURE = {
    'oocyte': 'second',
    'metaphase': 'pairs',
    'anaphase': 'apart',
    'tetrad': 'four',
}
# picture: (cells side by side, what the chromosomes do)
FACTS = {
    'pairs': (1, 'pairs lined up'),
    'apart': (1, 'pairs pulled apart'),
    'second': (2, 'single chromosomes lined up'),
    'four': (4, 'resting nuclei'),
}
WANTED = {
    'oocyte': lambda f: f[0] == 2,
    'metaphase': lambda f: f[1] == "pairs lined up",
    'anaphase': lambda f: "apart" in f[1],
    'tetrad': lambda f: f[0] == 4,
}


def solve(case='oocyte', parts=('pairs', 'apart', 'second', 'four')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='oocyte', parts=('pairs', 'apart', 'second', 'four')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Rows of the paper's table whose three claims are all true (A metaphase II, B metaphase I, C anaphase)."""
    rows = {"ก": (True, True, False),  # metaphase I does not follow C
            "ข": (True, True, True),
            "ค": (False, True, False),  # anaphase I does not follow A
            "ง": (False, True, False)}  # crossing over came before A
    return [mark for mark, claims in rows.items() if all(claims)]


PARAMS = {"case": 'oocyte', "parts": ('pairs', 'apart', 'second', 'four')}
VARIANTS = [{"case": c, "parts": ('second', 'pairs', 'four', 'apart')} for c in PICTURE if c != 'oocyte']
ANSWER = solve(**PARAMS)
