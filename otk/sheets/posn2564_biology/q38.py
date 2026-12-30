"""Q38: many viruses hold DNA, so 'only RNA' is false (ข)."""

PICTURE = {
    'phage': 'phage',
    'rna': 'flu',
    'bare': 'bacterium',
    'nucleus': 'yeast',
}
# thing: what it is made of
FACTS = {
    'bacterium': 'cell with DNA but no nucleus',
    'phage': 'DNA in a protein coat with a tail',
    'flu': 'RNA in a coat with a spiky envelope',
    'yeast': 'cell with a nucleus',
}
WANTED = {
    'phage': lambda f: "tail" in f,
    'rna': lambda f: f.startswith("RNA"),
    'bare': lambda f: "no nucleus" in f,
    'nucleus': lambda f: f.endswith("with a nucleus"),
}


def solve(case='phage', parts=('bacterium', 'phage', 'flu', 'yeast')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='phage', parts=('bacterium', 'phage', 'flu', 'yeast')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Which claim about bacteria and viruses is false."""
    virus_genomes = {FACTS["phage"].split()[0], FACTS["flu"].split()[0]}
    claims = {"ก": True, "ข": virus_genomes == {"RNA"}, "ค": "no nucleus" in FACTS["bacterium"], "ง": "coat" in FACTS["phage"]}
    return [mark for mark, holds in claims.items() if not holds]


PARAMS = {"case": 'phage', "parts": ('bacterium', 'phage', 'flu', 'yeast')}
VARIANTS = [{"case": c, "parts": ('flu', 'bacterium', 'yeast', 'phage')} for c in PICTURE if c != 'phage']
ANSWER = solve(**PARAMS)
