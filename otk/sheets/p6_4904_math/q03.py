"""ข้อ 3 — 5 shaded and 7 unshaded: 5 : 7 (option 2).

The answer is (shaded, unshaded). ``check`` counts unshaded as the rest."""

PARAMS = {'shapes': (('circle', True), ('circle', False), ('square', False), ('square', False), ('square', True), ('square', True), ('triangle', True), ('triangle', True), ('triangle', False), ('triangle', False), ('triangle', False), ('triangle', False))}
ANSWER = (5, 7)
VARIANTS = [{'shapes': (('circle', True), ('circle', False), ('square', False), ('square', False), ('square', True), ('square', True), ('triangle', True), ('triangle', True), ('triangle', False))}, {'shapes': (('circle', False), ('square', False), ('square', False), ('square', True), ('square', True), ('triangle', True), ('triangle', True), ('triangle', False), ('triangle', False), ('triangle', False), ('triangle', False))}, {'shapes': (('circle', True), ('circle', False), ('square', False), ('square', False), ('square', True), ('square', True), ('triangle', True), ('triangle', True), ('triangle', False), ('triangle', False), ('triangle', False), ('triangle', False), ('circle', True))}]
NOTE = 'The shapes are read from the picture.'


def solve(shapes=(('circle', True), ('circle', False), ('square', False), ('square', False), ('square', True), ('square', True), ('triangle', True), ('triangle', True), ('triangle', False), ('triangle', False), ('triangle', False), ('triangle', False))):
    return (sum(1 for _, s in shapes if s), sum(1 for _, s in shapes if not s))


def check(shapes=(('circle', True), ('circle', False), ('square', False), ('square', False), ('square', True), ('square', True), ('triangle', True), ('triangle', True), ('triangle', False), ('triangle', False), ('triangle', False), ('triangle', False))):
    shaded = len([1 for _, s in shapes if s is True])
    return (shaded, len(shapes) - shaded)
