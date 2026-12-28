"""Q51: what stops the apoplast pathway in a root? The Casparian strip of the endodermis, made of suberin (ก)."""

PICTURE = {
    'suberin': 'casparian_strip',
    'through walls': 'apoplast',
    'through cytoplasm': 'symplast',
    'up the plant': 'xylem',
}
# part: (where it is, what it does to water)
FACTS = {
    'apoplast': ('cell walls', 'carries'),
    'symplast': ('cytoplasm', 'carries'),
    'casparian_strip': ('walls of the endodermis', 'blocks'),
    'xylem': ('stele', 'carries up'),
}
WANTED = {
    'suberin': lambda f: f[1] == "blocks",
    'through walls': lambda f: f[0] == "cell walls",
    'through cytoplasm': lambda f: f[0] == "cytoplasm",
    'up the plant': lambda f: f[1] == "carries up",
}


def solve(case='suberin', parts=('apoplast', 'symplast', 'casparian_strip', 'xylem')):
    return parts.index(PICTURE[case]) + 1


def check(case='suberin', parts=('apoplast', 'symplast', 'casparian_strip', 'xylem')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'suberin', "parts": ('apoplast', 'symplast', 'casparian_strip', 'xylem')}
VARIANTS = [{"case": c, "parts": ('casparian_strip', 'apoplast', 'xylem', 'symplast')} for c in PICTURE if c != 'suberin']
ANSWER = solve(**PARAMS)
