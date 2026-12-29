"""Q32: RNA is extracted, copied to DNA by reverse transcription, amplified by PCR and run on a gel (ค)."""

PICTURE = {
    'first': 'extract',
    'second': 'copy_back',
    'third': 'amplify',
    'last': 'run_gel',
}
# step: (place in the order, starts from, ends with)
FACTS = {
    'extract': (1, 'cell', 'RNA'),
    'copy_back': (2, 'RNA', 'DNA'),
    'amplify': (3, 'DNA', 'DNA'),
    'run_gel': (4, 'DNA', 'bands'),
}
WANTED = {
    'first': lambda f: f[0] == 1,
    'second': lambda f: f[1] == "RNA",
    'third': lambda f: f[1] == f[2] == "DNA",
    'last': lambda f: f[0] == 4,
}


def solve(case='first', parts=('extract', 'copy_back', 'amplify', 'run_gel')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='first', parts=('extract', 'copy_back', 'amplify', 'run_gel')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The option that puts the four steps in order."""
    name = {"R": "extract", "T": "copy_back", "P": "amplify", "E": "run_gel"}
    options = {"ก": "RETP", "ข": "PERT", "ค": "RTPE", "ง": "PRET"}
    return [mark for mark, order in options.items() if [FACTS[name[step]][0] for step in order] == [1, 2, 3, 4]]


PARAMS = {"case": 'first', "parts": ('extract', 'copy_back', 'amplify', 'run_gel')}
VARIANTS = [{"case": c, "parts": ('amplify', 'extract', 'run_gel', 'copy_back')} for c in PICTURE if c != 'first']
ANSWER = solve(**PARAMS)
