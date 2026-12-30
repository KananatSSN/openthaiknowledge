"""Q5: the drawn enzyme moves a phosphate, it does not oxidise anything (ก is false)."""

PICTURE = {
    'hand': 'hand',
    'strip': 'strip',
    'spend': 'spend',
    'split': 'split',
}
# enzyme: its job
FACTS = {
    'hand': 'moves a phosphate from its food to ADP',
    'spend': 'moves a phosphate from ATP to its food',
    'strip': 'takes electrons from its food for NAD',
    'split': 'cuts its food with water',
}
WANTED = {
    'hand': lambda f: "to ADP" in f,
    'strip': lambda f: "electrons" in f,
    'spend': lambda f: "from ATP" in f,
    'split': lambda f: "water" in f,
}


def solve(case='hand', parts=('hand', 'spend', 'strip', 'split')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='hand', parts=('hand', 'spend', 'strip', 'split')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Test the claims about an enzyme that hands a phosphate to ADP."""
    claims = {"ก": "electrons" in FACTS["hand"],            # oxidation would take electrons
              "ข": True, "ค": True,                         # the last step of glycolysis, in bacteria too
              "ง": True}                                    # succinyl-CoA synthetase in the matrix
    return [mark for mark, holds in claims.items() if not holds]


PARAMS = {"case": 'hand', "parts": ('hand', 'spend', 'strip', 'split')}
VARIANTS = [{"case": c, "parts": ('strip', 'hand', 'split', 'spend')} for c in PICTURE if c != 'hand']
ANSWER = solve(**PARAMS)
