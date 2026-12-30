"""Q38: the optic nerve leaves the eye at the blind spot (ง)."""

PICTURE = {
    'blind': 'exit',
    'fovea': 'sharp',
    'sclera': 'coat',
    'retina': 'screen',
}
# part: what is there
FACTS = {
    'exit': 'nerve fibres leave and nothing is seen',
    'sharp': 'only cones, sharpest sight',
    'coat': 'tough white coat',
    'screen': 'layer of light-sensing cells',
}
WANTED = {
    'blind': lambda f: "nothing is seen" in f,
    'fovea': lambda f: "sharpest" in f,
    'sclera': lambda f: "white" in f,
    'retina': lambda f: "layer" in f,
}


def solve(case='blind', parts=('exit', 'sharp', 'coat', 'screen')):
    return parts.index(PICTURE[case]) + 1


def check(case='blind', parts=('exit', 'sharp', 'coat', 'screen')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Where the optic nerve leaves the retina."""
    options = {"ก": "sharp", "ข": "coat", "ค": "screen", "ง": "exit"}
    return [mark for mark, part in options.items() if "leave" in FACTS[part]]


PARAMS = {"case": 'blind', "parts": ('exit', 'sharp', 'coat', 'screen')}
VARIANTS = [{"case": c, "parts": ('coat', 'exit', 'screen', 'sharp')} for c in PICTURE if c != 'blind']
ANSWER = solve(**PARAMS)
