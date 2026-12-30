"""Q66: cleavage divides cells without growth, so surface to volume rises most (ข)."""

PICTURE = {
    'cleavage': 'split',
    'gastrula': 'fold_in',
    'organ': 'tube',
    'shape': 'shape',
}
# stage: what happens
FACTS = {
    'split': 'cells divide without growing',
    'fold_in': 'cells move inwards into layers',
    'tube': 'a nerve tube forms along the back',
    'shape': 'the body takes on a head and a tail',
}
WANTED = {
    'cleavage': lambda f: "without growing" in f,
    'gastrula': lambda f: "layers" in f,
    'organ': lambda f: "nerve tube" in f,
    'shape': lambda f: "tail" in f,
}


def solve(case='cleavage', parts=('split', 'fold_in', 'tube', 'shape')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='cleavage', parts=('split', 'fold_in', 'tube', 'shape')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def surface_per_volume(cells):
    """Of round cells sharing one unit of volume."""
    radius = (3 / (4 * 3.141592653589793 * cells)) ** (1 / 3)
    return 3 / radius


def paper():
    """The stage in which cells shrink with every division."""
    assert surface_per_volume(16) > 2 * surface_per_volume(1)
    options = {"ก": "shape", "ข": "split", "ค": "fold_in", "ง": "tube"}
    return [mark for mark, stage in options.items() if "without growing" in FACTS[stage]]


PARAMS = {"case": 'cleavage', "parts": ('split', 'fold_in', 'tube', 'shape')}
VARIANTS = [{"case": c, "parts": ('tube', 'split', 'shape', 'fold_in')} for c in PICTURE if c != 'cleavage']
ANSWER = solve(**PARAMS)
