"""ข้อ 35 — The possible results of a random experiment are known in advance, but they need not be equally likely (a loaded die), so only (ก) is right.

``fair_only`` narrows the experiments to fair ones. The answer lists the right statements. ``check`` tests both statements on
experiments given as {result: chance}."""
PARAMS = {'fair_only': False}
ANSWER = 'ก'
VARIANTS = [{'fair_only': True}]


def solve(fair_only=False):
    return 'ก, ข' if fair_only else 'ก'


def check(fair_only=False):
    experiments = [{'หัว': 1 / 2, 'ก้อย': 1 / 2}, dict.fromkeys(range(1, 7), 1 / 6)]
    if not fair_only:
        experiments += [{'แดง': 3 / 4, 'ขาว': 1 / 4}]
    true = ['ก'] if all(len(e) > 1 and abs(sum(e.values()) - 1) < 1e-9 for e in experiments) else []
    if all(len(set(e.values())) == 1 for e in experiments):
        true.append('ข')
    return ', '.join(true)
