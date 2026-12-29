"""Q55: microvilli of the small intestine carry the enzymes that split disaccharides (ก); bile comes from the liver only."""

PICTURE = {
    'sugar': 'villi',
    'make': 'liver',
    'store': 'gall_bladder',
    'juice': 'pancreas',
}
# organ: (what it gives, makes it itself)
FACTS = {
    'liver': ('bile', True),
    'gall_bladder': ('bile', False),
    'pancreas': ('lipase and trypsinogen', True),
    'villi': ('disaccharidase', True),
}
WANTED = {
    'sugar': lambda f: f[0] == "disaccharidase",
    'make': lambda f: f[0] == "bile" and f[1],
    'store': lambda f: f[0] == "bile" and not f[1],
    'juice': lambda f: "lipase" in f[0],
}


def solve(case='sugar', parts=('liver', 'gall_bladder', 'pancreas', 'villi')):
    return parts.index(PICTURE[case]) + 1


def check(case='sugar', parts=('liver', 'gall_bladder', 'pancreas', 'villi')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'sugar', "parts": ('liver', 'gall_bladder', 'pancreas', 'villi')}
VARIANTS = [{"case": c, "parts": ('pancreas', 'liver', 'villi', 'gall_bladder')} for c in PICTURE if c != 'sugar']
ANSWER = solve(**PARAMS)
