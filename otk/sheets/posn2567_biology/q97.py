"""Q97: the kidney sends out erythropoietin when oxygen is short (ก)."""

PICTURE = {
    'signal': 'kidney',
    'factory': 'marrow',
    'scrap': 'spleen',
    'air': 'lungs',
}
# organ: its work for red cells
FACTS = {
    'kidney': 'sends out erythropoietin',
    'marrow': 'makes red cells',
    'spleen': 'breaks down old red cells',
    'lungs': 'take in oxygen',
}
WANTED = {
    'signal': lambda f: "erythropoietin" in f,
    'factory': lambda f: "makes" in f,
    'scrap': lambda f: "old" in f,
    'air': lambda f: "oxygen" in f,
}


def solve(case='signal', parts=('kidney', 'marrow', 'spleen', 'lungs')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='signal', parts=('kidney', 'marrow', 'spleen', 'lungs')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'signal', "parts": ('kidney', 'marrow', 'spleen', 'lungs')}
VARIANTS = [{"case": c, "parts": ('spleen', 'kidney', 'lungs', 'marrow')} for c in PICTURE if c != 'signal']
ANSWER = solve(**PARAMS)
