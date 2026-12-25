"""Q68: strand 1, TACCGA, is the template. What is the sequence of strand 3, the RNA?
AUGGCU (ง).

The generator draws other templates, and asks for the partner DNA strand as well."""

MATES = {"A": "T", "T": "A", "G": "C", "C": "G"}


def solve(template="TACCGA", strand=3):
    """Pair each base; RNA has U where DNA has T."""
    partner = "".join(MATES[base] for base in template)
    return partner if strand == 2 else partner.replace("T", "U")


def check(template="TACCGA", strand=3):
    """Find, base by base, the only one that pairs with the template."""
    pairs = {"AT", "TA", "GC", "CG"} | ({"AU"} if strand == 3 else set())
    letters = "ACGU" if strand == 3 else "ACGT"
    found = [[b for b in letters if base + b in pairs] for base in template]
    return "".join(options[0] for options in found) if all(len(o) == 1 for o in found) else None


PARAMS = {"template": "TACCGA", "strand": 3}
VARIANTS = [{"template": "TACCGA", "strand": 2}, {"template": "GCATAG", "strand": 3},
            {"template": "CTTGAC", "strand": 3}]
ANSWER = solve(**PARAMS)
