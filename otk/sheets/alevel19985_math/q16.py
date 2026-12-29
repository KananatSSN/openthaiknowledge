"""ข้อ 16 — (x − 3)² − y² = 1 is a hyperbola whose transverse axis is parallel to the X axis.

``c`` is the 8 of the paper. ``check`` sees which axis of symmetry the curve meets."""

PARAMS = {'c': 8}
ANSWER = 'ไฮเพอร์โบลาที่มีแกนตามขวางขนานกับแกน X'
VARIANTS = [{'c': 5}, {'c': 10}, {'c': 13}]


def solve(c=8):
    return f"ไฮเพอร์โบลาที่มีแกนตามขวางขนานกับแกน {'X' if 9 - c > 0 else 'Y'}"


def check(c=8):
    meets_x = any((x * x - 6 * x + c) * ((x + 0.01) ** 2 - 6 * (x + 0.01) + c) <= 0
                  for x in (i / 100 for i in range(-1000, 1600)))          # on y = 0
    meets_y = any((y * y + 9 - c) * ((y + 0.01) ** 2 + 9 - c) <= 0
                  for y in (i / 100 for i in range(-1000, 1000)))          # on x = 3
    assert meets_x != meets_y
    return f"ไฮเพอร์โบลาที่มีแกนตามขวางขนานกับแกน {'X' if meets_x else 'Y'}"
