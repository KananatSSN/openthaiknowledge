"""Q3: many organic substances can enter cell respiration (ข)."""

PICTURE = {
    'fat': 'fat',
    'amino': 'amino',
    'glycerol': 'glycerol',
    'sugar': 'sugar',
}
# fuel: where it joins the road
FACTS = {
    'sugar': 'enters at the very start',
    'glycerol': 'enters half way down glycolysis',
    'fat': 'cut into two-carbon pieces that become acetyl CoA',
    'amino': 'loses its nitrogen before it enters',
}
WANTED = {
    'fat': lambda f: "acetyl" in f,
    'amino': lambda f: "nitrogen" in f,
    'glycerol': lambda f: "half way" in f,
    'sugar': lambda f: "very start" in f,
}


def solve(case='fat', parts=('sugar', 'glycerol', 'fat', 'amino')):
    return parts.index(PICTURE[case]) + 1


def check(case='fat', parts=('sugar', 'glycerol', 'fat', 'amino')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """True claims about respiration."""
    claims = {"ก": False,  # green leaves respire by day too
              "ข": len(FACTS) > 1,  # sugars, fats and proteins all feed it
              "ค": False,  # with no outer membrane no pile of protons is kept
              "ง": False}  # glycolysis in the cytosol still makes ATP
    return [mark for mark, true in claims.items() if true]


PARAMS = {"case": 'fat', "parts": ('sugar', 'glycerol', 'fat', 'amino')}
VARIANTS = [{"case": c, "parts": ('fat', 'sugar', 'amino', 'glycerol')} for c in PICTURE if c != 'fat']
ANSWER = solve(**PARAMS)
