"""Q65: blocking salt transport in the ascending limb spoils the medulla's gradient, so urine is plentiful and dilute (ข)."""

PICTURE = {
    'loop': 'ascending',
    'adh': 'collecting',
    'filter': 'glomerulus',
    'sugar': 'proximal',
}
# part: (what passes, needs ADH)
FACTS = {
    'glomerulus': ('filters', False),
    'proximal': ('glucose back', False),
    'ascending': ('salt only', False),
    'collecting': ('water back', True),
}
WANTED = {
    'loop': lambda f: f[0] == "salt only",
    'adh': lambda f: f[1],
    'filter': lambda f: f[0] == "filters",
    'sugar': lambda f: f[0] == "glucose back",
}


def solve(case='loop', parts=('glomerulus', 'proximal', 'ascending', 'collecting')):
    return parts.index(PICTURE[case]) + 1


def check(case='loop', parts=('glomerulus', 'proximal', 'ascending', 'collecting')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'loop', "parts": ('glomerulus', 'proximal', 'ascending', 'collecting')}
VARIANTS = [{"case": c, "parts": ('ascending', 'glomerulus', 'collecting', 'proximal')} for c in PICTURE if c != 'loop']
ANSWER = solve(**PARAMS)
