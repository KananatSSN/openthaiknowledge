"""Q19: blood in the pulmonary vein comes straight from the lungs and holds the most oxygen (ค)."""

PICTURE = {
    'most': 'lung_vein',
    'body': 'aorta',
    'poor': 'lung_artery',
    'back': 'cava',
}
# vessel: (oxygen in percent, where its blood goes)
FACTS = {
    'lung_vein': (99, 'heart'),
    'aorta': (97, 'body'),
    'lung_artery': (75, 'lungs'),
    'cava': (75, 'heart'),
}
WANTED = {
    'most': lambda f: f[0] == max(v for v, _ in FACTS.values()),
    'body': lambda f: f[1] == "body",
    'poor': lambda f: f[1] == "lungs",
    'back': lambda f: f == (75, "heart"),
}


def solve(case='most', parts=('lung_vein', 'aorta', 'lung_artery', 'cava')):
    return parts.index(PICTURE[case]) + 1


def check(case='most', parts=('lung_vein', 'aorta', 'lung_artery', 'cava')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The option whose vessel holds the most oxygen."""
    oxygen = {"ก": 85, "ข": FACTS["cava"][0], "ค": FACTS["lung_vein"][0], "ง": FACTS["lung_artery"][0]}     # a body capillary is in between
    return [mark for mark, value in oxygen.items() if value == max(oxygen.values())]


PARAMS = {"case": 'most', "parts": ('lung_vein', 'aorta', 'lung_artery', 'cava')}
VARIANTS = [{"case": c, "parts": ('lung_artery', 'lung_vein', 'cava', 'aorta')} for c in PICTURE if c != 'most']
ANSWER = solve(**PARAMS)
