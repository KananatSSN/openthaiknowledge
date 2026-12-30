"""Q11: starch stays in the cellophane bag while amino acids pass out; no printed row fits."""

PICTURE = {
    'whole': 'sorted',
    'torn': 'torn',
    'sealed': 'sealed',
    'swapped': 'swapped',
}
# bag: (starch inside, starch outside, amino acid inside, amino acid outside)
FACTS = {
    'sorted': (True, False, True, True),
    'torn': (True, True, True, True),
    'sealed': (True, False, True, False),
    'swapped': (False, True, True, True),
}
WANTED = {
    'whole': lambda f: f[0] and not f[1] and f[3],
    'torn': lambda f: f[0] and f[1],
    'sealed': lambda f: not f[1] and not f[3],
    'swapped': lambda f: not f[0],
}


def solve(case='whole', parts=('sorted', 'torn', 'sealed', 'swapped')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='whole', parts=('sorted', 'torn', 'sealed', 'swapped')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Rows of (Benedict, iodine, biuret) outside then inside the bag that match the chemistry.

    Boiled starch and free amino acids give no colour with Benedict or biuret reagent.
    """
    starch_in, starch_out, _, _ = FACTS["sorted"]
    truth = ((False, starch_out, False), (False, starch_in, False))
    rows = {"ก": ((True, False, True), (True, False, True)), "ข": ((True, True, True), (True, True, True)),
            "ค": ((False, False, True), (False, True, True)), "ง": ((False, False, False), (False, True, True))}
    return [mark for mark, row in rows.items() if row == truth]


PARAMS = {"case": 'whole', "parts": ('sorted', 'torn', 'sealed', 'swapped')}
VARIANTS = [{"case": c, "parts": ('sealed', 'sorted', 'swapped', 'torn')} for c in PICTURE if c != 'whole']
ANSWER = solve(**PARAMS)
