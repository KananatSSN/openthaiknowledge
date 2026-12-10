"""ข้อ 17 — a 3 m cube is 300³ cm³ ÷ 1000 = 27000 litres (option 4).

The answer is litres for side s metres. The item asks for the number sentence; the answer records its value. ``check`` uses 1 m³ = 1000 L."""

PARAMS = {'s': 3}
ANSWER = 27000
VARIANTS = [{'s': 2}, {'s': 5}, {'s': 1}]


def solve(s=3):
    return (100 * s) ** 3 // 1000


def check(s=3):
    return s ** 3 * 1000
