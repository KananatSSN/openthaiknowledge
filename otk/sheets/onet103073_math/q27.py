"""ข้อ 27 — The mean is 190/5 = 38; colours have no order, so no median; the five chest sizes all differ, so no mode: only ก.

The answer lists the correct statements. ``check`` uses the statistics module."""
import statistics

PARAMS = {'chest': (34, 42, 40, 36, 38)}
ANSWER = 'ก'
VARIANTS = [{'chest': (34, 42, 40, 36, 40)}, {'chest': (36, 42, 40, 36, 36)}, {'chest': (38, 38, 38, 36, 40)}]


def solve(chest=(34, 42, 40, 36, 38)):
    true = {'ก': sum(chest) == 38 * len(chest), 'ข': False,              # colours are names
            'ค': len(set(chest)) < len(chest)}
    return ', '.join(k for k, t in true.items() if t) or 'ไม่มี'


def check(chest=(34, 42, 40, 36, 38)):
    out = ['ก'] if statistics.mean(chest) == 38 else []
    if len(statistics.multimode(chest)) < len(chest):
        out.append('ค')
    return ', '.join(out) or 'ไม่มี'
