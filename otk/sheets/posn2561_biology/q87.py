"""Q87: ligase joins what a restriction enzyme cuts (ค)."""

PICTURE = {
    'cut': 'cut',
    'join': 'join',
    'unzip': 'unzip',
    'copy': 'copy',
}
# enzyme: what it does
FACTS = {
    'cut': 'cuts both strands at a set word',
    'join': 'seals the gap between two pieces',
    'unzip': 'pulls the two strands apart',
    'copy': 'adds new nucleotides along a strand',
}
WANTED = {
    'cut': lambda f: f.startswith("cuts"),
    'join': lambda f: "seals" in f,
    'unzip': lambda f: "apart" in f,
    'copy': lambda f: "adds" in f,
}


def solve(case='cut', parts=('cut', 'join', 'unzip', 'copy')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='cut', parts=('cut', 'join', 'unzip', 'copy')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The enzyme that undoes a restriction enzyme's cut."""
    undoes = {"cuts": "seals", "seals": "cuts"}
    wanted = undoes[FACTS["cut"].split()[0]]
    options = {"ก": FACTS["copy"], "ข": "lays short RNA starters", "ค": FACTS["join"], "ง": FACTS["unzip"]}
    return [mark for mark, job in options.items() if job.split()[0] == wanted]


PARAMS = {"case": 'cut', "parts": ('cut', 'join', 'unzip', 'copy')}
VARIANTS = [{"case": c, "parts": ('unzip', 'cut', 'copy', 'join')} for c in PICTURE if c != 'cut']
ANSWER = solve(**PARAMS)
