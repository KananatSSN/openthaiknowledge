"""ข้อ 2 — แพรว is 1 m 30 cm = 130 cm and พราว 120 cm, so แพรว is taller (option 3).

แพรว's height is (metres, centimetres); พราว's is in centimetres. The answer is the taller child, or "เท่ากัน". ``check`` compares digit strings of the centimetre heights."""

PARAMS = {'praew': (1, 30), 'prao': 120}
ANSWER = "แพรว"
VARIANTS = [{'prao': 135}, {'prao': 130}, {'praew': (0, 99), 'prao': 98}]


def solve(praew=(1, 30), prao=120):
    a = 100 * praew[0] + praew[1]
    return 'แพรว' if a > prao else 'พราว' if a < prao else 'เท่ากัน'


def check(praew=(1, 30), prao=120):
    a = str(100 * praew[0] + praew[1]).zfill(4)
    b = str(prao).zfill(4)
    return 'เท่ากัน' if a == b else ('แพรว' if a > b else 'พราว')
