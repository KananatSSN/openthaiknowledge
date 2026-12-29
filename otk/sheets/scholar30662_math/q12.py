"""ข้อ 12 — f′ changes + to − at 1 and − to + at 3 only; f″(1) = (−1)²(−2)³(−3)⁴ = −648.

``check`` reads the signs beside each root and differentiates numerically; e is the last power."""
PARAMS = {'e': 4}
ANSWER = 'ก. 3; ข. 1; ค. −648'
VARIANTS = [{'e': 2}]


def solve(e=4):
    lows = [r for r, k in ((3, 3),) if k % 2]
    return f'ก. {lows[0]}; ข. 1; ค. {(1 - 2) ** 2 * (1 - 3) ** 3 * (1 - 4) ** e}'.replace('-', '−')


def check(e=4):
    def df(x):
        return (x - 1) * (x - 2) ** 2 * (x - 3) ** 3 * (x - 4) ** e
    h, low, high = 1e-3, [], []
    for r in (1, 2, 3, 4):
        a, b = df(r - h), df(r + h)
        if a < 0 < b:
            low.append(r)
        if a > 0 > b:
            high.append(r)
    assert len(low) == len(high) == 1
    slope = round((df(1 + 1e-5) - df(1 - 1e-5)) / 2e-5)
    return f'ก. {low[0]}; ข. {high[0]}; ค. {slope}'.replace('-', '−')
