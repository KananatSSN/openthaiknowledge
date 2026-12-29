"""Q24: the coding sequence keeps its number of codons, but there is neither mRNA nor protein: a deletion in
the promoter (ข), so RNA polymerase cannot start. The other three changes leave the mRNA."""

PICTURE = {
    'no mRNA': 'promoter',
    'mRNA, wrong start': 'start_codon',
    'reading frame shifts': 'coding',
    'protein too long': 'stop_codon',
}
# part changed: (mRNA still made?, translation starts as usual?, effect on the protein)
FACTS = {
    'promoter': (False, False, 'none'),
    'start_codon': (True, False, 'none or short'),
    'coding': (True, True, 'frame shifts'),
    'stop_codon': (True, True, 'longer'),
}
WANTED = {
    'no mRNA': lambda f: not f[0],
    'mRNA, wrong start': lambda f: f[0] and not f[1],
    'reading frame shifts': lambda f: f[2] == "frame shifts",
    'protein too long': lambda f: f[2] == "longer",
}


def solve(case='no mRNA', parts=('promoter', 'start_codon', 'coding', 'stop_codon')):
    return parts.index(PICTURE[case]) + 1


def check(case='no mRNA', parts=('promoter', 'start_codon', 'coding', 'stop_codon')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'no mRNA', "parts": ('promoter', 'start_codon', 'coding', 'stop_codon')}
VARIANTS = [{"case": c, "parts": ('coding', 'promoter', 'stop_codon', 'start_codon')} for c in PICTURE if c != 'no mRNA']
ANSWER = solve(**PARAMS)
