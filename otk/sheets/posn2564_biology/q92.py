"""Q92: ideas on evolution rest on fossils of every age, not mostly the oldest (ง is false)."""

PICTURE = {
    'oldest': 'trilobite',
    'newest': 'mammoth',
    'second': 'fish',
    'reptile': 'dinosaur',
}
# fossil: (layer counted from the bottom, what it is)
FACTS = {
    'trilobite': (1, 'sea animal with a jointed shell'),
    'fish': (2, 'first animals with a backbone'),
    'dinosaur': (3, 'large land reptile'),
    'mammoth': (4, 'large hairy mammal'),
}
WANTED = {
    'oldest': lambda f: f[0] == min(g[0] for g in FACTS.values()),
    'newest': lambda f: f[0] == max(g[0] for g in FACTS.values()),
    'second': lambda f: f[0] == 2,
    'reptile': lambda f: "reptile" in f[1],
}


def solve(case='oldest', parts=('trilobite', 'fish', 'dinosaur', 'mammoth')):
    return parts.index(PICTURE[case]) + 1


def check(case='oldest', parts=('trilobite', 'fish', 'dinosaur', 'mammoth')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Test the claims against the layers."""
    order = sorted(FACTS, key=lambda name: FACTS[name][0])
    uses_only_old = False                                    # change is read by comparing layers of all ages
    claims = {"ก": len({FACTS[n][0] for n in order}) == len(order), "ข": "shell" in FACTS[order[0]][1], "ค": order[0] == "trilobite" and order[-1] == "mammoth", "ง": uses_only_old}
    return [mark for mark, holds in claims.items() if not holds]


PARAMS = {"case": 'oldest', "parts": ('trilobite', 'fish', 'dinosaur', 'mammoth')}
VARIANTS = [{"case": c, "parts": ('dinosaur', 'trilobite', 'mammoth', 'fish')} for c in PICTURE if c != 'oldest']
ANSWER = solve(**PARAMS)
