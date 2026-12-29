"""Q2: leaves grown in the dark hold etioplasts, with few thylakoids (ง is wrong)."""

PICTURE = {
    'dark': 'etioplast',
    'oil': 'glyoxysome',
    'split': 'chloroplast',
    'krebs': 'mitochondrion',
}
# organelle: (membranes round it, what it does)
FACTS = {
    'glyoxysome': (1, 'glyoxylate cycle'),
    'etioplast': (2, 'waits for light'),
    'chloroplast': (2, 'photolysis'),
    'mitochondrion': (2, 'Krebs cycle'),
}
WANTED = {
    'dark': lambda f: f[1] == "waits for light",
    'oil': lambda f: f[0] == 1,
    'split': lambda f: f[1] == "photolysis",
    'krebs': lambda f: f[1] == "Krebs cycle",
}


def solve(case='dark', parts=('glyoxysome', 'etioplast', 'chloroplast', 'mitochondrion')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='dark', parts=('glyoxysome', 'etioplast', 'chloroplast', 'mitochondrion')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'dark', "parts": ('glyoxysome', 'etioplast', 'chloroplast', 'mitochondrion')}
VARIANTS = [{"case": c, "parts": ('chloroplast', 'glyoxysome', 'mitochondrion', 'etioplast')} for c in PICTURE if c != 'dark']
ANSWER = solve(**PARAMS)
