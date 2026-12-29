"""Q33: planarians, earthworms, insects and sea slugs all have ganglia in the head (ค)."""

PICTURE = {
    'ladder': 'planaria',
    'chain': 'insect',
    'net': 'hydra',
    'ring': 'starfish',
}
# animal: (ganglia in the head, how the nerves run)
FACTS = {
    'hydra': (False, 'net'),
    'starfish': (False, 'ring and arms'),
    'planaria': (True, 'ladder'),
    'insect': (True, 'ventral chain'),
}
WANTED = {
    'ladder': lambda f: f == (True, "ladder"),
    'chain': lambda f: f == (True, "ventral chain"),
    'net': lambda f: f[1] == "net",
    'ring': lambda f: f[1] == "ring and arms",
}


def solve(case='ladder', parts=('hydra', 'starfish', 'planaria', 'insect')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='ladder', parts=('hydra', 'starfish', 'planaria', 'insect')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'ladder', "parts": ('hydra', 'starfish', 'planaria', 'insect')}
VARIANTS = [{"case": c, "parts": ('planaria', 'hydra', 'insect', 'starfish')} for c in PICTURE if c != 'ladder']
ANSWER = solve(**PARAMS)
