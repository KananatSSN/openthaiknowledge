"""Q86: three genotypes are heterozygous, not two (ข is false)."""

from itertools import combinations_with_replacement

PICTURE = {
    'hidden': 'hidden',
    'both': 'both',
    'none': 'none',
    'twin': 'twin',
}
# person: the two alleles carried
FACTS = {
    'both': ('A', 'B'),
    'hidden': ('A', 'i'),
    'none': ('i', 'i'),
    'twin': ('B', 'B'),
}
WANTED = {
    'hidden': lambda f: len(set(f)) == 2 and group(f) == "A",
    'both': lambda f: group(f) == "AB",
    'none': lambda f: group(f) == "O",
    'twin': lambda f: group(f) == "B",
}


def solve(case='hidden', parts=('both', 'hidden', 'none', 'twin')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='hidden', parts=('both', 'hidden', 'none', 'twin')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def group(pair):
    """Blood group from two alleles."""
    return "".join(sorted(set(pair) - {"i"})) or "O"


def paper():
    """List every genotype and count."""
    all_pairs = list(combinations_with_replacement("ABi", 2))
    mixed = [p for p in all_pairs if len(set(p)) == 2]
    recessive = [p for p in all_pairs if group(p) == "O"]
    claims = {"ก": len(all_pairs) == 6, "ข": len(mixed) == 2, "ค": max(len(set(p)) for p in all_pairs) == 2, "ง": len(recessive) == 1}
    return [mark for mark, holds in claims.items() if not holds]


PARAMS = {"case": 'hidden', "parts": ('both', 'hidden', 'none', 'twin')}
VARIANTS = [{"case": c, "parts": ('none', 'both', 'twin', 'hidden')} for c in PICTURE if c != 'hidden']
ANSWER = solve(**PARAMS)
