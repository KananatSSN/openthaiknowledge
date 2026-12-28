"""Q32: length of a PCR product. The reverse primer, written 3' to 5', pairs with AAACTCCTAC at bases 221-230,
so the product runs from base 61 to base 230: 170 bp (ค). The strand also reads TTTGAGGATG at 251-260, the
primer's own letters, where it cannot pair: taking that place gives the wrong answer 200."""

PAIR = dict(zip("ACGT", "TGCA"))
SEQUENCE = (
    "CTCGAGGGGCCTAGACATTGCCCTCCAGAGAGAGCACCCAACACCCTCCAGGCTTGACCG"
    "GCCAGGGTGTCCCCTTCCTATGTGGGACCGAGCAGCCCCAGGGCATCCTGCAGGGGGTGC"
    "TGGGACACCAGCTGGCCTTCAAGGTCTCTGCCTCCCTCCAGCCACCCCACTACACGCTGC"
    "TGGGATCCTGGATCTCAGCTCCCTGGCCGACAACACTGGCAAACTCCTACTCATCCACGA"
    "AGGCCCTCCTTTTGAGGATGGTCCTTCCCAGCCTGGCAGTCTGTTCCTCACACACCTTGT"
)


def solve(sequence=SEQUENCE, forward="GCCAGGGTGT", reverse="TTTGAGGATG"):
    """``reverse`` is written 3' to 5', in the order in which it lies along the strand."""
    first = sequence.index(forward)
    site = "".join(PAIR[base] for base in reverse)
    return sequence.index(site) + len(site) - first


def check(sequence=SEQUENCE, forward="GCCAGGGTGT", reverse="TTTGAGGATG"):
    """Copy the strands as the enzyme does and measure the double strand with a primer at each end."""
    other = "".join(PAIR[base] for base in sequence)                  # read 3' to 5'
    starts = [k for k in range(len(other)) if all(
        k + i < len(other) and PAIR[base] == other[k + i] for i, base in enumerate(forward))]
    copies = [sequence[k:] for k in starts]                           # new strands from the forward primer
    lengths = {k + len(reverse) for copy in copies for k in range(len(copy) - len(reverse) + 1)
               if all(PAIR[a] == b for a, b in zip(reverse, copy[k:]))}
    return lengths.pop() if len(lengths) == 1 else None


PARAMS = {"sequence": SEQUENCE, "forward": "GCCAGGGTGT", "reverse": "TTTGAGGATG"}
VARIANTS = [{"sequence": SEQUENCE, "forward": f, "reverse": r} for f, r in (
    ("GAGGGGCCTA", "GACCGGAAGT"), ("CCTATGTGGG", "ACCCTAGGAC"), ("ACACCAGCTG", "GGAAAACTCC"))]
ANSWER = solve(**PARAMS)
