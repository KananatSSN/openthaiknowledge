"""ข้อ 3 — two 105-cm benches make 210 cm = 2 m 10 cm (option 3).

The answer is (metres, centimetres) for k pieces of the given length. ``check`` lays the benches end to end and carries every 100 cm."""

PARAMS = {'cm': 105, 'k': 2}
ANSWER = (2, 10)
VARIANTS = [{'k': 3}, {'cm': 95}, {'cm': 48, 'k': 5}]


def solve(cm=105, k=2):
    return divmod(cm * k, 100)


def check(cm=105, k=2):
    m, c = 0, 0
    for _ in range(k):
        c += cm
        while c >= 100:
            c -= 100
            m += 1
    return (m, c)
