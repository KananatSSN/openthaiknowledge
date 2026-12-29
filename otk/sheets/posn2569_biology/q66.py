"""Q66: with both streams running the same way they end near the mean of 150 and 20, 85 mmHg, and the fish gets less
oxygen (ข)."""

PICTURE = {
    'reversed': 'reversed',
    'normal': 'normal',
    'poor water': 'poor_water',
    'thick': 'thick_gill',
}
# gill: (water in, water out, blood in, blood out, streams run opposite ways)
FACTS = {
    'normal': (150, 30, 20, 140, True),
    'reversed': (150, 85, 20, 85, False),
    'poor_water': (80, 28, 20, 72, True),
    'thick_gill': (150, 110, 20, 60, True),
}
WANTED = {
    'reversed': lambda f: not f[4],
    'normal': lambda f: f[3] - f[2] == max(g[3] - g[2] for g in FACTS.values()),
    'poor water': lambda f: f[0] < 100,
    'thick': lambda f: f[4] and f[1] > 100,
}


def solve(case='reversed', parts=('normal', 'reversed', 'poor_water', 'thick_gill')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='reversed', parts=('normal', 'reversed', 'poor_water', 'thick_gill')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Equal flows in the same direction settle at the mean of the two streams entering."""
    settled = (150 + 20) / 2
    gain, normal_gain = settled - 20, 140 - 20
    options = {"ก": (30, 1), "ข": (85, -1), "ค": (140, 0), "ง": (150, 1)}
    change = (gain > normal_gain) - (gain < normal_gain)
    return [option for option, printed in options.items() if printed == (settled, change)]


PARAMS = {"case": 'reversed', "parts": ('normal', 'reversed', 'poor_water', 'thick_gill')}
VARIANTS = [{"case": c, "parts": ('poor_water', 'normal', 'thick_gill', 'reversed')} for c in PICTURE if c != 'reversed']
ANSWER = solve(**PARAMS)
