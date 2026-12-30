"""Q42: moss stalks have two sets of chromosomes and the leafy plant one, so 'equal' is false (ค)."""

PICTURE = {
    'one_set': 'shoot',
    'two_sets': 'stalk',
    'naked': 'ginkgo',
    'fruit': 'longan',
}
# part: (what it is, chromosome sets of its main tissue, what covers its seed)
FACTS = {
    'shoot': ('leafy moss plant', 1, 'no seed'),
    'stalk': ('moss stalk and capsule', 2, 'no seed'),
    'ginkgo': ('ginkgo seed', 2, 'naked'),
    'longan': ('longan fruit', 2, 'in a fruit'),
}
WANTED = {
    'one_set': lambda f: f[1] == 1,
    'two_sets': lambda f: f[1] == 2 and f[2] == "no seed",
    'naked': lambda f: f[2] == "naked",
    'fruit': lambda f: f[2] == "in a fruit",
}


def solve(case='one_set', parts=('shoot', 'stalk', 'ginkgo', 'longan')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='one_set', parts=('shoot', 'stalk', 'ginkgo', 'longan')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Which claim about the four pictures is false."""
    moss_has_veins = False
    claims = {"ก": FACTS["shoot"][1] == 1, "ข": not moss_has_veins, "ค": FACTS["stalk"][1] == FACTS["shoot"][1],
              "ง": "seed" in FACTS["ginkgo"][0]}                        # box 1 of picture D points at the seed
    return [mark for mark, holds in claims.items() if not holds]


PARAMS = {"case": 'one_set', "parts": ('shoot', 'stalk', 'ginkgo', 'longan')}
VARIANTS = [{"case": c, "parts": ('ginkgo', 'shoot', 'longan', 'stalk')} for c in PICTURE if c != 'one_set']
ANSWER = solve(**PARAMS)
