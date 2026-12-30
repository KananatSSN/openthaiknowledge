"""Q70: the outermost membrane, D, is the chorion (ก)."""

PICTURE = {
    'outer': 'chorion',
    'waste': 'allantois',
    'guard': 'amnion',
    'food': 'yolk',
}
# sac: what it does
FACTS = {
    'amnion': 'liquid round the embryo guards it',
    'allantois': 'keeps waste and helps gas exchange',
    'yolk': 'holds food',
    'chorion': 'outermost, trades gases with the shell',
}
WANTED = {
    'outer': lambda f: "outermost" in f,
    'waste': lambda f: "waste" in f,
    'guard': lambda f: "guards" in f,
    'food': lambda f: "food" in f,
}


def solve(case='outer', parts=('amnion', 'allantois', 'yolk', 'chorion')):
    return parts.index(PICTURE[case]) + 1


def check(case='outer', parts=('amnion', 'allantois', 'yolk', 'chorion')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Name the lettered parts: A round the embryo, B villous plate, C yolk, D outermost."""
    part = {"A": "amnion", "B": "chorion with allantois", "C": "yolk", "D": "chorion"}
    claims = {"ก": part["D"] == "chorion", "ข": part["B"] == "allantois", "ค": part["C"] == "allantois", "ง": "gases" in FACTS[part["A"]]}
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'outer', "parts": ('amnion', 'allantois', 'yolk', 'chorion')}
VARIANTS = [{"case": c, "parts": ('yolk', 'amnion', 'chorion', 'allantois')} for c in PICTURE if c != 'outer']
ANSWER = solve(**PARAMS)
