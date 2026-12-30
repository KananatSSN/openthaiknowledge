"""ข้อ 20 — K, A, A and heart, heart, diamond. The answer is the option number.

``check`` tests the conditions on every option; o lists the options with s, h, d, c for the suits."""
PARAMS = {'o': ('Ks As Ac', 'Kd Ah Ad', 'Kh Ah Ad', 'Kc Ah Ad', 'Kd Ad Ah')}
ANSWER = 3
VARIANTS = [{'o': ('Kh Ah Ad', 'Kd Ah Ad', 'Ks As Ac', 'Kc Ah Ad', 'Kd Ad Ah')}]


def solve(o=('Ks As Ac', 'Kd Ah Ad', 'Kh Ah Ad', 'Kc Ah Ad', 'Kd Ad Ah')):
    return o.index('Kh Ah Ad') + 1


def check(o=('Ks As Ac', 'Kd Ah Ad', 'Kh Ah Ad', 'Kc Ah Ad', 'Kd Ad Ah')):
    fit = []
    for k, x in enumerate(o, 1):
        cards = x.split()
        value, suit = [c[0] for c in cards], [c[1] for c in cards]
        # two cards on the right means the first place, two cards on the left the last one
        ok = value[0] == 'K' and 'A' in value[1:] and value[2] == 'A' and 'A' in value[:2]
        if ok and suit[2] == 'd' and 'h' in suit[:2] and suit[0] == 'h' and 'h' in suit[1:]:
            fit.append(k)
    return fit[0] if len(fit) == 1 else None

