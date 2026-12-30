"""Q2: the Golgi body makes lysosomes and handles proteins for export (ง)."""

PICTURE = {
    'lysosome': 'bud',
    'endocytosis': 'swallow',
    'transcription': 'copy',
    'exocytosis': 'release',
}
# event: (where it happens, what happens)
FACTS = {
    'swallow': ('cell membrane', 'takes a bag in'),
    'bud': ('golgi body', 'sends off a bag of digesting enzymes'),
    'copy': ('nucleus', 'writes RNA from DNA'),
    'release': ('cell membrane', 'empties a bag of protein outside'),
}
WANTED = {
    'lysosome': lambda f: "golgi" in f[0],
    'endocytosis': lambda f: "in" in f[1].split(),
    'transcription': lambda f: "RNA" in f[1],
    'exocytosis': lambda f: "outside" in f[1],
}


def solve(case='lysosome', parts=('swallow', 'bud', 'copy', 'release')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='lysosome', parts=('swallow', 'bud', 'copy', 'release')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Jobs in which the Golgi body takes part."""
    needs = {"A": {"cell membrane"}, "B": {FACTS["bud"][0]}, "C": {FACTS["copy"][0]}, "D": {"ribosome", "golgi body", "cell membrane"}}
    true = {job for job, places in needs.items() if "golgi body" in places}
    rows = {"ก": {"A"}, "ข": {"A", "B"}, "ค": {"C", "D"}, "ง": {"B", "D"}}
    return [mark for mark, row in rows.items() if row == true]


PARAMS = {"case": 'lysosome', "parts": ('swallow', 'bud', 'copy', 'release')}
VARIANTS = [{"case": c, "parts": ('copy', 'swallow', 'release', 'bud')} for c in PICTURE if c != 'lysosome']
ANSWER = solve(**PARAMS)
