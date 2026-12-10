"""ข้อ 9 — the rope (1 m 15 cm) is longer than the ribbon (1 m 10 cm) (option 2).

Each length is (metres, centimetres). The answer is the longer item, or "เท่ากัน". ``check`` compares metres first, then centimetres."""

PARAMS = {'rope': (1, 15), 'ribbon': (1, 10)}
ANSWER = "เชือก"
VARIANTS = [{'ribbon': (1, 25)}, {'rope': (1, 10)}, {'rope': (0, 95), 'ribbon': (1, 0)}]


def solve(rope=(1, 15), ribbon=(1, 10)):
    a, b = 100 * rope[0] + rope[1], 100 * ribbon[0] + ribbon[1]
    return 'เท่ากัน' if a == b else ('เชือก' if a > b else 'ริบบิ้น')


def check(rope=(1, 15), ribbon=(1, 10)):
    if rope == ribbon:
        return 'เท่ากัน'
    return 'เชือก' if rope > ribbon else 'ริบบิ้น'
