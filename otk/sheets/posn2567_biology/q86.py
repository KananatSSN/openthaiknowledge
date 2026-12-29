"""Q86: pink tall by white short gives at most 2 times 2, 4 genotypes (ก)."""

PICTURE = {
    'kinds4': 'four',
    'kinds6': 'six',
    'kinds2': 'two',
    'kinds1': 'one',
}
# parents: genotypes of the two, flower colour then height
FACTS = {
    'four': ('RW Tt', 'WW tt'),
    'six': ('RW Tt', 'RW Tt'),
    'two': ('RR tt', 'WW Tt'),
    'one': ('RR TT', 'WW tt'),
}
WANTED = {
    'kinds4': lambda f: len(shows(f)) == 4,
    'kinds6': lambda f: len(shows(f)) == 6,
    'kinds2': lambda f: len(shows(f)) == 2,
    'kinds1': lambda f: len(shows(f)) == 1,
}


def solve(case='kinds4', parts=('four', 'six', 'two', 'one')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='kinds4', parts=('four', 'six', 'two', 'one')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def children(parents):
    """Every genotype a seed can have."""
    (colour, height), (other_colour, other_height) = (genes.split() for genes in parents)
    return {("".join(sorted(a + b)), "".join(sorted(c + d))) for a in colour for b in other_colour for c in height for d in other_height}


def shows(parents):
    """Every look: the blending colour, and tall or short."""
    return {(colour, "T" in height) for colour, height in children(parents)}


def paper():
    """The option whose largest counts are right."""
    def most(count, first, firsts, second, seconds):
        return max(len(count((f"{first} {a}", f"{second} {b}"))) for a in firsts for b in seconds)
    tall, short = ("TT", "Tt"), ("tt",)
    options = {
        "ก": most(children, "RW", tall, "WW", short) == 4,
        "ข": max(len(shows((f"RW {a}", f"RW {a}"))) for a in tall) == 8,
        "ค": most(children, "RR", short, "WW", tall) == 4 and most(shows, "RR", short, "WW", tall) == 4,
        "ง": most(shows, "RW", short, "RR", tall) == 2,
    }
    return [mark for mark, holds in options.items() if holds]


PARAMS = {"case": 'kinds4', "parts": ('four', 'six', 'two', 'one')}
VARIANTS = [{"case": c, "parts": ('two', 'four', 'one', 'six')} for c in PICTURE if c != 'kinds4']
ANSWER = solve(**PARAMS)
