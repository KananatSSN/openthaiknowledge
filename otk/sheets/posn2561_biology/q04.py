"""Q4: malate to oxaloacetate belongs to the Krebs cycle in the mitochondrion (ข)."""

PICTURE = {
    'mitochondrion': 'acid',
    'gain': 'handover',
    'spend': 'charge',
    'shift': 'shift',
}
# reaction: (carbons, helper used, helper made, phosphates before, phosphates after)
FACTS = {
    'handover': (3, 'ADP', 'ATP', 2, 1),
    'acid': (4, 'NAD+', 'NADH', 0, 0),
    'charge': (6, 'ATP', 'ADP', 1, 2),
    'shift': (3, '', '', 1, 1),
}
WANTED = {
    'mitochondrion': lambda f: f[0] == 4,
    'gain': lambda f: f[2] == "ATP",
    'spend': lambda f: f[1] == "ATP",
    'shift': lambda f: not f[1] and f[3] == f[4],
}


def solve(case='mitochondrion', parts=('handover', 'acid', 'charge', 'shift')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='mitochondrion', parts=('handover', 'acid', 'charge', 'shift')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Reactions whose substrate is an acid of the Krebs cycle."""
    options = {"ก": FACTS["handover"], "ข": FACTS["acid"], "ค": FACTS["charge"], "ง": FACTS["shift"]}
    return [mark for mark, (carbons, _, _, before, after) in options.items() if before == after == 0]


PARAMS = {"case": 'mitochondrion', "parts": ('handover', 'acid', 'charge', 'shift')}
VARIANTS = [{"case": c, "parts": ('charge', 'handover', 'shift', 'acid')} for c in PICTURE if c != 'mitochondrion']
ANSWER = solve(**PARAMS)
