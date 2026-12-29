"""Q83: a fixed action pattern runs to its end even when the stimulus is gone (ค)."""

PICTURE = {
    'pattern': 'egg_rolling',
    'reflex': 'knee_jerk',
    'wander': 'kinesis',
    'toward': 'taxis',
}
# behaviour: (kind, what marks it)
FACTS = {
    'egg_rolling': ('fixed action pattern', 'runs to the end'),
    'knee_jerk': ('reflex', 'one body part'),
    'kinesis': ('kinesis', 'random turns'),
    'taxis': ('taxis', 'one direction'),
}
WANTED = {
    'pattern': lambda f: f[1] == "runs to the end",
    'reflex': lambda f: f[0] == "reflex",
    'wander': lambda f: f[1] == "random turns",
    'toward': lambda f: f[1] == "one direction",
}


def solve(case='pattern', parts=('egg_rolling', 'knee_jerk', 'kinesis', 'taxis')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='pattern', parts=('egg_rolling', 'knee_jerk', 'kinesis', 'taxis')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'pattern', "parts": ('egg_rolling', 'knee_jerk', 'kinesis', 'taxis')}
VARIANTS = [{"case": c, "parts": ('kinesis', 'egg_rolling', 'taxis', 'knee_jerk')} for c in PICTURE if c != 'pattern']
ANSWER = solve(**PARAMS)
