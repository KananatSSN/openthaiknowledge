"""Q70: a freshwater prawn has a blood system without capillaries, an open one (ก). A planarian has none either, but it has
no blood system at all, which is why the question says 'in the blood system'."""

PICTURE = {
    'open': 'shrimp',
    'two chambers': 'fish',
    'pairs': 'earthworm',
    'none': 'planaria',
}
# animal: (has a heart, has capillaries, chambers or pairs of hearts)
FACTS = {
    'shrimp': (True, False, 1),
    'fish': (True, True, 2),
    'earthworm': (True, True, 5),
    'planaria': (False, False, 0),
}
WANTED = {
    'open': lambda f: f[0] and not f[1],
    'two chambers': lambda f: f[2] == 2,
    'pairs': lambda f: f[2] == 5,
    'none': lambda f: not f[0],
}


def solve(case='open', parts=('shrimp', 'fish', 'earthworm', 'planaria')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='open', parts=('shrimp', 'fish', 'earthworm', 'planaria')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'open', "parts": ('shrimp', 'fish', 'earthworm', 'planaria')}
VARIANTS = [{"case": c, "parts": ('earthworm', 'shrimp', 'planaria', 'fish')} for c in PICTURE if c != 'open']
ANSWER = solve(**PARAMS)
