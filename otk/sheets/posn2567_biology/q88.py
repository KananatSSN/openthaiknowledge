"""Q88: two AB Rh-negative parents can have only 3 kinds of children, not 4 (ข is wrong)."""

PICTURE = {
    'kinds8': 'eight',
    'kinds3': 'three',
    'kinds4': 'four',
    'kinds1': 'one',
}
# parents: blood groups of the two
FACTS = {
    'eight': ('A+', 'B+'),
    'three': ('AB-', 'AB-'),
    'four': ('O+', 'B+'),
    'one': ('O-', 'O-'),
}
WANTED = {
    'kinds8': lambda f: kinds(f) == 8,
    'kinds3': lambda f: kinds(f) == 3,
    'kinds4': lambda f: kinds(f) == 4,
    'kinds1': lambda f: kinds(f) == 1,
}


def solve(case='kinds8', parts=('eight', 'three', 'four', 'one')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='kinds8', parts=('eight', 'three', 'four', 'one')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def kinds(parents):
    """The most kinds of blood group the children can have, hidden alleles included."""
    hidden = {"A": "AO", "B": "BO", "AB": "AB", "O": "O"}
    (one, one_rh), (two, two_rh) = ((hidden[group[:-1]], "+-" if group.endswith("+") else "-") for group in parents)
    return len({(frozenset((a + b).replace("O", "")), "+" in c + d) for a in one for b in two for c in one_rh for d in two_rh})


def paper():
    """The one option with a wrong count."""
    options = {"ก": ("A+", "B+", 8), "ข": ("AB-", "AB-", 4), "ค": ("O+", "B+", 4), "ง": ("A+", "B-", 8)}
    return [mark for mark, (one, two, said) in options.items() if kinds((one, two)) != said]


PARAMS = {"case": 'kinds8', "parts": ('eight', 'three', 'four', 'one')}
VARIANTS = [{"case": c, "parts": ('four', 'eight', 'one', 'three')} for c in PICTURE if c != 'kinds8']
ANSWER = solve(**PARAMS)
