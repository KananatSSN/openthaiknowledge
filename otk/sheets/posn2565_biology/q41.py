"""Q41: the water fern Thais eat is a monilophyte (ก)."""

PICTURE = {
    'fern': 'fern',
    'horsetail': 'horsetail',
    'cycad': 'cycad',
    'flower': 'fruit_tree',
}
# plant: the mark that tells its line
FACTS = {
    'fern': 'spore cases under a divided leaf',
    'horsetail': 'jointed stem with a spore cone',
    'cycad': 'one big cone on each plant',
    'fruit_tree': 'seeds inside a fruit',
}
WANTED = {
    'fern': lambda f: "leaf" in f,
    'horsetail': lambda f: "jointed" in f,
    'cycad': lambda f: "big cone" in f,
    'flower': lambda f: "fruit" in f,
}


def solve(case='fern', parts=('fern', 'horsetail', 'cycad', 'fruit_tree')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='fern', parts=('fern', 'horsetail', 'cycad', 'fruit_tree')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'fern', "parts": ('fern', 'horsetail', 'cycad', 'fruit_tree')}
VARIANTS = [{"case": c, "parts": ('cycad', 'fern', 'fruit_tree', 'horsetail')} for c in PICTURE if c != 'fern']
ANSWER = solve(**PARAMS)
