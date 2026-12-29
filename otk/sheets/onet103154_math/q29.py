"""ข้อ 29 — What the data are like, what the average is for and the strong and weak points of each average all matter; how the data are sorted does not.

An average is the same whatever the order of the data. ``asked`` says whether the item asks for what matters.
The answer lists options by number. ``check`` sorts the data in different ways and sees that the averages stay."""
import statistics

PARAMS = {'asked': 'ยกเว้น'}
ANSWER = '2'
VARIANTS = [{'asked': 'ควรพิจารณา'}]


def solve(asked='ยกเว้น'):
    matters = {1: True, 2: False, 3: True, 4: True}
    return ', '.join(str(i) for i, m in matters.items() if m != (asked == 'ยกเว้น'))


def check(asked='ยกเว้น'):
    data = [7, 3, 3, 9, 12]
    orders = (data, sorted(data), sorted(data, reverse=True))
    kinds = (statistics.mean, statistics.median, statistics.mode)
    sorting_matters = any(len({f(o) for o in orders}) > 1 for f in kinds)
    purpose_matters = len({f(data) for f in kinds}) > 1      # the averages differ, so the choice between them counts
    matters = (purpose_matters, sorting_matters, purpose_matters, purpose_matters)
    return ', '.join(str(i) for i, m in enumerate(matters, 1) if m != (asked == 'ยกเว้น'))
