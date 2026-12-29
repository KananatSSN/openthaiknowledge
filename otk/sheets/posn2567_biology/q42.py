"""Q42: molluscs, arthropods and annelids are protostomes: the mouth opens first (ค)."""

PICTURE = {
    'proto': 'mouth_first',
    'deutero': 'anus_first',
    'twisted': 'spiral',
    'stacked': 'radial',
}
# embryo: (stage, feature)
FACTS = {
    'spiral': ('eight cells', 'twisted tiers'),
    'radial': ('eight cells', 'stacked tiers'),
    'mouth_first': ('gut forming', 'opening becomes the mouth'),
    'anus_first': ('gut forming', 'opening becomes the anus'),
}
WANTED = {
    'proto': lambda f: f[1].endswith("mouth"),
    'deutero': lambda f: f[1].endswith("anus"),
    'twisted': lambda f: f[1] == "twisted tiers",
    'stacked': lambda f: f[1] == "stacked tiers",
}


def solve(case='proto', parts=('spiral', 'radial', 'mouth_first', 'anus_first')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='proto', parts=('spiral', 'radial', 'mouth_first', 'anus_first')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'proto', "parts": ('spiral', 'radial', 'mouth_first', 'anus_first')}
VARIANTS = [{"case": c, "parts": ('mouth_first', 'spiral', 'anus_first', 'radial')} for c in PICTURE if c != 'proto']
ANSWER = solve(**PARAMS)
