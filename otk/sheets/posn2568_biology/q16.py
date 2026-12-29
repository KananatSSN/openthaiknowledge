"""Q16: secreted enzymes are made on rough ER and packed by the Golgi, so such cells hold much of both (ค)."""

PICTURE = {
    'enzyme': 'enzyme_maker',
    'steroid': 'steroid_maker',
    'heart': 'mover',
    'macrophage': 'engulfer',
}
# cell: (rough ER, Golgi, smooth ER, mitochondria, lysosomes) as drawn
FACTS = {
    'enzyme_maker': (6, 2, 0, 4, 1),
    'steroid_maker': (0, 1, 6, 5, 1),
    'mover': (0, 0, 1, 15, 0),
    'engulfer': (1, 1, 0, 4, 13),
}
WANTED = {
    'enzyme': lambda f: max(f) == f[0],
    'steroid': lambda f: max(f) == f[2],
    'heart': lambda f: max(f) == f[3],
    'macrophage': lambda f: max(f) == f[4],
}


def solve(case='enzyme', parts=('enzyme_maker', 'steroid_maker', 'mover', 'engulfer')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='enzyme', parts=('enzyme_maker', 'steroid_maker', 'mover', 'engulfer')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'enzyme', "parts": ('enzyme_maker', 'steroid_maker', 'mover', 'engulfer')}
VARIANTS = [{"case": c, "parts": ('mover', 'enzyme_maker', 'engulfer', 'steroid_maker')} for c in PICTURE if c != 'enzyme']
ANSWER = solve(**PARAMS)
