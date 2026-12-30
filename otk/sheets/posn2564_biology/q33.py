"""Q33: freezing in fright, with a slowed heart, is put down to the parasympathetic system (ง)."""

PICTURE = {
    'rest': 'calm',
    'alarm': 'alarm',
    'drops': 'drops',
    'torch': 'torch',
}
# person: (pupil width in mm, beats in the strip); about 5 and 5 at rest
FACTS = {
    'alarm': (8, 8),
    'calm': (3, 3),
    'drops': (8, 5),
    'torch': (3, 5),
}
WANTED = {
    'rest': lambda f: f[0] < 5 and f[1] < 5,
    'alarm': lambda f: f[0] > 5 and f[1] > 5,
    'drops': lambda f: f[0] > 5 and f[1] == 5,
    'torch': lambda f: f[0] < 5 and f[1] == 5,
}


def solve(case='rest', parts=('alarm', 'calm', 'drops', 'torch')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='rest', parts=('alarm', 'calm', 'drops', 'torch')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Freezing goes with a slower heart; ask which system slows it."""
    heart_when_frozen = "slower"
    heart = {"sympathetic": "faster", "parasympathetic": "slower", "somatic": "same", "enteric": "same"}
    options = {"ก": "enteric", "ข": "somatic", "ค": "sympathetic", "ง": "parasympathetic"}
    return [mark for mark, system in options.items() if heart[system] == heart_when_frozen]


PARAMS = {"case": 'rest', "parts": ('alarm', 'calm', 'drops', 'torch')}
VARIANTS = [{"case": c, "parts": ('drops', 'alarm', 'torch', 'calm')} for c in PICTURE if c != 'rest']
ANSWER = solve(**PARAMS)
