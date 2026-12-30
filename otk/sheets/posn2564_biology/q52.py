"""Q52: PCR starts from short DNA primers, not RNA ones (ค is the false claim)."""

PICTURE = {
    'rna': 'cell',
    'pair': 'sit',
    'part': 'part',
    'build': 'build',
}
# step: (degrees Celsius, what happens, what starts the new strand)
FACTS = {
    'part': (95, 'strands come apart', None),
    'sit': (55, 'short primers pair', 'DNA'),
    'build': (72, 'polymerase builds strands', 'DNA'),
    'cell': (37, 'a cell copies its DNA', 'RNA'),
}
WANTED = {
    'rna': lambda f: f[2] == "RNA",
    'pair': lambda f: "pair" in f[1],
    'part': lambda f: "apart" in f[1],
    'build': lambda f: f[0] == 72,
}


def solve(case='rna', parts=('part', 'sit', 'build', 'cell')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='rna', parts=('part', 'sit', 'build', 'cell')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Which claim about copying DNA in a tube is false."""
    tube = {FACTS["sit"][2], FACTS["build"][2]}
    claims = {"ก": True, "ข": True, "ค": tube == {"RNA"}, "ง": FACTS["build"][0] > 60}
    return [mark for mark, holds in claims.items() if not holds]


PARAMS = {"case": 'rna', "parts": ('part', 'sit', 'build', 'cell')}
VARIANTS = [{"case": c, "parts": ('build', 'part', 'cell', 'sit')} for c in PICTURE if c != 'rna']
ANSWER = solve(**PARAMS)
