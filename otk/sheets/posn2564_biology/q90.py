"""Q90: the paper counts isolation and shifts in allele and genotype shares as roads to evolution (ง)."""

PICTURE = {
    'river': 'river',
    'bird': 'bird',
    'newcomer': 'newcomer',
    'crash': 'crash',
}
# event: what changed the share of alleles
FACTS = {
    'river': 'a barrier splits the group',
    'bird': 'hunters take the easily seen',
    'newcomer': 'newcomers bring their alleles',
    'crash': 'a chance disaster spares a few',
}
WANTED = {
    'river': lambda f: "barrier" in f,
    'bird': lambda f: "hunters" in f,
    'newcomer': lambda f: "newcomers" in f,
    'crash': lambda f: "chance" in f,
}


def solve(case='river', parts=('river', 'bird', 'newcomer', 'crash')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='river', parts=('river', 'bird', 'newcomer', 'crash')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Each claim is a step on the road, so the last one takes them all."""
    roads = {"ก": any("barrier" in why for why in FACTS.values()), "ข": True, "ค": True}
    return ["ง"] if all(roads.values()) else [mark for mark, holds in roads.items() if holds]


PARAMS = {"case": 'river', "parts": ('river', 'bird', 'newcomer', 'crash')}
VARIANTS = [{"case": c, "parts": ('newcomer', 'river', 'crash', 'bird')} for c in PICTURE if c != 'river']
ANSWER = solve(**PARAMS)
