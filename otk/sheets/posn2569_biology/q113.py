"""Q113: C loses most of its young early but bears very many; its numbers do not start out growing slower than A's, which bears
few, so ง is the wrong statement."""

PICTURE = {
    'early': 'early_loss',
    'care': 'late_loss',
    'steady': 'steady_loss',
    'steps': 'stepped_loss',
}
# curve: survivors of 1,000 at 10%, 50% and 90% of the longest life
FACTS = {
    'late_loss': (972.7, 859.8, 59.7),
    'steady_loss': (501.2, 31.6, 2.0),
    'early_loss': (5.6, 1.7, 1.1),
    'stepped_loss': (999.6, 47.2, 4.4),
}
WANTED = {
    'early': lambda f: f[0] < 100,
    'care': lambda f: f[1] > 500,
    'steady': lambda f: abs(f[0] / f[1] - f[1] / f[2]) < 1,
    'steps': lambda f: f[0] > 990 and f[1] < 100,
}


def solve(case='early', parts=('late_loss', 'steady_loss', 'early_loss', 'stepped_loss')):
    return parts.index(PICTURE[case]) + 1


def check(case='early', parts=('late_loss', 'steady_loss', 'early_loss', 'stepped_loss')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'early', "parts": ('late_loss', 'steady_loss', 'early_loss', 'stepped_loss')}
VARIANTS = [{"case": c, "parts": ('early_loss', 'late_loss', 'stepped_loss', 'steady_loss')} for c in PICTURE if c != 'early']
ANSWER = solve(**PARAMS)
