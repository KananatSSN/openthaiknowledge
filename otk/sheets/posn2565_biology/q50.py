"""Q50: a restriction enzyme cuts and DNA ligase joins to make recombinant DNA (ก)."""

PICTURE = {
    'cut': 'cutter',
    'join': 'joiner',
    'copy': 'copier',
    'open': 'opener',
}
# enzyme: its work
FACTS = {
    'cutter': 'cuts both strands at one word',
    'joiner': 'seals two pieces',
    'copier': 'adds letters after a primer',
    'opener': 'parts the two strands',
}
WANTED = {
    'cut': lambda f: "cuts" in f,
    'join': lambda f: "seals" in f,
    'copy': lambda f: "primer" in f,
    'open': lambda f: "parts" in f,
}


def solve(case='cut', parts=('cutter', 'joiner', 'copier', 'opener')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='cut', parts=('cutter', 'joiner', 'copier', 'opener')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'cut', "parts": ('cutter', 'joiner', 'copier', 'opener')}
VARIANTS = [{"case": c, "parts": ('copier', 'cutter', 'opener', 'joiner')} for c in PICTURE if c != 'cut']
ANSWER = solve(**PARAMS)
