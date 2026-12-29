"""Q82: the two plants make 16 and 64 kinds of gametes, not 8 and 24, so ง is the false claim."""

from itertools import product

PICTURE = {
    'eight': 'triple',
    'four': 'double',
    'two': 'single',
    'one': 'none',
}
# plant: its genotype
FACTS = {
    'none': 'aaBBccDD',
    'single': 'AABbCCdd',
    'double': 'AaBBCcDD',
    'triple': 'AaBbCCDd',
}
WANTED = {
    'eight': lambda f: kinds(f) == 8,
    'four': lambda f: kinds(f) == 4,
    'two': lambda f: kinds(f) == 2,
    'one': lambda f: kinds(f) == 1,
}


def solve(case='eight', parts=('none', 'single', 'double', 'triple')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='eight', parts=('none', 'single', 'double', 'triple')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def gametes(genotype):
    """Every gamete the genotype can make, one letter from each pair."""
    return set(product(*zip(genotype[::2], genotype[1::2])))


def kinds(genotype):
    """How many different gametes."""
    return len(gametes(genotype))


def paper():
    """Cross the paper's two plants gene by gene and test the four claims."""
    one, two = "AABbCCddEeFfGg", "AaBbCcDdEeffGg"
    genes = [[{x, y} for x in one[k:k + 2] for y in two[k:k + 2]] for k in range(0, 14, 2)]
    looks = 1
    for young in genes:
        looks *= len({any(letter.isupper() for letter in child) for child in young})
    claims = {"ก": looks == 32, "ข": all(any(any(x.isupper() for x in child) for child in young) for young in genes),
              "ค": all(any(len(child) == 1 for child in young) for young in genes), "ง": (kinds(one), kinds(two)) == (8, 24)}
    return [mark for mark, holds in claims.items() if not holds]


PARAMS = {"case": 'eight', "parts": ('none', 'single', 'double', 'triple')}
VARIANTS = [{"case": c, "parts": ('double', 'none', 'triple', 'single')} for c in PICTURE if c != 'eight']
ANSWER = solve(**PARAMS)
