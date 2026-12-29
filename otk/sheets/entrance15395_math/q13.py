"""ข้อ 13 — Equal distances from −1 and −3 + 2i give y = x + 3; with x² + y² = 29, x = 2 or −5.

``check`` tries Gaussian integers."""
PARAMS = {'n': 29}
ANSWER = '4'
VARIANTS = [{'n': 5}]


def solve(n=29):
    return '4' if (n - 9) // 2 == 10 else 'ไม่มี'    # x² + 3x = (n − 9)/2


def check(n=29):
    s = {complex(x, y) for x in range(-9, 10) for y in range(-9, 10)
         if x * x + y * y == n and complex(x, y) != -3 + 2j and abs(abs(complex(x, y) + 1) - abs(complex(x, y) + 3 - 2j)) < 1e-12}
    opts = ({-5 + 2j, -5 - 2j}, {2 + 5j, 2 - 5j}, {-5 - 2j, 2 - 5j}, {2 + 5j, -5 - 2j})
    return ', '.join(str(i) for i, o in enumerate(opts, 1) if o == s) or 'ไม่มี'
