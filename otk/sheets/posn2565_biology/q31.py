"""Q31: with sodium channels shut the membrane cannot depolarise, so no spike starts (ก)."""

PICTURE = {
    'puffer': 'no_sodium',
    'plain': 'normal',
    'potassium': 'slow_close',
    'strong': 'burst',
}
# trace: (spikes, milliseconds each lasts)
FACTS = {
    'normal': (1, 1),
    'no_sodium': (0, 0),
    'slow_close': (1, 4),
    'burst': (4, 1),
}
WANTED = {
    'puffer': lambda f: f[0] == 0,
    'plain': lambda f: f == (1, 1),
    'potassium': lambda f: f[1] > 1,
    'strong': lambda f: f[0] > 1,
}


def solve(case='puffer', parts=('normal', 'no_sodium', 'slow_close', 'burst')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='puffer', parts=('normal', 'no_sodium', 'slow_close', 'burst')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'puffer', "parts": ('normal', 'no_sodium', 'slow_close', 'burst')}
VARIANTS = [{"case": c, "parts": ('slow_close', 'normal', 'burst', 'no_sodium')} for c in PICTURE if c != 'puffer']
ANSWER = solve(**PARAMS)
