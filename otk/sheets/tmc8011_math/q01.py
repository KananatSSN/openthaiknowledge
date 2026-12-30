"""ข้อ 1 — X′ = {I, 5}: {I} is a subset; ∅ and {I} are not elements and 0 is not a set.

``check`` builds the sets; extra = True puts {I} into the universe as an element."""
PARAMS = {'extra': False}
ANSWER = 'ก'
VARIANTS = [{'extra': True}]


def solve(extra=False):
    return 'ก, ค' if extra else 'ก'


def check(extra=False):
    one = frozenset('I')
    rest = ({'I', 'T', 'M', 'C', 5} | ({one} if extra else set())) - {'T', 'M', 'C'}
    zero = 0
    good = (one <= rest, frozenset() in rest, one in rest, isinstance(zero, frozenset) and zero <= rest)
    return ', '.join(k for k, ok in zip('กขคง', good) if ok)
