"""Q13: sons with the allele are lost, so every woman with the disease is heterozygous (ค)."""

PICTURE = {
    'marked': 'marked',
    'lost': 'lost',
    'boy': 'boy',
    'girl': 'girl',
}
# child: (sex chromosomes, disease alleles)
FACTS = {
    'girl': ('XX', 0),
    'marked': ('XX', 1),
    'boy': ('XY', 0),
    'lost': ('XY', 1),
}
WANTED = {
    'marked': lambda f: f == ("XX", 1),
    'lost': lambda f: f == ("XY", 1),
    'boy': lambda f: f == ("XY", 0),
    'girl': lambda f: f == ("XX", 0),
}


def solve(case='marked', parts=('girl', 'marked', 'boy', 'lost')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='marked', parts=('girl', 'marked', 'boy', 'lost')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Cross X(sick)X(well) with X(well)Y and test the claims."""
    children = [(("XX" if p == "X" else "XY"), m) for m in (1, 0) for p in "XY"]
    assert sorted(children) == sorted(FACTS.values())       # the 1:1:1:1 of the paper
    born_men = [n for sex, n in children if sex == "XY" and n == 0]
    # a second allele in a woman would have to come from a father who has it, and none is born
    claims = {"ก": False, "ข": False, "ค": all(n == 0 for n in born_men), "ง": any(born_men)}
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'marked', "parts": ('girl', 'marked', 'boy', 'lost')}
VARIANTS = [{"case": c, "parts": ('boy', 'girl', 'lost', 'marked')} for c in PICTURE if c != 'marked']
ANSWER = solve(**PARAMS)
