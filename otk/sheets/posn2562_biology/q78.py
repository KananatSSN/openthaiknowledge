"""Q78: young salmon imprint on the smell of their stream (ข)."""

PICTURE = {
    'hatch': 'hatch',
    'return': 'return',
    'leave': 'leave',
    'feed': 'feed',
}
# step: what the fish do
FACTS = {
    'hatch': 'young fish learn the smell of the stream',
    'leave': 'silver young swim down to the sea',
    'feed': 'they grow for years in the ocean',
    'return': 'grown fish follow the smell home',
}
WANTED = {
    'hatch': lambda f: "learn" in f,
    'return': lambda f: "home" in f,
    'leave': lambda f: "down" in f,
    'feed': lambda f: "ocean" in f,
}


def solve(case='hatch', parts=('hatch', 'leave', 'feed', 'return')):
    return parts.index(PICTURE[case]) + 1


def check(case='hatch', parts=('hatch', 'leave', 'feed', 'return')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """A lesson learnt once, while young, and kept for life."""
    lesson = {"young": "young" in FACTS["hatch"], "kept": "smell" in FACTS["return"]}
    kinds = {"ก": (False, False), "ข": (True, True), "ค": (False, True), "ง": (False, False)}
    return [mark for mark, kind in kinds.items() if kind == tuple(lesson.values())]


PARAMS = {"case": 'hatch', "parts": ('hatch', 'leave', 'feed', 'return')}
VARIANTS = [{"case": c, "parts": ('feed', 'hatch', 'return', 'leave')} for c in PICTURE if c != 'hatch']
ANSWER = solve(**PARAMS)
