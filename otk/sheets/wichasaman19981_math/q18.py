"""ข้อ 18 — P₅₀: 72.2 < 73.9; shop 2 has P₃₀ = 49.2 < 50; shop 1 has Q₃ − Q₁ ≥ P₇₀ − P₃₀ = 32.6, so only ข holds.

Each tuple lists P₁₀, P₂₀, …, P₉₀. ``solve`` uses only the ordering of percentiles;
``check`` interpolates between the printed ones."""

PARAMS = {'shop1': (24.0, 39.5, 59.0, 70.3, 72.2, 74.0, 91.6, 93.2, 95.1),
          'shop2': (20.0, 42.8, 49.2, 60.7, 73.9, 75.8, 78.8, 88.6, 98.2)}
ANSWER = 'ข'
VARIANTS = [{'shop1': (24.0, 65.0, 66.0, 70.3, 75.0, 78.0, 80.0, 85.0, 95.1)},
            {'shop2': (20.0, 52.0, 55.0, 60.7, 73.9, 75.8, 78.8, 88.6, 98.2)},
            {'shop2': (20.0, 30.0, 41.0, 60.7, 70.0, 75.8, 78.8, 88.6, 98.2)}]


def solve(shop1=PARAMS['shop1'], shop2=PARAMS['shop2']):
    def p(shop, k):
        return shop[k // 10 - 1]

    assert p(shop2, 30) < 50 or p(shop2, 20) >= 50                      # else the table cannot decide
    assert p(shop1, 70) - p(shop1, 30) >= 30 or p(shop1, 80) - p(shop1, 20) < 30
    truth = {'ก': p(shop1, 50) > p(shop2, 50), 'ข': p(shop2, 30) < 50,
             'ค': p(shop1, 80) - p(shop1, 20) < 30}
    return ', '.join(k for k, t in truth.items() if t)


def check(shop1=PARAMS['shop1'], shop2=PARAMS['shop2']):
    def p(shop, k):
        i, f = divmod(k, 10)
        return shop[i - 1] + (shop[i] - shop[i - 1]) * f / 10 if f else shop[i - 1]

    truth = {'ก': p(shop1, 50) > p(shop2, 50), 'ข': p(shop2, 25) < 50,
             'ค': p(shop1, 75) - p(shop1, 25) < 30}
    return ', '.join(k for k, t in truth.items() if t)
