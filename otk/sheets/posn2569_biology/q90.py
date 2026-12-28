"""Q90: low sugar and blood pressure, short stature, no beard and feeling cold mean that several pituitary hormones are
missing at once, so the fault is in the hypothalamus (ก)."""

PICTURE = {
    'top': 'hypothalamus',
    'middle': 'pituitary',
    'bottom': 'thyroid',
    'too much': 'thyroid_overactive',
}
# fault: (TRH, TSH, thyroxine), healthy = 100
FACTS = {
    'hypothalamus': (15, 25, 30),
    'pituitary': (180, 15, 25),
    'thyroid': (175, 200, 15),
    'thyroid_overactive': (20, 10, 210),
}
WANTED = {
    'top': lambda f: max(f) < 100,
    'middle': lambda f: f[0] > 100 > f[1] and f[2] < 100,
    'bottom': lambda f: f[1] > 100 > f[2],
    'too much': lambda f: f[2] > 100,
}


def solve(case='top', parts=('hypothalamus', 'pituitary', 'thyroid', 'thyroid_overactive')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='top', parts=('hypothalamus', 'pituitary', 'thyroid', 'thyroid_overactive')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The hormones each printed fault would lower; the patient lacks several at once."""
    signs = {"GH", "gonadotropins", "TSH", "ACTH"}           # short, beardless, cold and sluggish, low sugar and pressure
    lowers = {"ก": {"GH", "gonadotropins", "TSH", "ACTH"}, "ข": {"GH"}, "ค": {"TSH"}, "ง": {"melatonin"}}
    return [option for option, lost in lowers.items() if signs <= lost]


PARAMS = {"case": 'top', "parts": ('hypothalamus', 'pituitary', 'thyroid', 'thyroid_overactive')}
VARIANTS = [{"case": c, "parts": ('thyroid', 'hypothalamus', 'thyroid_overactive', 'pituitary')} for c in PICTURE if c != 'top']
ANSWER = solve(**PARAMS)
