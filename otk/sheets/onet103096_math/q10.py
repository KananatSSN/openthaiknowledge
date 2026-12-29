"""ข้อ 10 — The curve falls through the origin towards y = −1: y = 3⁻ˣ − 1.

``floor`` is the dashed line and ``falls`` tells the direction. The answer lists the options that fit.
``check`` tests points of each curve."""

PARAMS = {'floor': -1, 'falls': True}
ANSWER = 'y = 3⁻ˣ − 1'
VARIANTS = [{'falls': False}, {'floor': 1}, {'floor': 0, 'falls': False}]


def solve(floor=-1, falls=True):
    shift = {-1: ' − 1', 0: '', 1: ' + 1'}[floor]
    return f"y = 3{'⁻ˣ' if falls else 'ˣ'}{shift}"


def check(floor=-1, falls=True):
    options = {'y = 3⁻ˣ + 1': lambda x: 3.0 ** -x + 1, 'y = 3⁻ˣ − 1': lambda x: 3.0 ** -x - 1, 'y = 3ˣ': lambda x: 3.0 ** x,
               'y = 3ˣ + 1': lambda x: 3.0 ** x + 1, 'y = 3ˣ − 1': lambda x: 3.0 ** x - 1}
    far = 30 if falls else -30
    return ', '.join(o for o, f in options.items()
                     if abs(f(far) - floor) < 1e-9 and (f(1) < f(0)) == falls)
