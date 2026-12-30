"""Q78: a gene has one place, with two alleles that part, not two places (ค)."""

PICTURE = {
    'mixed': 'mixed',
    'alike': 'alike',
    'parted': 'parted',
    'two': 'two',
}
# cell: (what is drawn, alleles)
FACTS = {
    'mixed': ('one gene on a pair', 'different'),
    'alike': ('one gene on a pair', 'same'),
    'parted': ('one chromosome in each sex cell', 'different'),
    'two': ('two genes on a pair', 'different'),
}
WANTED = {
    'mixed': lambda f: f == ("one gene on a pair", "different"),
    'alike': lambda f: f[1] == "same",
    'parted': lambda f: "sex cell" in f[0],
    'two': lambda f: "two genes" in f[0],
}


def solve(case='mixed', parts=('mixed', 'alike', 'parted', 'two')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='mixed', parts=('mixed', 'alike', 'parted', 'two')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def f2_shares():
    """Dominant and recessive among the four equal pairings of Aa with Aa."""
    young = [one + other for one in "Aa" for other in "Aa"]
    return sum("A" in pair for pair in young), sum("A" not in pair for pair in young)


def paper():
    """The false claim about Mendel's one-trait crosses."""
    places = 1 if "one gene" in FACTS["mixed"][0] else 2
    claims = {"ก": True, "ข": True, "ค": places == 2, "ง": f2_shares() == (3, 1)}
    return [mark for mark, true in claims.items() if not true]


PARAMS = {"case": 'mixed', "parts": ('mixed', 'alike', 'parted', 'two')}
VARIANTS = [{"case": c, "parts": ('parted', 'mixed', 'two', 'alike')} for c in PICTURE if c != 'mixed']
ANSWER = solve(**PARAMS)
