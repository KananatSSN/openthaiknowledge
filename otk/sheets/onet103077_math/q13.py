"""ข้อ 13 — At คง the lines จฉ and ปผ make alternate angles of 45°; นบ makes 30°, and 125° + 45° is not 180°. The answer is the option number.

``check`` computes the directions of the lines; n is the 30."""
PARAMS = {'n': 30}
ANSWER = 3
VARIANTS = [{'n': 45}]


def solve(n=30):
    return 3 if n != 45 else (2, 3, 4)


def check(n=30):
    # directions as angles below the line คง to the right
    low = {'jc': 45, 'nb': n, 'pp': 45}
    top = 180 - 125 - 45                                      # how much กข turns against คง
    ok = (top == 0, low['jc'] == low['nb'], low['jc'] == low['pp'], low['nb'] == low['pp'])
    good = tuple(k for k, w in enumerate(ok, 1) if w)
    return good[0] if len(good) == 1 else good

