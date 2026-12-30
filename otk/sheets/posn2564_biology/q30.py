"""Q30: myelin wraps only the axon, region C (ก)."""

PICTURE = {
    'myelin': 'axon',
    'nissl': 'body',
    'takes': 'dendrite',
    'gives': 'ending',
}
# part: what it does
FACTS = {
    'dendrite': 'takes signals in',
    'body': 'makes proteins, with Nissl bodies',
    'axon': 'carries the impulse, wrapped in myelin',
    'ending': 'releases the transmitter',
}
WANTED = {
    'myelin': lambda f: "myelin" in f,
    'nissl': lambda f: "Nissl" in f,
    'takes': lambda f: "takes" in f,
    'gives': lambda f: "releases" in f,
}


def solve(case='myelin', parts=('dendrite', 'body', 'axon', 'ending')):
    return parts.index(PICTURE[case]) + 1


def check(case='myelin', parts=('dendrite', 'body', 'axon', 'ending')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Regions of the paper's neuron: A dendrites, B cell body, C axon, D endings."""
    region = dict(zip("ABCD", ("dendrite", "body", "axon", "ending")))
    poles, fires = "multipolar", {"C"}
    claims = {"ก": [x for x in region if "myelin" in FACTS[region[x]]] == ["C"], "ข": "Nissl" in FACTS[region["D"]],
              "ค": poles == "unipolar", "ง": {"A", "B"} <= fires}
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'myelin', "parts": ('dendrite', 'body', 'axon', 'ending')}
VARIANTS = [{"case": c, "parts": ('axon', 'dendrite', 'ending', 'body')} for c in PICTURE if c != 'myelin']
ANSWER = solve(**PARAMS)
