"""ข้อ 28 — Seven places with nine new digits each, one more, less the 0 in front.

``check`` crosses out digits of candidates; s is the number."""
PARAMS = {'s': '208975'}
ANSWER = 63
VARIANTS = [{'s': '20897'}]


def solve(s='208975'):
    return len({s[:k] + c + s[k:] for k in range(len(s) + 1) for c in '0123456789'} - {'0' + s})


def check(s='208975'):
    # numbers with the same start and the same end around one place
    count, seen = 0, set()
    m = int(s)
    for k in range(len(s) + 1):
        high, low = divmod(m, 10 ** k)
        for c in range(10):
            n = (high * 10 + c) * 10 ** k + low
            if n >= 10 ** len(s) and n not in seen:
                seen.add(n)
                count += 1
    return count

