"""ข้อ 19 — the straw is 20 cm = 200 mm; only the 310-mm scissors are longer (option 1).

Each option is (item, length in millimetres). The answer is the item longer than the straw. ``check`` compares in centimetres."""

PARAMS = {'straw_cm': 20, 'opts': [('กรรไกร', 310), ('ยางลบ', 190), ('ดินสอ', 150), ('มีด', 200)]}
ANSWER = "กรรไกร"
VARIANTS = [{'straw_cm': 25}, {'opts': [('กรรไกร', 180), ('ยางลบ', 190), ('ดินสอ', 150), ('มีด', 250)]}, {'straw_cm': 15, 'opts': [('กรรไกร', 140), ('ยางลบ', 120), ('ดินสอ', 175), ('มีด', 150)]}]


def solve(straw_cm=20, opts=[('กรรไกร', 310), ('ยางลบ', 190), ('ดินสอ', 150), ('มีด', 200)]):
    hits = [name for name, mm in opts if mm > 10 * straw_cm]
    return hits[0] if len(hits) == 1 else None


def check(straw_cm=20, opts=[('กรรไกร', 310), ('ยางลบ', 190), ('ดินสอ', 150), ('มีด', 200)]):
    hits = [name for name, mm in opts if mm / 10 > straw_cm]
    return hits[0] if len(hits) == 1 else None
