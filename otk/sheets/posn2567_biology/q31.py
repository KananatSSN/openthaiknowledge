"""Q31: botulinum toxin stops acetylcholine leaving the nerve, so muscles go limp; spasms are not a sign (ง)."""

PICTURE = {
    'limp': 'botulinum',
    'plugged': 'curare',
    'piling': 'nerve_gas',
    'usual': 'healthy',
}
# synapse: (acetylcholine let out, receptors free, enzyme clears it)
FACTS = {
    'botulinum': (False, True, True),
    'healthy': (True, True, True),
    'curare': (True, False, True),
    'nerve_gas': (True, True, False),
}
WANTED = {
    'limp': lambda f: not f[0],
    'plugged': lambda f: not f[1],
    'piling': lambda f: not f[2],
    'usual': lambda f: all(f),
}


def solve(case='limp', parts=('botulinum', 'healthy', 'curare', 'nerve_gas')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='limp', parts=('botulinum', 'healthy', 'curare', 'nerve_gas')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'limp', "parts": ('botulinum', 'healthy', 'curare', 'nerve_gas')}
VARIANTS = [{"case": c, "parts": ('curare', 'botulinum', 'nerve_gas', 'healthy')} for c in PICTURE if c != 'limp']
ANSWER = solve(**PARAMS)
