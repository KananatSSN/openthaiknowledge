"""Q3: weighing larvae and left-over feed after 14 days measures how well each feed works: the test and evaluation step (ง)."""

PICTURE = {
    'weigh': 'test',
    'read': 'gather',
    'design': 'plan',
    'tell': 'present',
}
# step: (place in the process, what is done)
FACTS = {
    'gather': (2, 'read'),
    'plan': (3, 'design'),
    'test': (5, 'measure'),
    'present': (6, 'tell'),
}
WANTED = {
    'weigh': lambda f: f[1] == "measure",
    'read': lambda f: f[1] == "read",
    'design': lambda f: f[1] == "design",
    'tell': lambda f: f[1] == "tell",
}


def solve(case='weigh', parts=('gather', 'plan', 'test', 'present')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='weigh', parts=('gather', 'plan', 'test', 'present')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'weigh', "parts": ('gather', 'plan', 'test', 'present')}
VARIANTS = [{"case": c, "parts": ('test', 'gather', 'present', 'plan')} for c in PICTURE if c != 'weigh']
ANSWER = solve(**PARAMS)
