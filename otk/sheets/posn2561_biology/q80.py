"""Q80: from two double hybrids the rarest young are short with green seeds, not short with yellow (ข)."""

from itertools import product


PICTURE = {
    'both': 'both',
    'pure': 'pure',
    'back': 'back',
    'half': 'half',
}
# cross: (parent, parent, tall purple, tall white, short purple, short white)
FACTS = {
    'both': ('TtPp', 'TtPp', 9, 3, 3, 1),
    'pure': ('TTPP', 'ttpp', 16, 0, 0, 0),
    'back': ('TtPp', 'ttpp', 4, 4, 4, 4),
    'half': ('Ttpp', 'ttpp', 0, 8, 0, 8),
}
WANTED = {
    'both': lambda f: f[:2] == ("TtPp", "TtPp"),
    'pure': lambda f: f[:2] == ("TTPP", "ttpp"),
    'back': lambda f: f[:2] == ("TtPp", "ttpp"),
    'half': lambda f: f[:2] == ("Ttpp", "ttpp"),
}


def solve(case='both', parts=('both', 'pure', 'back', 'half')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='both', parts=('both', 'pure', 'back', 'half')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def young(mother, father):
    """All equally likely offspring of two plants written like 'TtPp'."""
    halves = [["".join(cell) for cell in product(*(plant[i:i + 2] for i in range(0, len(plant), 2)))] for plant in (mother, father)]
    return [tuple("".join(sorted(a + b)) for a, b in zip(one, other)) for one, other in product(*halves)]


def looks(mother, father):
    """How many of the offspring show each look; True marks the dominant form."""
    shown = [tuple(pair[0].isupper() for pair in plant) for plant in young(mother, father)]
    return {look: shown.count(look) for look in set(shown)}


def paper():
    """The false claim about crosses of pea plants."""
    for mother, father, *counts in FACTS.values():
        found = looks(mother, father)
        total = sum(found.values())
        assert [16 * found.get(look, 0) // total for look in ((True, True), (True, False), (False, True), (False, False))] == counts
    double = looks("TtYy", "TtYy")
    fourth = young("RrYy", "rryy")
    claims = {
        "ก": set(looks("TTPP", "ttpp")) == {(True, True)},
        "ข": len(double) == 4 and min(double, key=double.get) == (False, True),
        "ค": all(len(looks("ppRR", hybrid)) == 2 for hybrid in ("PpRR", "PpRr")),
        "ง": len(set(fourth)) == 4 and len({fourth.count(kind) for kind in fourth}) == 1,
    }
    return [mark for mark, true in claims.items() if not true]


PARAMS = {"case": 'both', "parts": ('both', 'pure', 'back', 'half')}
VARIANTS = [{"case": c, "parts": ('back', 'both', 'half', 'pure')} for c in PICTURE if c != 'both']
ANSWER = solve(**PARAMS)
