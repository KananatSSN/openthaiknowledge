"""ข้อ 1 — 1 and 2 are elements of A, but {1, 2} is not, so {{1, 2}} ⊂ A is false.

``check`` builds the sets and tests every option; extra = True adds the element {1, 2} to A."""
PARAMS = {'extra': False}
ANSWER = '3'
VARIANTS = [{'extra': True}]


def solve(extra=False):
    return 'ไม่มี' if extra else '3'


def check(extra=False):
    def s(*v):
        return frozenset(v)
    A = s(1, 2, s(1), s(2), s(1, s(1)), s(2, s(2)), *([s(1, 2)] if extra else []))
    options = (s(1, s(1)), s(s(1), s(2)), s(s(1, 2)), s(2, s(2)), s(s(2, s(2))))
    return ', '.join(str(k) for k, v in enumerate(options, 1) if not v <= A) or 'ไม่มี'
