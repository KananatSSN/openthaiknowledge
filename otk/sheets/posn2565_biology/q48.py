"""Q48: the free 5' end hangs at the left, so copying runs from left to right (ข)."""

PICTURE = {
    'enzyme': 'polymerase',
    'new': 'rna',
    'read': 'template',
    'same': 'coding',
}
# part: its work
FACTS = {
    'polymerase': 'enzyme that moves along',
    'rna': 'new strand, first end hanging free',
    'template': 'strand that is read',
    'coding': 'strand not read',
}
WANTED = {
    'enzyme': lambda f: "enzyme" in f,
    'new': lambda f: "new strand" in f,
    'read': lambda f: f == "strand that is read",
    'same': lambda f: "not read" in f,
}


def solve(case='enzyme', parts=('polymerase', 'rna', 'template', 'coding')):
    return parts.index(PICTURE[case]) + 1


def check(case='enzyme', parts=('polymerase', 'rna', 'template', 'coding')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'enzyme', "parts": ('polymerase', 'rna', 'template', 'coding')}
VARIANTS = [{"case": c, "parts": ('template', 'polymerase', 'coding', 'rna')} for c in PICTURE if c != 'enzyme']
ANSWER = solve(**PARAMS)
