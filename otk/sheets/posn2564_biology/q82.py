"""Q82: Mendel's segregation shows in meiosis, as when a cycad megaspore mother cell divides (ข)."""

PICTURE = {
    'homologs': 'homologs',
    'sisters': 'sisters',
    'body': 'body',
    'pairing': 'pairing',
}
# cell: (division, what goes to each pole)
FACTS = {
    'homologs': ('meiosis I', 'one whole chromosome of each pair'),
    'sisters': ('meiosis II', 'one half of each chromosome of one set'),
    'body': ('mitosis', 'one half of each chromosome of both sets'),
    'pairing': ('meiosis I', 'nothing yet, pairs line up in the middle'),
}
WANTED = {
    'homologs': lambda f: "whole" in f[1],
    'sisters': lambda f: f[0] == "meiosis II",
    'body': lambda f: f[0] == "mitosis",
    'pairing': lambda f: "line up" in f[1],
}


def solve(case='homologs', parts=('homologs', 'sisters', 'body', 'pairing')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='homologs', parts=('homologs', 'sisters', 'body', 'pairing')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The division that parts homologous chromosomes."""
    ways = {"ก": "mitosis", "ข": "meiosis I", "ค": "no division", "ง": "mitosis"}   # generative cell, megaspore mother cell, oogonium, gametangium
    return [mark for mark, way in ways.items() if way == FACTS["homologs"][0]]


PARAMS = {"case": 'homologs', "parts": ('homologs', 'sisters', 'body', 'pairing')}
VARIANTS = [{"case": c, "parts": ('body', 'homologs', 'pairing', 'sisters')} for c in PICTURE if c != 'homologs']
ANSWER = solve(**PARAMS)
