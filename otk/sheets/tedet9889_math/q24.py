"""ข้อ 24 — Backwards: (63, 45, 24) from (39, 21, 72) from (18, 63, 51) from (54, 45, 33).

``check`` plays the game from every start; f is the final position."""
PARAMS = {'f': (63, 45, 24)}
ANSWER = 54
VARIANTS = [{'f': (126, 90, 48)}]


def solve(f=(63, 45, 24)):
    s = list(f)
    for _ in range(3):
        k = s.index(min(s))                  # the giver keeps one third and has the least afterwards
        t = s[k]
        s = [x - t for x in s]
        s[k] = 3 * t
    return max(s)


def check(f=(63, 45, 24)):
    whole, out = sum(f), set()
    for a in range(1, whole):
        for b in range(1, min(a, whole - a) + 1):
            s = [a, b, whole - a - b]
            if not 0 <= s[2] <= b:
                continue
            for _ in range(3):
                s.sort()
                if s[2] % 3 or s[2] == s[1]:
                    break
                t = s[2] // 3
                s = [s[0] + t, s[1] + t, t]
            else:
                if sorted(s) == sorted(f):
                    out.add(a)
    return out.pop() if len(out) == 1 else None

