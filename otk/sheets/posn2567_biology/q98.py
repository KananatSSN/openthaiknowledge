"""Q98: calcium leaking from its store uncovers actin, so the muscle contracts hard (ข)."""

PICTURE = {
    'leak': 'store',
    'bind': 'actin',
    'pull': 'head',
    'wire': 'tubule',
}
# part: its work
FACTS = {
    'store': 'holds calcium',
    'actin': 'calcium uncovers its sites',
    'head': 'splits ATP and pulls',
    'tubule': 'carries the signal in',
}
WANTED = {
    'leak': lambda f: "holds" in f,
    'bind': lambda f: "uncovers" in f,
    'pull': lambda f: "ATP" in f,
    'wire': lambda f: "signal" in f,
}


def solve(case='leak', parts=('store', 'actin', 'head', 'tubule')):
    return parts.index(PICTURE[case]) + 1


def check(case='leak', parts=('store', 'actin', 'head', 'tubule')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Follow leaking calcium; the option naming exactly what happens."""
    calcium_high = True
    sites_open = calcium_high                              # calcium moves tropomyosin off actin
    said = {1: not sites_open, 2: sites_open, 3: not sites_open}
    options = {"ก": {1}, "ข": {2}, "ค": {1, 3}, "ง": {2, 3}}
    return [mark for mark, picked in options.items() if picked == {n for n, holds in said.items() if holds}]


PARAMS = {"case": 'leak', "parts": ('store', 'actin', 'head', 'tubule')}
VARIANTS = [{"case": c, "parts": ('head', 'store', 'tubule', 'actin')} for c in PICTURE if c != 'leak']
ANSWER = solve(**PARAMS)
