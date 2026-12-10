"""ข้อ 4 — turned upside down, a seven-segment display reads the digits in reverse order, each turned: it reads 20:20 when it really shows
02:02. From 20:20 to 02:02 is 5 h 42 min.

The answer is the minutes away (342). ``check`` tries every time of day."""

PARAMS = {'left': (20, 20), 'seen': (20, 20)}
ANSWER = 342
VARIANTS = [{'seen': (21, 50)}, {'seen': (12, 51)}, {'left': (18, 0)}]
NOTE = '342 minutes is 5 h 42 min.'


def solve(left=(20, 20), seen=(20, 20)):
    rot = {"0": "0", "1": "1", "2": "2", "5": "5", "6": "9", "8": "8", "9": "6"}
    s = f"{seen[0]:02d}{seen[1]:02d}"
    actual = "".join(rot[c] for c in reversed(s))
    h, m = int(actual[:2]), int(actual[2:])
    return (h * 60 + m - (left[0] * 60 + left[1])) % 1440


def check(left=(20, 20), seen=(20, 20)):
    rot = {"0": "0", "1": "1", "2": "2", "5": "5", "6": "9", "8": "8", "9": "6"}
    out = set()
    for t in range(1440):
        s = f"{t // 60:02d}{t % 60:02d}"
        if all(c in rot for c in s) and "".join(rot[c] for c in s[::-1]) == f"{seen[0]:02d}{seen[1]:02d}":
            out.add((t - (left[0] * 60 + left[1])) % 1440)
    return out.pop() if len(out) == 1 else tuple(sorted(out))
