"""Q91: hybrid breakdown acts after the zygote forms, the other three before (ข)."""

PICTURE = {
    'after': 'breakdown',
    'place': 'habitat',
    'signal': 'behaviour',
    'body': 'structure',
}
# what keeps two kinds apart: how
FACTS = {
    'habitat': 'live in different places',
    'behaviour': 'different mating signals',
    'structure': 'bodies do not fit',
    'breakdown': 'second generation is weak',
}
WANTED = {
    'after': lambda f: "second generation" in f,
    'place': lambda f: "places" in f,
    'signal': lambda f: "signals" in f,
    'body': lambda f: "fit" in f,
}


def solve(case='after', parts=('habitat', 'behaviour', 'structure', 'breakdown')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='after', parts=('habitat', 'behaviour', 'structure', 'breakdown')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The option whose barrier acts on the other side of the zygote from the rest."""
    before = {"ก": "habitat", "ข": "breakdown", "ค": "structure", "ง": "behaviour"}
    late = {mark: "generation" in FACTS[part] for mark, part in before.items()}
    return [mark for mark in late if sum(late[mark] == other for other in late.values()) == 1]


PARAMS = {"case": 'after', "parts": ('habitat', 'behaviour', 'structure', 'breakdown')}
VARIANTS = [{"case": c, "parts": ('structure', 'habitat', 'breakdown', 'behaviour')} for c in PICTURE if c != 'after']
ANSWER = solve(**PARAMS)
