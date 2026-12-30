"""Q98: prolactin comes from the front pituitary and acts on the milk glands (ค)."""

PICTURE = {
    'prolactin': 'prolactin',
    'tsh': 'tsh',
    'acth': 'acth',
    'growth': 'growth',
}
# hormone: where it acts
FACTS = {
    'prolactin': 'milk gland',
    'tsh': 'thyroid',
    'acth': 'adrenal cortex',
    'growth': 'long bone',
}
WANTED = {
    'prolactin': lambda f: f == "milk gland",
    'tsh': lambda f: f == "thyroid",
    'acth': lambda f: "adrenal" in f,
    'growth': lambda f: "bone" in f,
}


def solve(case='prolactin', parts=('prolactin', 'tsh', 'acth', 'growth')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='prolactin', parts=('prolactin', 'tsh', 'acth', 'growth')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """A pair is right when the front pituitary makes the hormone and the organ answers it."""
    pairs = {"ก": ("growth", "spleen"), "ข": ("gnrh", "ovary"), "ค": ("prolactin", "milk gland"), "ง": ("aldosterone", "kidney")}
    return [mark for mark, (hormone, organ) in pairs.items() if FACTS.get(hormone) == organ]


PARAMS = {"case": 'prolactin', "parts": ('prolactin', 'tsh', 'acth', 'growth')}
VARIANTS = [{"case": c, "parts": ('acth', 'prolactin', 'growth', 'tsh')} for c in PICTURE if c != 'prolactin']
ANSWER = solve(**PARAMS)
