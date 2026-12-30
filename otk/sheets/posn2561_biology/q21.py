"""Q21: a nerve signal, then oxytocin from the hypothalamus, let out by the back lobe, brings the milk (ง)."""

PICTURE = {
    'nerve': 'nerve',
    'axon': 'axon',
    'blood': 'blood',
    'squeeze': 'squeeze',
}
# step: (what carries the message, what happens)
FACTS = {
    'nerve': ('nerve signal', 'from the skin to the brain'),
    'axon': ('oxytocin', 'down nerve ends into the back lobe'),
    'blood': ('oxytocin', 'through the blood to the breast'),
    'squeeze': ('muscle', 'squeezes milk into the duct'),
}
WANTED = {
    'nerve': lambda f: f[0] == "nerve signal",
    'axon': lambda f: "back lobe" in f[1],
    'blood': lambda f: "blood" in f[1],
    'squeeze': lambda f: f[0] == "muscle",
}


def solve(case='nerve', parts=('nerve', 'axon', 'blood', 'squeeze')):
    return parts.index(PICTURE[case]) + 1


def check(case='nerve', parts=('nerve', 'axon', 'blood', 'squeeze')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Messengers A (skin to brain), B (hypothalamus to pituitary) and C (pituitary to breast)."""
    b, c = FACTS["axon"][0], FACTS["blood"][0]
    rows = {"ก": ("prolactin", "oxytocin"), "ข": ("oxytocin", "prolactin"), "ค": ("prolactin", "prolactin"), "ง": ("oxytocin", "oxytocin")}
    return [mark for mark, row in rows.items() if row == (b, c)]


PARAMS = {"case": 'nerve', "parts": ('nerve', 'axon', 'blood', 'squeeze')}
VARIANTS = [{"case": c, "parts": ('blood', 'nerve', 'squeeze', 'axon')} for c in PICTURE if c != 'nerve']
ANSWER = solve(**PARAMS)
