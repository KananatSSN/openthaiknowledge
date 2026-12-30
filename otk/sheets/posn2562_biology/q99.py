"""Q99: target cells answer thyroxine through different receptors and inner steps (ข)."""

PICTURE = {
    'tail': 'tail',
    'leg': 'leg',
    'gut': 'gut',
    'lung': 'lung',
}
# organ: its answer to thyroxine
FACTS = {
    'tail': 'cells digest themselves',
    'leg': 'cells divide and build bone',
    'gut': 'shortens for eating meat',
    'lung': 'grows for breathing air',
}
WANTED = {
    'tail': lambda f: "digest themselves" in f,
    'leg': lambda f: "divide" in f,
    'gut': lambda f: "shortens" in f,
    'lung': lambda f: "breathing" in f,
}


def solve(case='tail', parts=('tail', 'leg', 'gut', 'lung')):
    return parts.index(PICTURE[case]) + 1


def check(case='tail', parts=('tail', 'leg', 'gut', 'lung')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """One messenger, many answers: the difference lies in the cells."""
    messengers = {"thyroxine"}
    answers = set(FACTS.values())
    cause = "cells" if len(messengers) == 1 and len(answers) > 1 else "messenger"
    blames = {"ก": "messenger", "ข": "cells", "ค": "pituitary", "ง": "place of receptor"}
    return [mark for mark, blame in blames.items() if blame == cause]


PARAMS = {"case": 'tail', "parts": ('tail', 'leg', 'gut', 'lung')}
VARIANTS = [{"case": c, "parts": ('gut', 'tail', 'lung', 'leg')} for c in PICTURE if c != 'tail']
ANSWER = solve(**PARAMS)
