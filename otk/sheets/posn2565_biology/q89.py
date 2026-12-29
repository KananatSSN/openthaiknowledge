"""Q89: not every variation is passed on, so ง does not fit natural selection."""

PICTURE = {
    'tails': 'trained',
    'many': 'crowd',
    'food': 'scarce',
    'vary': 'vary',
}
# point: what it shows
FACTS = {
    'crowd': 'more young than can live',
    'scarce': 'food is limited',
    'vary': 'members differ',
    'trained': 'a change got in life is not passed on',
}
WANTED = {
    'tails': lambda f: "not passed on" in f,
    'many': lambda f: "more young" in f,
    'food': lambda f: "limited" in f,
    'vary': lambda f: "differ" in f,
}


def solve(case='tails', parts=('crowd', 'scarce', 'vary', 'trained')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='tails', parts=('crowd', 'scarce', 'vary', 'trained')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'tails', "parts": ('crowd', 'scarce', 'vary', 'trained')}
VARIANTS = [{"case": c, "parts": ('vary', 'crowd', 'trained', 'scarce')} for c in PICTURE if c != 'tails']
ANSWER = solve(**PARAMS)
