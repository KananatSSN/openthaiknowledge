"""ข้อ 28 — ฟังก์ชันเชิงเวกเตอร์ที่มีความยาวคงตัว: |i + j + k| = √3, |cos t i + sin t j + k| = √2,
|e i + sin(t³) j + cos(t³) k| = √(e² + 1): all three (option 4). ``solve`` uses sin² + cos² = 1 on each;
``check`` samples the lengths.
"""

import math

from ._opts import with_all

PARAMS = {"c": 1.0}
ANSWER = (1, 2, 3, 4)
VARIANTS = [{"c": 2.0}, {"c": 0.0}, {"c": -1.5}]


def _options(c):
    """c scales the constant third component of option 2."""
    return {1: lambda t: (1.0, 1.0, 1.0), 2: lambda t: (math.cos(t), math.sin(t), c),
            3: lambda t: (math.e, math.sin(t ** 3), math.cos(t ** 3))}


# components as (kind, amplitude, argument): "const", or "sin"/"cos" of an argument (as a label)
FORMS = {1: [("const", 1.0, None)] * 3, 2: [("cos", 1.0, "t"), ("sin", 1.0, "t"), ("const", "c", None)],
         3: [("const", math.e, None), ("sin", 1.0, "t³"), ("cos", 1.0, "t³")]}


def solve(c=1.0):
    """|r|² is constant when every sin of an argument is paired with a cos of the same argument and amplitude."""
    good = []
    for k, comps in FORMS.items():
        trig = [(kind, amp, arg) for kind, amp, arg in comps if kind != "const"]
        sines = sorted((arg, amp) for kind, amp, arg in trig if kind == "sin")
        cosines = sorted((arg, amp) for kind, amp, arg in trig if kind == "cos")
        if sines == cosines:
            good.append(k)
    return with_all(good)


def check(c=1.0):
    good = []
    for k, r in _options(c).items():
        lengths = [math.sqrt(sum(v * v for v in r(t))) for t in (0.0, 0.4, 1.3, 2.9, -2.0)]
        if max(lengths) - min(lengths) < 1e-12:
            good.append(k)
    return with_all(good)
