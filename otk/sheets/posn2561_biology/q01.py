"""Q1: the waving hairs of an airway cell are built on microtubules (ข)."""

PICTURE = {
    'tubes': 'cilium',
    'actin': 'stub',
    'seal': 'seal',
    'power': 'power',
}
# part: what it is or does
FACTS = {
    'cilium': 'waving hair built on microtubules',
    'stub': 'still finger propped up by actin',
    'seal': 'belt that joins neighbours so nothing leaks between them',
    'power': 'makes ATP for the beating',
}
WANTED = {
    'tubes': lambda f: "microtubules" in f,
    'actin': lambda f: "actin" in f,
    'seal': lambda f: "leaks" in f,
    'power': lambda f: "ATP" in f,
}


def solve(case='tubes', parts=('cilium', 'stub', 'seal', 'power')):
    return parts.index(PICTURE[case]) + 1


def check(case='tubes', parts=('cilium', 'stub', 'seal', 'power')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """True claims about the electron micrograph of a ciliated animal cell."""
    seen = {"wall": False, "thin slice": True, "microtubules in A": "microtubules" in FACTS["cilium"]}
    claims = {"ก": seen["wall"], "ข": seen["microtubules in A"], "ค": not seen["thin slice"], "ง": False}  # hypertonic liquid shrinks a cell
    return [mark for mark, true in claims.items() if true]


PARAMS = {"case": 'tubes', "parts": ('cilium', 'stub', 'seal', 'power')}
VARIANTS = [{"case": c, "parts": ('seal', 'cilium', 'power', 'stub')} for c in PICTURE if c != 'tubes']
ANSWER = solve(**PARAMS)
