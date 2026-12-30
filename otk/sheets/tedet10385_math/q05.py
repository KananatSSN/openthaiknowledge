"""ข้อ 5 — China has 77.2%, so the difference is 71%. The answer is the option number.

``check`` adds all shares back to the whole; o lists the options in thousands."""
PARAMS = {'o': (6025, 6030, 6035, 6040, 6045)}
ANSWER = 3
VARIANTS = [{'o': (6035, 6030, 6025, 6040, 6045)}]


def solve(o=(6025, 6030, 6035, 6040, 6045)):
    china = 1000 - (62 + 45 + 29 + 11 + 5 + 3 + 3 + 70)
    return o.index(8500 * (china - 62) // 1000) + 1


def check(o=(6025, 6030, 6035, 6040, 6045)):
    ok = []
    for k, gap in enumerate(o, 1):
        usa = 8500 * 0.062
        if abs(usa + gap + usa + 8500 * (0.045 + 0.029 + 0.011 + 0.005 + 0.003 + 0.003 + 0.07) - 8500) < 1e-6:
            ok.append(k)
    return ok[0] if len(ok) == 1 else None

