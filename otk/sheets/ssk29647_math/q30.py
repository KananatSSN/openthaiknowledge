"""ข้อ 1.30 — ∠CAB = 180 − 22 − 130 = 28°, and y = ∠ACD equals it (alternate angles), so y = 28; in triangle ACD, x = 180 − 125 − 28 = 27
(option 4).

The answer is (x, y). ``check`` adds the angles in the other order."""

PARAMS = {'abc': 22, 'adc': 125, 'acb': 130}
ANSWER = (27, 28)
VARIANTS = [{'abc': 20}, {'adc': 120}, {'acb': 125, 'abc': 25}]
NOTE = 'The angles are placed as the transcript describes the figure.'


def solve(abc=22, adc=125, acb=130):
    cab = 180 - abc - acb
    return (180 - adc - cab, cab)


def check(abc=22, adc=125, acb=130):
    y = 180 - (abc + acb)                 # alternate to ∠CAB across the parallels
    x = 180 - y - adc
    return (x, y)
