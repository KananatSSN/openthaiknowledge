"""Q5: NADH cannot enter, so it gives its electrons to a carrier that passes them in (ง)."""

PICTURE = {
    'nadh': 'electrons',
    'three': 'pyruvate',
    'gas': 'oxygen',
    'trade': 'swap',
}
# picture: how it crosses
FACTS = {
    'electrons': 'hands electrons to a carrier',
    'pyruvate': 'moves in through a protein',
    'oxygen': 'slips between the lipids',
    'swap': 'trades places with another',
}
WANTED = {
    'nadh': lambda f: "electrons" in f,
    'three': lambda f: "protein" in f,
    'gas': lambda f: "lipids" in f,
    'trade': lambda f: "trades" in f,
}


def solve(case='nadh', parts=('electrons', 'pyruvate', 'oxygen', 'swap')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='nadh', parts=('electrons', 'pyruvate', 'oxygen', 'swap')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'nadh', "parts": ('electrons', 'pyruvate', 'oxygen', 'swap')}
VARIANTS = [{"case": c, "parts": ('oxygen', 'electrons', 'swap', 'pyruvate')} for c in PICTURE if c != 'nadh']
ANSWER = solve(**PARAMS)
