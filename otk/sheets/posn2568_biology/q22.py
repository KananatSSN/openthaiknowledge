"""Q22: anticodon 3'-UAC-5' pairs with codon 5'-AUG-3', so a codon written 3'-AUG-5' is wrong (ก)."""

PICTURE = {
    'start': 'met',
    'reverse': 'val',
    'template': 'trp',
    'coding': 'phe',
}
# amino acid: (anticodon from its 3' end, codon from its 5' end)
FACTS = {
    'met': ('UAC', 'AUG'),
    'val': ('CAU', 'GUA'),
    'trp': ('ACC', 'UGG'),
    'phe': ('AAA', 'UUU'),
}
WANTED = {
    'start': lambda f: f[1] == "AUG",
    'reverse': lambda f: f[1] == "GUA",
    'template': lambda f: f[0] == "ACC",
    'coding': lambda f: f[1].replace("U", "T") == "TTT",
}


def solve(case='start', parts=('met', 'val', 'trp', 'phe')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='start', parts=('met', 'val', 'trp', 'phe')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'start', "parts": ('met', 'val', 'trp', 'phe')}
VARIANTS = [{"case": c, "parts": ('trp', 'met', 'phe', 'val')} for c in PICTURE if c != 'start']
ANSWER = solve(**PARAMS)
