"""ข้อ 27 — mixing adds channels (red + blue = purple), so the colour that makes #73AEFF white is (255 − 115, 255 − 174, 255 − 255) =
(140, 81, 0): a − b + c = 59.

The answer is a − b + c. ``check`` searches each channel for the value that reaches 255.
"""

PARAMS = {"hexcode": "73AEFF"}
ANSWER = 59
VARIANTS = [{"hexcode": "000000"}, {"hexcode": "93AEFF"}, {"hexcode": "1F80FF"}]
NOTE = "The colour's first digit is handwritten; read as 7 (#73AEFF), as the transcriber did."


def solve(hexcode="73AEFF"):
    a, b, c = (255 - int(hexcode[i:i + 2], 16) for i in (0, 2, 4))
    return a - b + c


def check(hexcode="73AEFF"):
    base = [int(hexcode[i:i + 2], 16) for i in (0, 2, 4)]
    comp = [next(x for x in range(256) if v + x == 255) for v in base]
    return comp[0] - comp[1] + comp[2]
