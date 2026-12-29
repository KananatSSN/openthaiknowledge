"""ข้อ 18 — The standard marks add to −1 + 0.5 = −0.5, 1 − 0.5 = 0.5 and −0.6 + 0.3 = −0.3: ฉวีวรรณ, then นิพนธ์.

``check`` compares the weighted sums 2x + y, which put the names in the same order."""
PARAMS = {'s': (5, 10)}
ANSWER = '5'
VARIANTS = [{'s': (10, 5)}]
_X = {'ส': (70, 75), 'ฉ': (80, 65), 'น': (72, 73)}
_O = ('สน', 'นฉ', 'ฉส', 'สน', 'ฉน')


def _pick(value):
    first, second = sorted(_X, key=value, reverse=True)[:2]
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if o == first + second)


def solve(s=(5, 10)):
    return _pick(lambda n: (_X[n][0] - 75) / s[0] + (_X[n][1] - 70) / s[1])


def check(s=(5, 10)):
    return _pick(lambda n: s[1] * _X[n][0] + s[0] * _X[n][1])
