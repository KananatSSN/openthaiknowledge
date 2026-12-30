"""Q80: cross two pure lines, then let the F1 pollinate itself (ค)."""

PICTURE = {
    'cut': 'cut',
    'dust': 'dust',
    'self': 'self',
    'count': 'count',
}
# step: what is done
FACTS = {
    'cut': 'anthers cut from the mother flower',
    'dust': 'pollen brought from the other pure line',
    'self': 'F1 flower bagged to pollinate itself',
    'count': 'F2 plants counted, three to one',
}
WANTED = {
    'cut': lambda f: "cut" in f,
    'dust': lambda f: "brought" in f,
    'self': lambda f: "itself" in f,
    'count': lambda f: "three to one" in f,
}


def solve(case='cut', parts=('cut', 'dust', 'self', 'count')):
    return parts.index(PICTURE[case]) + 1


def check(case='cut', parts=('cut', 'dust', 'self', 'count')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Follow each plan with one gene and keep the one that fits."""
    def mate(one, two):
        return {"".join(sorted(a + b)) for a in one for b in two}
    plans = {"ก": ("cross", "mixed"), "ข": ("self", "pure"), "ค": ("cross", "pure"), "ง": ("self", "mixed")}
    good = []
    for mark, (first, parents) in plans.items():
        one, two = ("PP", "pp") if parents == "pure" else ("Pp", "Pp")
        children = mate(one, two) if first == "cross" else mate(one, one) | mate(two, two)
        if children == {"Pp"} and mate("Pp", "Pp") == {"PP", "Pp", "pp"}:
            good.append(mark)
    return good


PARAMS = {"case": 'cut', "parts": ('cut', 'dust', 'self', 'count')}
VARIANTS = [{"case": c, "parts": ('self', 'cut', 'count', 'dust')} for c in PICTURE if c != 'cut']
ANSWER = solve(**PARAMS)
