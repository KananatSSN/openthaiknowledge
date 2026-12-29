"""Q76: FSH and LH both come from the anterior pituitary; oxytocin and ADH leave the posterior lobe (ง)."""

PICTURE = {
    'front': 'front_lobe',
    'back': 'back_lobe',
    'source': 'hypothalamus',
    'carry': 'portal',
}
# part: (makes, lets out)
FACTS = {
    'hypothalamus': (('ADH', 'oxytocin'), ()),
    'portal': ((), ()),
    'front_lobe': (('FSH', 'LH'), ('FSH', 'LH')),
    'back_lobe': ((), ('ADH', 'oxytocin')),
}
WANTED = {
    'front': lambda f: "LH" in f[1],
    'back': lambda f: "ADH" in f[1],
    'source': lambda f: "ADH" in f[0],
    'carry': lambda f: f == ((), ()),
}


def solve(case='front', parts=('hypothalamus', 'portal', 'front_lobe', 'back_lobe')):
    return parts.index(PICTURE[case]) + 1


def check(case='front', parts=('hypothalamus', 'portal', 'front_lobe', 'back_lobe')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The option whose two hormones both leave the front lobe."""
    options = {"ก": ("FSH", "oxytocin"), "ข": ("LH", "ADH"), "ค": ("oxytocin", "ADH"), "ง": ("FSH", "LH")}
    return [mark for mark, pair in options.items() if set(pair) <= set(FACTS["front_lobe"][1])]


PARAMS = {"case": 'front', "parts": ('hypothalamus', 'portal', 'front_lobe', 'back_lobe')}
VARIANTS = [{"case": c, "parts": ('front_lobe', 'hypothalamus', 'back_lobe', 'portal')} for c in PICTURE if c != 'front']
ANSWER = solve(**PARAMS)
