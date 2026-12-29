"""ข้อ 32 — Each part of a box plot holds a quarter of the data: 12–18 holds half and 18–24 a quarter, so option 2 is false.

``five`` is the least value, Q₁, Q₂, Q₃ and the greatest. The answer lists the false options by number.
``check`` uses 200 scores spread evenly inside each part."""
FIVE = (10, 12, 16, 18, 24)
PARAMS = {'five': FIVE, 'spans': (((12, 16), (16, 18)), ((12, 18), (18, 24)), ((10, 12), (18, 24)), ((10, 16), (16, 24)))}
ANSWER = '2'
VARIANTS = [{'spans': (((10, 18), (18, 24)), ((10, 12), (12, 16)), ((10, 12), (16, 24)), ((10, 16), (12, 18)))},
            {'spans': (((12, 16), (16, 18)), ((10, 16), (12, 18)), ((10, 24), (10, 24)), ((16, 18), (18, 24)))}]


def solve(five=FIVE, spans=PARAMS['spans']):
    quarters = [five.index(b) - five.index(a) for pair in spans for a, b in pair]
    return ', '.join(str(i // 2 + 1) for i in range(0, 8, 2) if quarters[i] != quarters[i + 1]) or 'ไม่มี'


def check(five=FIVE, spans=PARAMS['spans']):
    scores = [a + (b - a) * (k + 0.5) / 50 for a, b in zip(five, five[1:]) for k in range(50)]

    def held(span):
        return sum(span[0] < s < span[1] for s in scores)
    return ', '.join(str(i) for i, (p, q) in enumerate(spans, 1) if held(p) != held(q)) or 'ไม่มี'
