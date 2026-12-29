"""Q49: the round body on the message is the ribosome, which makes peptide bonds (ค)."""

PICTURE = {
    'bond': 'ribosome',
    'dna': 'template',
    'read': 'codon',
    'match': 'anticodon',
}
# part: what it is
FACTS = {
    'template': 'DNA',
    'codon': 'messenger RNA',
    'anticodon': 'transfer RNA',
    'ribosome': 'makes peptide bonds',
}
WANTED = {
    'bond': lambda f: f == "makes peptide bonds",
    'dna': lambda f: f == "DNA",
    'read': lambda f: f == "messenger RNA",
    'match': lambda f: f == "transfer RNA",
}


def solve(case='bond', parts=('template', 'codon', 'anticodon', 'ribosome')):
    return parts.index(PICTURE[case]) + 1


def check(case='bond', parts=('template', 'codon', 'anticodon', 'ribosome')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'bond', "parts": ('template', 'codon', 'anticodon', 'ribosome')}
VARIANTS = [{"case": c, "parts": ('anticodon', 'template', 'ribosome', 'codon')} for c in PICTURE if c != 'bond']
ANSWER = solve(**PARAMS)
