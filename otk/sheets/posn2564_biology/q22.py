"""Q22: school books name fire as what breaks the rest of teak and takhian seeds (ข)."""

PICTURE = {
    'fire': 'fire',
    'none': 'mangrove',
    'wash': 'water',
    'gut': 'bird',
}
# seed: what wakes it
FACTS = {
    'fire': 'heat cracks a hard coat',
    'water': 'water washes out an inhibitor',
    'bird': 'a gut wears the coat thin',
    'mangrove': 'grows on the parent with no rest',
}
WANTED = {
    'fire': lambda f: "heat" in f,
    'none': lambda f: "no rest" in f,
    'wash': lambda f: "washes" in f,
    'gut': lambda f: "gut" in f,
}


def solve(case='fire', parts=('fire', 'water', 'bird', 'mangrove')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='fire', parts=('fire', 'water', 'bird', 'mangrove')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Test the claims by the school-book list of dormancy breakers."""
    no_rest, by_fire, by_washing = {"mangrove"}, {"teak", "takhian"}, {"tomato", "watermelon"}
    dormant = {"abscisic acid": "high", "gibberellin": "low"}
    claims = {"ก": {"mangrove", "tomato"} <= no_rest, "ข": {"teak", "takhian"} <= by_fire,
              "ค": dormant == {"abscisic acid": "low", "gibberellin": "high"}, "ง": {"mung bean", "watermelon"} <= by_washing}
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'fire', "parts": ('fire', 'water', 'bird', 'mangrove')}
VARIANTS = [{"case": c, "parts": ('bird', 'fire', 'mangrove', 'water')} for c in PICTURE if c != 'fire']
ANSWER = solve(**PARAMS)
