"""Q16: the sucrose of cane juice is split by an enzyme of the small intestine (ข)."""

PICTURE = {
    'cane': 'villus',
    'chew': 'mouth',
    'acid': 'stomach',
    'juice': 'pancreas',
}
# organ: what its enzyme splits
FACTS = {
    'mouth': 'starch, first cut',
    'stomach': 'protein',
    'pancreas': 'starch, juice into the gut',
    'villus': 'table sugar',
}
WANTED = {
    'cane': lambda f: "sugar" in f,
    'chew': lambda f: "first" in f,
    'acid': lambda f: f == "protein",
    'juice': lambda f: "juice" in f,
}


def solve(case='cane', parts=('mouth', 'stomach', 'pancreas', 'villus')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='cane', parts=('mouth', 'stomach', 'pancreas', 'villus')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'cane', "parts": ('mouth', 'stomach', 'pancreas', 'villus')}
VARIANTS = [{"case": c, "parts": ('pancreas', 'mouth', 'villus', 'stomach')} for c in PICTURE if c != 'cane']
ANSWER = solve(**PARAMS)
