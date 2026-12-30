"""Q66: a human embryo implants as a blastocyst (ข)."""

PICTURE = {
    'settles': 'blastocyst',
    'first': 'zygote',
    'ball': 'morula',
    'late': 'fetus',
}
# stage: (day, what it is)
FACTS = {
    'zygote': (1, 'one cell'),
    'morula': (4, 'solid ball'),
    'blastocyst': (6, 'hollow ball with an inner mass'),
    'fetus': (70, 'organs in place'),
}
WANTED = {
    'settles': lambda f: "hollow" in f[1],
    'first': lambda f: f[0] == 1,
    'ball': lambda f: "solid" in f[1],
    'late': lambda f: f[0] > 56,
}


def solve(case='settles', parts=('zygote', 'morula', 'blastocyst', 'fetus')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='settles', parts=('zygote', 'morula', 'blastocyst', 'fetus')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The stage of days six to seven, when the embryo settles in the womb."""
    settles = [name for name, (day, _) in FACTS.items() if 6 <= day <= 7]
    return [mark for mark, name in {"ก": "zygote", "ข": "blastocyst", "ค": "morula", "ง": "fetus"}.items() if name in settles]


PARAMS = {"case": 'settles', "parts": ('zygote', 'morula', 'blastocyst', 'fetus')}
VARIANTS = [{"case": c, "parts": ('blastocyst', 'zygote', 'fetus', 'morula')} for c in PICTURE if c != 'settles']
ANSWER = solve(**PARAMS)
