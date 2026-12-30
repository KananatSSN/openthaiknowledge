"""Q25: bougainvillea has showy bracts and each orchid flower sits in the angle of a small one (ก)."""

PICTURE = {
    'three': 'bougainvillea',
    'none': 'eggplant',
    'spathe': 'anthurium',
    'rows': 'banana',
}
# plant: what is showy
FACTS = {
    'bougainvillea': 'three coloured bracts around small flowers',
    'anthurium': 'one bract beside a spike of tiny flowers',
    'banana': 'bracts folded over rows of flowers',
    'eggplant': 'petals with no bract',
}
WANTED = {
    'three': lambda f: "three" in f,
    'none': lambda f: "no bract" in f,
    'spathe': lambda f: "one bract" in f,
    'rows': lambda f: "rows" in f,
}


def solve(case='three', parts=('bougainvillea', 'anthurium', 'banana', 'eggplant')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='three', parts=('bougainvillea', 'anthurium', 'banana', 'eggplant')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Pairs in which both plants keep bracts at their flowers."""
    bracts = {"bougainvillea", "orchid", "anthurium"}        # those of peacock flower fall early
    options = {"ก": {"bougainvillea", "orchid"}, "ข": {"anthurium", "peacock flower"}, "ค": {"vegetable hummingbird", "eggplant"}, "ง": {"champak", "magnolia"}}
    return [mark for mark, plants in options.items() if plants <= bracts]


PARAMS = {"case": 'three', "parts": ('bougainvillea', 'anthurium', 'banana', 'eggplant')}
VARIANTS = [{"case": c, "parts": ('banana', 'bougainvillea', 'eggplant', 'anthurium')} for c in PICTURE if c != 'three']
ANSWER = solve(**PARAMS)
