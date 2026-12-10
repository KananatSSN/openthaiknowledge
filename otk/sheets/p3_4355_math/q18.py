"""ข้อ 18 — มะลิ is 1 m 25 cm = 125 cm and วันใหม่ 115 cm, so มะลิ is taller (option 1).

มะลิ's height is (metres, centimetres); วันใหม่'s is in centimetres. The answer is the taller child, or "เท่ากัน" when equal. ``check`` compares digit strings of the centimetre heights."""

PARAMS = {'mali': (1, 25), 'wanmai': 115}
ANSWER = "มะลิ"
VARIANTS = [{'wanmai': 132}, {'wanmai': 125}, {'mali': (0, 98), 'wanmai': 97}]


def solve(mali=(1, 25), wanmai=115):
    a = 100 * mali[0] + mali[1]
    return 'มะลิ' if a > wanmai else 'วันใหม่' if a < wanmai else 'เท่ากัน'


def check(mali=(1, 25), wanmai=115):
    a = str(100 * mali[0] + mali[1]).zfill(4)
    b = str(wanmai).zfill(4)
    return 'เท่ากัน' if a == b else ('มะลิ' if a > b else 'วันใหม่')
