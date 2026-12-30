"""Q15: the human gullet only passes food on, while part of the cow's gullet became a fermenting chamber (ง)."""

PICTURE = {
    'rumen': 'rumen',
    'gullet': 'gullet',
    'small': 'small',
    'large': 'large',
}
# part: its work
FACTS = {
    'gullet': 'only passes food on',
    'rumen': 'microbes ferment grass',
    'small': 'takes in digested food',
    'large': 'takes water back from waste',
}
WANTED = {
    'rumen': lambda f: "ferment" in f,
    'gullet': lambda f: "passes" in f,
    'small': lambda f: "digested" in f,
    'large': lambda f: "water" in f,
}


def solve(case='rumen', parts=('gullet', 'rumen', 'small', 'large')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='rumen', parts=('gullet', 'rumen', 'small', 'large')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Test the claims against the work of each part."""
    claims = {"ก": False,                                   # saliva digests starch in the mouth
              "ข": "digested" in FACTS["large"], "ค": False,  # the pancreas and liver help
              "ง": "passes" in FACTS["gullet"] and "ferment" in FACTS["rumen"]}
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'rumen', "parts": ('gullet', 'rumen', 'small', 'large')}
VARIANTS = [{"case": c, "parts": ('small', 'gullet', 'large', 'rumen')} for c in PICTURE if c != 'rumen']
ANSWER = solve(**PARAMS)
