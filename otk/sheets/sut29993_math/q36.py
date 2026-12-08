"""ข้อ 36 — (7C9.99)₁₆ เป็นฐานสิบ และ (123.25)₁₀ เป็นฐานสอง: 1993.59765625 and 1111011.01.

``solve`` expands digits by place value and converts by repeated division and doubling; ``check`` uses
``float.fromhex`` and ``int``/``bin`` on a scaled integer.
"""

PARAMS = {"hexa": "7C9.99", "dec": 123.25}
ANSWER = (1993.59765625, "1111011.01")
VARIANTS = [{"hexa": "A.8"}, {"dec": 10.625}, {"hexa": "FF.F", "dec": 5.5}]
DIGITS = "0123456789ABCDEF"


def solve(hexa="7C9.99", dec=123.25):
    whole, frac = hexa.split(".")
    value = 0.0
    for d in whole:
        value = value * 16 + DIGITS.index(d)
    for k, d in enumerate(frac, start=1):
        value += DIGITS.index(d) / 16 ** k
    n, part = int(dec), dec - int(dec)
    bits = ""
    while n:
        bits = str(n % 2) + bits
        n //= 2
    fbits = ""
    while part and len(fbits) < 30:
        part *= 2
        fbits += str(int(part))
        part -= int(part)
    return (value, (bits or "0") + ("." + fbits if fbits else ""))


def check(hexa="7C9.99", dec=123.25):
    value = float.fromhex("0x" + hexa)
    scale = 0
    while dec * 2 ** scale != int(dec * 2 ** scale):
        scale += 1
    raw = bin(int(dec * 2 ** scale))[2:].rjust(scale + 1, "0")
    text = raw[: len(raw) - scale] + ("." + raw[len(raw) - scale:] if scale else "")
    return (value, text)
