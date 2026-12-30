"""ข้อ 12 — 2565 + 24 = 2589. The answer is the option number.

``check`` compares remainders by 4; o lists the options."""
PARAMS = {'o': (2588, 2589, 2590, 2591, 2592)}
ANSWER = 2
VARIANTS = [{'o': (2588, 2590, 2591, 2592, 2593)}]


def solve(o=(2588, 2589, 2590, 2591, 2592)):
    y = 2565
    while y not in o:
        y += 4
    return o.index(y) + 1


def check(o=(2588, 2589, 2590, 2591, 2592)):
    fit = [k for k, y in enumerate(o, 1) if y % 4 == 2557 % 4 and y > 2587]
    return fit[0] if len(fit) == 1 else None

