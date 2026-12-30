"""Q74: past half the carrying capacity the size still rises while its growth slows (ก)."""

PICTURE = {
    'slowing': 'slowing',
    'half': 'half',
    'full': 'full',
    'start': 'start',
}
# place on the curve: size as a percentage of the carrying capacity
FACTS = {
    'start': 6,
    'half': 50,
    'slowing': 82,
    'full': 100,
}
WANTED = {
    'slowing': lambda f: f > 50 and growth(f) > 0,
    'half': lambda f: growth(f) == max(growth(n) for n in range(101)),
    'full': lambda f: growth(f) == 0,
    'start': lambda f: f < 50,
}


def solve(case='slowing', parts=('start', 'half', 'slowing', 'full')):
    return parts.index(PICTURE[case]) + 1


def check(case='slowing', parts=('start', 'half', 'slowing', 'full')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def growth(size, capacity=100):
    """Logistic growth, up to the constant rate."""
    return size * (capacity - size)


def paper():
    """Step on from half the capacity and see how size and growth change."""
    size = [50.0]
    for _ in range(40):
        size.append(size[-1] + 0.002 * growth(size[-1]))
    bigger, faster = size[-1] > size[0], growth(size[-1]) > growth(size[0])
    claims = {"ก": (True, False), "ข": (False, False), "ค": (True, True)}
    return [mark for mark, row in claims.items() if row == (bigger, faster)] or ["ง"]


PARAMS = {"case": 'slowing', "parts": ('start', 'half', 'slowing', 'full')}
VARIANTS = [{"case": c, "parts": ('slowing', 'start', 'full', 'half')} for c in PICTURE if c != 'slowing']
ANSWER = solve(**PARAMS)
