"""ข้อ 16 — The film is reached 90 minutes after they meet, not after 17:00. The answer is the option number.

``check`` goes minute by minute; o lists both times as hours and minutes."""
PARAMS = {'o': ((1455, 1615), (1510, 1630), (1505, 1635), (1515, 1650), (1535, 1700))}
ANSWER = 3
VARIANTS = [{'o': ((1505, 1635), (1510, 1630), (1455, 1615), (1515, 1650), (1535, 1700))}]


def solve(o=((1455, 1615), (1510, 1630), (1505, 1635), (1515, 1650), (1535, 1700))):
    minutes = lambda t: t // 100 * 60 + t % 100
    fit = [k for k, (a, b) in enumerate(o, 1) if minutes(b) - minutes(a) == 10 + 80 and b <= 1700]
    return fit[0] if len(fit) == 1 else None


def check(o=((1455, 1615), (1510, 1630), (1505, 1635), (1515, 1650), (1535, 1700))):
    for k, (a, b) in enumerate(o, 1):
        t = a
        for _ in range(10 + 60 + 20):
            t += 1
            if t % 100 == 60:
                t += 40
        if t == b and b <= 1700:
            return k

