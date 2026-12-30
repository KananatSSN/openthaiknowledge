"""Q69: fertilisation, zygote, blastula, gastrula is the right order (ค)."""

PICTURE = {
    'blastula': 'blastula',
    'gastrula': 'gastrula',
    'morula': 'morula',
    'zygote': 'zygote',
}
# stage: (step, look)
FACTS = {
    'zygote': (1, 'one cell'),
    'morula': (2, 'solid ball of cells'),
    'blastula': (3, 'hollow ball'),
    'gastrula': (4, 'layers with an opening'),
}
WANTED = {
    'blastula': lambda f: "hollow" in f[1],
    'gastrula': lambda f: "layers" in f[1],
    'morula': lambda f: "solid" in f[1],
    'zygote': lambda f: f[0] == 1,
}


def solve(case='blastula', parts=('zygote', 'morula', 'blastula', 'gastrula')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='blastula', parts=('zygote', 'morula', 'blastula', 'gastrula')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Keep the lists whose steps only go forward."""
    step = {name: number for name, (number, _) in FACTS.items()} | {"fertilisation": 0, "embryo": 2, "organogenesis": 5, "fetus": 6}
    rows = {"ก": ("embryo", "zygote", "blastula", "morula"), "ข": ("zygote", "blastula", "fetus", "organogenesis"),
            "ค": ("fertilisation", "zygote", "blastula", "gastrula"), "ง": ("fetus", "blastula", "morula", "gastrula")}
    return [mark for mark, row in rows.items() if all(step[a] < step[b] for a, b in zip(row, row[1:]))]


PARAMS = {"case": 'blastula', "parts": ('zygote', 'morula', 'blastula', 'gastrula')}
VARIANTS = [{"case": c, "parts": ('blastula', 'zygote', 'gastrula', 'morula')} for c in PICTURE if c != 'blastula']
ANSWER = solve(**PARAMS)
