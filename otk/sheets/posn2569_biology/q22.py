"""Q22: genes A and B lie on chromosomes 1 and 5, so they assort independently (ข)."""

from math import exp

#: Genes of an AaBb plant: the chromosomes, each a list of (allele, place from 0 to 1).
GENE_PLACES = {
    "different_pairs": ((("A", 0.3),), (("a", 0.3),), (("B", 0.3),), (("b", 0.3),)),
    "close_ab": ((("A", 0.62), ("B", 0.76)), (("a", 0.62), ("b", 0.76))),
    "close_mixed": ((("A", 0.62), ("b", 0.76)), (("a", 0.62), ("B", 0.76))),
    "far_apart": ((("A", 0.08), ("B", 0.92)), (("a", 0.08), ("b", 0.92))),
}
PICTURE = {"independent": "different_pairs", "mostly AB and ab": "close_ab", "mostly Ab and aB": "close_mixed",
           "linked, most crossing over": "far_apart"}


def solve(case='independent', parts=('different_pairs', 'close_ab', 'close_mixed', 'far_apart')):
    return "ABCD"[parts.index(PICTURE[case])]


def share_ab(part):
    """The share of AB and ab gametes; a chromosome is taken as 1.5 crossovers long (Haldane's map)."""
    rods = GENE_PLACES[part]
    if len(rods) == 4:
        return 0.5
    (one, a), (two, b) = rods[0]
    recombinant = 0.5 * (1 - exp(-2 * 1.5 * abs(a - b)))
    return 1 - recombinant if one.isupper() == two.isupper() else recombinant


def check(case="independent", parts=('different_pairs', 'close_ab', 'close_mixed', 'far_apart')):
    linked = {part: len(GENE_PLACES[part]) == 2 for part in parts}
    wanted = {"independent": lambda p: share_ab(p) == 0.5,
              "mostly AB and ab": lambda p: share_ab(p) > 0.8,
              "mostly Ab and aB": lambda p: share_ab(p) < 0.2,
              "linked, most crossing over": lambda p: linked[p] and abs(share_ab(p) - 0.5) == min(
                  abs(share_ab(q) - 0.5) for q in parts if linked[q])}[case]
    found = [mark for mark, part in zip("ABCD", parts) if wanted(part)]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'independent', "parts": ('different_pairs', 'close_ab', 'close_mixed', 'far_apart')}
VARIANTS = [{"case": c, "parts": ('close_mixed', 'different_pairs', 'far_apart', 'close_ab')} for c in PICTURE if c != 'independent']
ANSWER = solve(**PARAMS)
