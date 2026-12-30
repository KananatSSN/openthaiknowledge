"""ข้อ 10 — The letters repeat after 14; 2556 = 14 · 182 + 8 and the eighth is L.

``check`` writes the sequence down; n is the 2556."""
PARAMS = {'n': 2556}
ANSWER = 'L'
VARIANTS = [{'n': 2563}]


def solve(n=2556):
    return 'TMCTHAILAND3RD'[(n - 1) % 14]


def check(n=2556):
    text = ''
    while len(text) < n:
        text += 'TMC' + 'THAILAND' + '3RD'
    return text[n - 1]

