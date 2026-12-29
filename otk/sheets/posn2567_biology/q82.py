"""Q82: an F1 plant heterozygous for five unlinked genes makes 2 to the 5, 32 kinds of gamete (ค)."""

PICTURE = {
    'small': 'two',
    'eight': 'three',
    'sixteen': 'four',
    'most': 'five',
}
# plant: pairs of genes it is heterozygous for
FACTS = {
    'two': 2,
    'three': 3,
    'four': 4,
    'five': 5,
}
WANTED = {
    'small': lambda f: 2 ** f == 4,
    'eight': lambda f: 2 ** f == 8,
    'sixteen': lambda f: 2 ** f == 16,
    'most': lambda f: 2 ** f == 32,
}


def solve(case='small', parts=('two', 'three', 'four', 'five')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='small', parts=('two', 'three', 'four', 'five')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The option equal to the gametes counted one by one."""
    from itertools import product
    kinds = len(set(product(*["Aa", "Bb", "Dd", "Ee", "Gg"])))
    return [mark for mark, value in {"ก": 8, "ข": 16, "ค": 32, "ง": 64}.items() if value == kinds]


PARAMS = {"case": 'small', "parts": ('two', 'three', 'four', 'five')}
VARIANTS = [{"case": c, "parts": ('four', 'two', 'five', 'three')} for c in PICTURE if c != 'small']
ANSWER = solve(**PARAMS)
