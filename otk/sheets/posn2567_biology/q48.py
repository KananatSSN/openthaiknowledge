"""Q48: the first new nucleotide joins the 3' end of an RNA primer, not of a deoxyribonucleotide (ข is wrong)."""

PICTURE = {
    'start': 'primer',
    'unzip': 'helicase',
    'seal': 'ligase',
    'build': 'polymerase',
}
# part: its work
FACTS = {
    'helicase': 'breaks hydrogen bonds',
    'primer': 'RNA start',
    'polymerase': 'adds nucleotides',
    'ligase': 'seals gaps',
}
WANTED = {
    'start': lambda f: f == "RNA start",
    'unzip': lambda f: f == "breaks hydrogen bonds",
    'seal': lambda f: f == "seals gaps",
    'build': lambda f: f == "adds nucleotides",
}


def solve(case='start', parts=('helicase', 'primer', 'polymerase', 'ligase')):
    return parts.index(PICTURE[case]) + 1


def check(case='start', parts=('helicase', 'primer', 'polymerase', 'ligase')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'start', "parts": ('helicase', 'primer', 'polymerase', 'ligase')}
VARIANTS = [{"case": c, "parts": ('polymerase', 'helicase', 'ligase', 'primer')} for c in PICTURE if c != 'start']
ANSWER = solve(**PARAMS)
