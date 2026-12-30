"""Q84: from tall yellow by short green, 6 of 16 F2 look unlike both parents, not 10 (ง is false)."""

PICTURE = {
    'selfed': 'selfed',
    'tested': 'tested',
    'one_gene': 'one_gene',
    'first': 'first',
}
# tray: (yellow round, yellow wrinkled, green round, green wrinkled)
FACTS = {
    'selfed': (9, 3, 3, 1),
    'tested': (4, 4, 4, 4),
    'one_gene': (12, 4, 0, 0),
    'first': (16, 0, 0, 0),
}
WANTED = {
    'selfed': lambda f: f == tray("YyRr", "YyRr"),
    'tested': lambda f: f == tray("YyRr", "yyrr"),
    'one_gene': lambda f: f == tray("YYRr", "YYRr"),
    'first': lambda f: f == tray("YYRR", "yyrr"),
}


def solve(case='selfed', parts=('selfed', 'tested', 'one_gene', 'first')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='selfed', parts=('selfed', 'tested', 'one_gene', 'first')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def tray(one, two):
    """Sixteen offspring of two plants written like YyRr."""
    count = {}
    for a in one[:2]:
        for b in one[2:]:
            for c in two[:2]:
                for d in two[2:]:
                    look = ((a + c).islower(), (b + d).islower())
                    count[look] = count.get(look, 0) + 1
    return tuple(count.get(look, 0) for look in ((False, False), (False, True), (True, False), (True, True)))


def paper():
    """Count F2 that match either pure parent, sixteen at a time."""
    both, first, second, neither = tray("YyRr", "YyRr")
    linked_looks, crossed_looks = both + neither, first + second
    claims = {"ก": linked_looks == 10, "ข": 16 - linked_looks == 6, "ค": crossed_looks == 6, "ง": 16 - linked_looks == 10}
    return [mark for mark, holds in claims.items() if not holds]


PARAMS = {"case": 'selfed', "parts": ('selfed', 'tested', 'one_gene', 'first')}
VARIANTS = [{"case": c, "parts": ('one_gene', 'selfed', 'first', 'tested')} for c in PICTURE if c != 'selfed']
ANSWER = solve(**PARAMS)
