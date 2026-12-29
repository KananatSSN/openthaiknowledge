"""ข้อ 77 — The sides add to 72 and differ by 18: 45 × 27 = 1215 m².

``check`` tries widths."""

PARAMS = {'wire': 144, 'gap': 18}
ANSWER = 1215
VARIANTS = [{'gap': 10}, {'wire': 100}, {'wire': 60, 'gap': 4}]


def solve(wire=144, gap=18):
    half = wire // 2
    return (half * half - gap * gap) / 4


def check(wire=144, gap=18):
    return next(w * (w + gap) for w in range(1, wire) if 2 * (w + w + gap) == wire)
