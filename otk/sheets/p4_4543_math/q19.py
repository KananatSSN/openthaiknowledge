"""ข้อ 19 — March has the most diarrhoea cases (34), not the fewest, so statement 2 is false (option 2).

The chart is {disease: [January, February, March]}. The statements are: flu peaks in January; diarrhoea is lowest in March; flu equals hives in February; flu is higher in January than in March. The answer is the 1-based false statement. ``check`` sorts each disease's months instead."""

PARAMS = {'data': {'ไข้หวัด': [32, 16, 21], 'ลมพิษ': [20, 16, 13], 'ท้องเสีย': [15, 26, 34]}}
ANSWER = 2
VARIANTS = [{'data': {'ไข้หวัด': [32, 18, 21], 'ลมพิษ': [20, 16, 13], 'ท้องเสีย': [15, 26, 10]}}, {'data': {'ไข้หวัด': [32, 16, 21], 'ลมพิษ': [20, 16, 13], 'ท้องเสีย': [15, 6, 34]}}, {'data': {'ไข้หวัด': [32, 40, 21], 'ลมพิษ': [20, 40, 13], 'ท้องเสีย': [15, 26, 10]}}]


def solve(data={'ไข้หวัด': [32, 16, 21], 'ลมพิษ': [20, 16, 13], 'ท้องเสีย': [15, 26, 34]}):
    f, h, d = data["ไข้หวัด"], data["ลมพิษ"], data["ท้องเสีย"]
    claims = [f[0] == max(f), d[2] == min(d), f[1] == h[1], f[0] > f[2]]
    bad = [i + 1 for i, c in enumerate(claims) if not c]
    return bad[0] if len(bad) == 1 else None


def check(data={'ไข้หวัด': [32, 16, 21], 'ลมพิษ': [20, 16, 13], 'ท้องเสีย': [15, 26, 34]}):
    f, h, d = data["ไข้หวัด"], data["ลมพิษ"], data["ท้องเสีย"]
    claims = [sorted(range(3), key=lambda i: -f[i])[0] == 0 and f.count(max(f)) == 1,
              sorted(range(3), key=lambda i: d[i])[0] == 2 and d.count(min(d)) == 1,
              f[1] - h[1] == 0, f[0] - f[2] > 0]
    bad = [i + 1 for i, c in enumerate(claims) if not c]
    return bad[0] if len(bad) == 1 else None
