"""Idempotently write the POSN 2567 biology sheet record, knowledge units and digest.

Run from anywhere: ``python docs/for_admin/sheet_digestion_biology2567.py``. Add a
wave by adding rows to ITEMS once their solvers and generators exist. The private
digest is written only where the maintainers' bank is present.
"""

import json
from importlib import import_module
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = "biology/level/upper-secondary/posn-biology/posn1-67-biology.pdf"
SHA256 = "c23c53cfc6c037d8"
SHEET = "posn2567_biology"
TOTAL = 100
LEVEL = "โอลิมปิก (สอวน.)"

# number: (page, slug, title, topic, source paraphrase, figure reading, statement, steps, note)
ITEMS = {
    1: (2, "plant-and-animal-cells-dividing", "การแบ่งเซลล์พืชและเซลล์สัตว์", "การแบ่งเซลล์",
        "Which statement about two micrographs of dividing cells, one plant and one animal, is right.", "Two micrographs in anaphase: A with a wall, B with asters.",
        "เซลล์พืชมีผนังเซลล์และพลาสทิด แบ่งไซโทพลาซึมด้วย cell plate เซลล์สัตว์มีเซนโทรโซม และเยื่อหุ้มเซลล์คอดเข้าหากัน",
        ("ดูผนังเซลล์และเซนโทรโซม", "ดูระยะของโครโมโซมหรือนิวเคลียส"),
        "Recast on four original drawings."),
    2: (2, "organelles-of-a-growing-seedling", "ออร์แกเนลล์ในต้นกล้า", "โครงสร้างของเซลล์",
        "Which statement about maize grown a week in the dark and then in light is wrong.", "",
        "เมล็ดที่กำลังงอกมี glyoxysome ใบที่โตในที่มืดมี etioplast เมื่อได้รับแสงจึงเปลี่ยนเป็นคลอโรพลาสต์ที่มีกรานา",
        ("นับเยื่อหุ้มออร์แกเนลล์", "ดูโครงสร้างภายใน", "จับคู่กับระยะของต้นกล้า"),
        "Recast on four original drawings."),
    3: (2, "what-happens-in-glycolysis", "ปฏิกิริยาในไกลโคลิซิส", "การหายใจระดับเซลล์",
        "Which kind of reaction does not occur in glycolysis.", "",
        "ไกลโคลิซิสใช้ ATP 2 โมเลกุล สร้าง ATP 4 โมเลกุลและ NADH ได้ไพรูเวต 3 คาร์บอน ยังไม่มีการปล่อยคาร์บอนไดออกไซด์",
        ("นับคาร์บอนของสารแต่ละขั้น", "ดู ATP NADH และคาร์บอนไดออกไซด์"),
        "Recast on an original pathway."),
    4: (2, "carbon-counts-in-the-krebs-cycle", "สารตัวกลางใน Krebs cycle", "การหายใจระดับเซลล์",
        "Which Krebs cycle intermediate has five carbon atoms.", "",
        "citrate มี 6 คาร์บอน α-ketoglutarate มี 5 คาร์บอน succinate และ oxaloacetate มี 4 คาร์บอน",
        ("นับอะตอมคาร์บอนทั้งหมด", "ดูหมู่คีโตและหมู่คาร์บอกซิล"),
        "Recast on four original molecular models."),
    5: (3, "net-atp-from-one-glucose", "ATP สุทธิจากกลูโคส", "การหายใจระดับเซลล์",
        "How many ATP are gained from one glucose by glycolysis and alcohol fermentation.", "",
        "การหมักได้ ATP สุทธิ 2 โมเลกุลต่อกลูโคส เพราะไกลโคลิซิสใช้ 2 และสร้าง 4 ส่วนการหายใจแบบใช้ออกซิเจนได้ราว 30 ถึง 32",
        ("นับ ATP ที่ใช้", "นับ ATP ที่สร้าง", "ลบกัน แล้วดูผลิตภัณฑ์"),
        "The aerobic panel uses 30 net, the lower of the two usual textbook values."),
    6: (3, "amino-acids-as-fuel", "การเปลี่ยนแปลงของกรดแอมิโน", "การหายใจระดับเซลล์",
        "What is done first to an amino acid before it is used in cell respiration.", "",
        "กรดแอมิโนต้องถูกตัดหมู่แอมิโนออกก่อน จากนั้นโครงคาร์บอนจึงเข้าสู่ไกลโคลิซิสหรือ Krebs cycle",
        ("หาหมู่ที่หายไปหรือเพิ่มมา", "ตั้งชื่อปฏิกิริยาตามโมเลกุลที่หลุดออก"),
        "Recast on an original diagram."),
    7: (3, "chromatids-in-a-bivalent", "โครโมโซมในการแบ่งเซลล์แต่ละระยะ", "การแบ่งเซลล์แบบไมโอซิส",
        "Which statement about a micrograph of prophase I is wrong.", "Micrograph of paired chromosomes in prophase I.",
        "เมื่อโครโมโซมคู่เหมือนเข้าคู่กัน แต่ละคู่มี 4 โครมาทิด ไมโอซิส II มีโครโมโซมครึ่งชุดที่ยังมี 2 โครมาทิด",
        ("นับโครงสร้างในเซลล์", "นับโครมาทิดต่อโครงสร้าง", "เทียบกับจำนวน 2n"),
        "Recast on four original cells with 2n = 6."),
    8: (3, "bonds-that-fold-a-protein", "พันธะที่รักษารูปร่างของโปรตีน", "สารอินทรีย์ในสิ่งมีชีวิต",
        "Which bond matters least in folding a protein into its three-dimensional shape.", "",
        "โปรตีนม้วนพับด้วยพันธะไฮโดรเจน พันธะไดซัลไฟด์ และแรงระหว่างหมู่ที่ไม่ชอบน้ำ พันธะเอสเทอร์พบในไขมัน",
        ("หาสายพอลิเพปไทด์ในภาพ", "ดูอะตอมที่เชื่อมระหว่างสาย"),
        "Recast on four original drawings."),
    9: (3, "polysaccharides-of-walls-and-stores", "พอลิแซ็กคาไรด์ในพืชและสัตว์", "สารอินทรีย์ในสิ่งมีชีวิต",
        "Which structure is the main material of the wall around a cell holding amyloplasts.", "Scanning electron micrograph with A on a grain and B on the wall; four sugar chains.",
        "เซลลูโลสเป็นสายตรงที่กลูโคสพลิกสลับด้าน แป้งมีกลูโคสหันด้านเดียวกัน amylopectin มีกิ่ง ไคทินมีหมู่ N-acetyl",
        ("ดูทิศของหมู่ข้าง", "ดูกิ่งและหมู่ที่มีไนโตรเจน"),
        "Recast on four original chains."),
    10: (4, "which-way-across-the-membrane", "รูปแบบการลำเลียงผ่านเยื่อหุ้มเซลล์", "การลำเลียงสารผ่านเซลล์",
        "Which two of four statements about crossing the cell membrane are right.", "",
        "สารที่ละลายในลิพิดแพร่ผ่านได้เอง ไอออนแพร่ผ่านโปรตีน การลำเลียงทวนความเข้มข้นต้องใช้ ATP หรือเกรเดียนต์ของสารอื่น",
        ("ดูว่าผ่านโปรตีนหรือชั้นลิพิด", "เทียบความเข้มข้นสองด้าน", "หาแหล่งพลังงาน"),
        "Recast on four original drawings."),
}


def _write(path, data, indent=2):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=indent) + "\n", encoding="utf-8")


def _state():
    done = len(ITEMS)
    return (f"{'COMPLETE' if done == TOTAL else 'PARTIAL'} {done}/{TOTAL}: questions {', '.join(map(str, sorted(ITEMS)))} have independent "
            "solvers, generators and knowledge claims" + ("" if done == TOTAL else "; the other questions are pending")
            + ". The text layer is readable; figures and tables are read from rendered pages.")


def main():
    items, digest = [], []
    for number, (page, slug, title, topic, source, figure, statement, steps, note) in sorted(ITEMS.items()):
        key = f"biology.posn2567_q{number:02d}"
        answer = str(import_module(f"otk.sheets.{SHEET}.q{number:02d}").ANSWER)
        paraphrase = f"Question {number}, p{page}: {source}"
        items.append({
            "number": number, "solver": f"q{number:02d}", "title": title, "source": paraphrase,
            "page": page, "figure": figure, "figure_asset": "", "topic": topic, "answer": answer,
            "generator": key, "note": note})
        digest.append({
            "number": number, "stem": paraphrase, "choices": {}, "tag": "", "pages": [page],
            "figure": bool(figure), "answer": answer, "solution": "", "section": ""})
        _write(ROOT / f"otk/knowledge/biology/{slug}.json", {
            "subject": "ชีวะ", "topic": topic, "level": LEVEL,
            "units": [{
                "id": f"biology.{slug.replace('-', '_')}.procedure", "kind": "procedure",
                "title": title, "statement": statement, "steps": list(steps),
                "sources": [{"sheet": SOURCE, "item": number}], "covered_by": [key],
                "note": note}]})
    _write(ROOT / f"otk/sheets/{SHEET}/sheet.json", {
        "sheet_id": SHEET, "title": "ข้อสอบคัดเลือกค่าย 1 สอวน. ชีววิทยา ปี 2567",
        "source_pdf": f"openthaiknowledge-bank/{SOURCE}", "subject": "ชีวะ", "level": LEVEL,
        "note": _state(), "items": items}, indent=1)
    bank = ROOT / "openthaiknowledge-bank"
    if bank.is_dir():
        _write(bank / "_digest" / Path(SOURCE).with_suffix(".json"), {
            "source": SOURCE, "sha256": SHA256, "layout": "numbered",
            "note": _state() + " Paraphrases only; original wording is not reproduced.",
            "items": digest}, indent=1)
        lines = [f"# {Path(SOURCE).stem}", "",
                 f"Source: `openthaiknowledge-bank/{SOURCE}` · {len(digest)} questions · "
                 "paraphrased from the text layer and rendered pages", ""]
        for item in digest:
            lines += [f"## {item['number']}", ""]
            if item["figure"]:
                lines += [f"*(figure on p.{item['pages'][0]})*", ""]
            lines += [item["stem"], "", f"**ตอบ** {item['answer']}", ""]
        target = bank / "_digest" / Path(SOURCE).with_suffix(".md")
        target.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
