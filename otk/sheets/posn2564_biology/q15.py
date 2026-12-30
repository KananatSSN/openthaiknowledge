"""Q15: microbes break cellulose down in the rumen (ก)."""

PICTURE = {
    'microbes': 'rumen',
    'true': 'abomasum',
    'comb': 'reticulum',
    'folds': 'omasum',
}
# chamber: what it does
FACTS = {
    'rumen': 'largest, where microbes ferment cellulose',
    'reticulum': 'honeycomb lining, sends up the cud',
    'omasum': 'leaf-like folds that take up water',
    'abomasum': 'makes acid and pepsin',
}
WANTED = {
    'microbes': lambda f: "largest" in f,
    'true': lambda f: "pepsin" in f,
    'comb': lambda f: "honeycomb" in f,
    'folds': lambda f: "leaf-like" in f,
}


def solve(case='microbes', parts=('rumen', 'reticulum', 'omasum', 'abomasum')):
    return parts.index(PICTURE[case]) + 1


def check(case='microbes', parts=('rumen', 'reticulum', 'omasum', 'abomasum')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The chamber whose main work is microbial fermentation."""
    options = {"ก": "rumen", "ข": "reticulum", "ค": "omasum", "ง": "abomasum"}
    return [mark for mark, part in options.items() if "ferment cellulose" in FACTS[part]]


PARAMS = {"case": 'microbes', "parts": ('rumen', 'reticulum', 'omasum', 'abomasum')}
VARIANTS = [{"case": c, "parts": ('omasum', 'rumen', 'abomasum', 'reticulum')} for c in PICTURE if c != 'microbes']
ANSWER = solve(**PARAMS)
