"""Q51: a change in a gene may or may not change the amino acids (ข)."""

PICTURE = {
    'unchanged': 'silent',
    'one': 'swapped',
    'stop': 'cut_short',
    'frame': 'shifted',
}
# message from a changed copy: amino acids it gives
FACTS = {
    'silent': ('Met', 'Ala', 'Gln', 'Tyr', 'Trp'),
    'swapped': ('Met', 'Ala', 'Glu', 'Tyr', 'Trp'),
    'cut_short': ('Met', 'Ala', 'Gln'),
    'shifted': ('Met', 'Val', 'Asn', 'Thr'),
}
WANTED = {
    'unchanged': lambda f: f == ("Met", "Ala", "Gln", "Tyr", "Trp"),
    'one': lambda f: len(f) == 5 and f[2] == "Glu",
    'stop': lambda f: len(f) == 3,
    'frame': lambda f: f[1:] == ("Val", "Asn", "Thr"),
}


def solve(case='unchanged', parts=('silent', 'swapped', 'cut_short', 'shifted')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='unchanged', parts=('silent', 'swapped', 'cut_short', 'shifted')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'unchanged', "parts": ('silent', 'swapped', 'cut_short', 'shifted')}
VARIANTS = [{"case": c, "parts": ('cut_short', 'silent', 'shifted', 'swapped')} for c in PICTURE if c != 'unchanged']
ANSWER = solve(**PARAMS)
