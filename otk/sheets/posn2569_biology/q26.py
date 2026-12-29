"""Q26: which statement about DNA replication is right? DNA ligase makes phosphodiester bonds (ง).
Both new strands grow 5' to 3' and both need primers, and helicase only opens the double strand."""

PICTURE = {
    'ligase': 'no_ligase',
    'primase': 'no_primase',
    'helicase': 'no_helicase',
    'all work': 'complete',
}
# fork: (templates apart?, new strands begun?, breaks left in the lagging strand)
FACTS = {
    'complete': (True, True, 0),
    'no_ligase': (True, True, 2),
    'no_primase': (True, False, 0),
    'no_helicase': (False, False, 0),
}
WANTED = {
    'ligase': lambda f: f[2] > 0,
    'primase': lambda f: f[0] and not f[1],
    'helicase': lambda f: not f[0],
    'all work': lambda f: f[1] and f[2] == 0,
}


def solve(case='ligase', parts=('complete', 'no_ligase', 'no_primase', 'no_helicase')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='ligase', parts=('complete', 'no_ligase', 'no_primase', 'no_helicase')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'ligase', "parts": ('complete', 'no_ligase', 'no_primase', 'no_helicase')}
VARIANTS = [{"case": c, "parts": ('no_primase', 'complete', 'no_helicase', 'no_ligase')} for c in PICTURE if c != 'ligase']
ANSWER = solve(**PARAMS)
