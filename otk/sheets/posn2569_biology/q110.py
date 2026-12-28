"""Q110: mesoderm under the body wall but not round the gut, with fluid between, is a pseudocoelom: whipworms, threadworms
and Ascaris (ข)."""

PICTURE = {
    'ascaris': 'false_cavity',
    'earthworm': 'true_cavity',
    'planarian': 'no_cavity',
    'jelly': 'two_layers',
}
# body: (mesoderm?, cavity?, mesoderm round the gut?)
FACTS = {
    'no_cavity': (True, False, True),
    'false_cavity': (True, True, False),
    'true_cavity': (True, True, True),
    'two_layers': (False, False, False),
}
WANTED = {
    'ascaris': lambda f: f[1] and not f[2],
    'earthworm': lambda f: f[1] and f[2],
    'planarian': lambda f: f[0] and not f[1],
    'jelly': lambda f: not f[0],
}


def solve(case='ascaris', parts=('no_cavity', 'false_cavity', 'true_cavity', 'two_layers')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='ascaris', parts=('no_cavity', 'false_cavity', 'true_cavity', 'two_layers')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'ascaris', "parts": ('no_cavity', 'false_cavity', 'true_cavity', 'two_layers')}
VARIANTS = [{"case": c, "parts": ('true_cavity', 'no_cavity', 'two_layers', 'false_cavity')} for c in PICTURE if c != 'ascaris']
ANSWER = solve(**PARAMS)
