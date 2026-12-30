"""Q77: Mendel crossed the P plants with each other; only F1 were left to self (ค)."""

PICTURE = {
    'pure': 'pure',
    'cross': 'cross',
    'selfing': 'selfing',
    'tally': 'tally',
}
# step: what is done
FACTS = {
    'pure': 'each line pollinates itself until all its young are alike',
    'cross': 'pollen is brushed from one line to the other',
    'selfing': 'the first young are left to pollinate themselves',
    'tally': 'the second young are sorted and counted',
}
WANTED = {
    'pure': lambda f: "alike" in f,
    'cross': lambda f: "brushed" in f,
    'selfing': lambda f: "first young" in f,
    'tally': lambda f: "counted" in f,
}


def solve(case='pure', parts=('pure', 'cross', 'selfing', 'tally')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='pure', parts=('pure', 'cross', 'selfing', 'tally')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The false claim about how Mendel worked."""
    parents_selfed_for_the_cross = "itself" in FACTS["cross"] or "themselves" in FACTS["cross"]
    claims = {"ก": "alike" in FACTS["pure"], "ข": True, "ค": parents_selfed_for_the_cross, "ง": True}
    return [mark for mark, true in claims.items() if not true]


PARAMS = {"case": 'pure', "parts": ('pure', 'cross', 'selfing', 'tally')}
VARIANTS = [{"case": c, "parts": ('selfing', 'pure', 'tally', 'cross')} for c in PICTURE if c != 'pure']
ANSWER = solve(**PARAMS)
