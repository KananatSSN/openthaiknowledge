"""Q49: one kind of tRNA carries one kind of amino acid only (ง is the false claim)."""

PICTURE = {
    'load': 'load',
    'splice': 'splice',
    'copy': 'copy',
    'read': 'read',
}
# step: what happens
FACTS = {
    'copy': 'RNA is copied from DNA',
    'splice': 'introns are cut out',
    'load': 'one kind of amino acid is loaded on a tRNA',
    'read': 'a ribosome reads the mRNA',
}
WANTED = {
    'load': lambda f: "loaded" in f,
    'splice': lambda f: "introns" in f,
    'copy': lambda f: "copied" in f,
    'read': lambda f: "ribosome" in f,
}


def solve(case='load', parts=('copy', 'splice', 'load', 'read')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='load', parts=('copy', 'splice', 'load', 'read')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Which claim about yeast is false."""
    codons_for_leucine = 6
    claims = {"ก": "reads" in FACTS["read"], "ข": codons_for_leucine > 1, "ค": "introns" in FACTS["splice"], "ง": "one kind" not in FACTS["load"]}
    return [mark for mark, holds in claims.items() if not holds]


PARAMS = {"case": 'load', "parts": ('copy', 'splice', 'load', 'read')}
VARIANTS = [{"case": c, "parts": ('load', 'copy', 'read', 'splice')} for c in PICTURE if c != 'load']
ANSWER = solve(**PARAMS)
