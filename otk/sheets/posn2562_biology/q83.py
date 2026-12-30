"""Q83: two genes can never be doubly recessive here, so at most five can (ค is false)."""

PICTURE = {
    'three': 'three',
    'fixed': 'fixed',
    'half': 'half',
    'never': 'never',
}
# square: (father, mother)
FACTS = {
    'fixed': ('aa', 'AA'),
    'half': ('Bb', 'bb'),
    'never': ('DD', 'Dd'),
    'three': ('Ee', 'Ee'),
}
WANTED = {
    'three': lambda f: len(young(*f)) == 3,
    'fixed': lambda f: len(young(*f)) == 1,
    'half': lambda f: recessive(*f) == 0.5,
    'never': lambda f: len(young(*f)) == 2 and recessive(*f) == 0,
}


def solve(case='three', parts=('fixed', 'half', 'never', 'three')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='three', parts=('fixed', 'half', 'never', 'three')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def young(father, mother):
    """Kinds of child from one gene."""
    return {"".join(sorted(one + two)) for one in father for two in mother}


def recessive(father, mother):
    return sum(one.islower() and two.islower() for one in father for two in mother) / 4


def paper():
    """Work the seven genes one by one."""
    pairs = [("aa", "AA"), ("Bb", "bb"), ("Cc", "cc"), ("DD", "Dd"), ("Ee", "Ee"), ("Ff", "ff"), ("gg", "Gg")]
    kinds = [young(*pair) for pair in pairs]
    genotypes = phenotypes = 1
    for each in kinds:
        genotypes *= len(each)
        phenotypes *= len({child.islower() for child in each})
    types = [2 ** sum(gene[side][0] != gene[side][1] for gene in pairs) for side in (0, 1)]
    claims = {"ก": types[0] > types[1], "ข": (genotypes, phenotypes) == (96, 32),
              "ค": sum(any(child.islower() for child in each) for each in kinds) == 6,
              "ง": all(any(child[0] != child[1] for child in each) for each in kinds)}
    return [mark for mark, holds in claims.items() if not holds]


PARAMS = {"case": 'three', "parts": ('fixed', 'half', 'never', 'three')}
VARIANTS = [{"case": c, "parts": ('never', 'fixed', 'three', 'half')} for c in PICTURE if c != 'three']
ANSWER = solve(**PARAMS)
