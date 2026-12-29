"""Q65: the acrosome comes from the Golgi body (ข)."""

PICTURE = {
    'enzymes': 'cap',
    'genes': 'head',
    'power': 'middle',
    'swim': 'tail',
}
# part: what it is
FACTS = {
    'cap': 'sac of enzymes from the Golgi body',
    'head': 'tightly packed DNA',
    'middle': 'rings of mitochondria',
    'tail': 'microtubules that beat',
}
WANTED = {
    'enzymes': lambda f: "Golgi" in f,
    'genes': lambda f: "DNA" in f,
    'power': lambda f: "mitochondria" in f,
    'swim': lambda f: "beat" in f,
}


def solve(case='enzymes', parts=('cap', 'head', 'middle', 'tail')):
    return parts.index(PICTURE[case]) + 1


def check(case='enzymes', parts=('cap', 'head', 'middle', 'tail')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'enzymes', "parts": ('cap', 'head', 'middle', 'tail')}
VARIANTS = [{"case": c, "parts": ('middle', 'cap', 'tail', 'head')} for c in PICTURE if c != 'enzymes']
ANSWER = solve(**PARAMS)
