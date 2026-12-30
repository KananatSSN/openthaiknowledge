"""Q34: the area that plans speech lies in the frontal lobe (ก)."""

PICTURE = {
    'speak': 'front',
    'grasp': 'side',
    'see': 'back',
    'touch': 'top',
}
# area: what it does
FACTS = {
    'front': 'plans the movements of speech',
    'side': 'understands heard words',
    'back': 'handles sight',
    'top': 'feels touch',
}
WANTED = {
    'speak': lambda f: "speech" in f,
    'grasp': lambda f: "words" in f,
    'see': lambda f: "sight" in f,
    'touch': lambda f: "touch" in f,
}


def solve(case='speak', parts=('front', 'side', 'back', 'top')):
    return parts.index(PICTURE[case]) + 1


def check(case='speak', parts=('front', 'side', 'back', 'top')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The lobe that holds the area planning speech."""
    lobe = {"front": "frontal", "side": "temporal", "back": "occipital", "top": "parietal"}
    hurt = next(part for part, work in FACTS.items() if "speech" in work)
    return [mark for mark, name in {"ก": "frontal", "ข": "temporal", "ค": "parietal", "ง": "occipital"}.items() if name == lobe[hurt]]


PARAMS = {"case": 'speak', "parts": ('front', 'side', 'back', 'top')}
VARIANTS = [{"case": c, "parts": ('back', 'front', 'top', 'side')} for c in PICTURE if c != 'speak']
ANSWER = solve(**PARAMS)
