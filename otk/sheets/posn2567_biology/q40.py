"""Q40: some fungi are threads, some single cells, and some have swimming spores: 1 and 3 (ข)."""

PICTURE = {
    'swims': 'chytrid',
    'single': 'yeast',
    'spores': 'mould',
    'partner': 'mycorrhiza',
}
# fungus: its form
FACTS = {
    'yeast': 'single budding cells',
    'mould': 'threads',
    'chytrid': 'swimming spores',
    'mycorrhiza': 'threads round a root',
}
WANTED = {
    'swims': lambda f: f == "swimming spores",
    'single': lambda f: f == "single budding cells",
    'spores': lambda f: f == "threads",
    'partner': lambda f: f == "threads round a root",
}


def solve(case='swims', parts=('yeast', 'mould', 'chytrid', 'mycorrhiza')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='swims', parts=('yeast', 'mould', 'chytrid', 'mycorrhiza')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'swims', "parts": ('yeast', 'mould', 'chytrid', 'mycorrhiza')}
VARIANTS = [{"case": c, "parts": ('chytrid', 'yeast', 'mycorrhiza', 'mould')} for c in PICTURE if c != 'swims']
ANSWER = solve(**PARAMS)
