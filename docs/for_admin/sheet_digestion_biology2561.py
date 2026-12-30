"""Idempotently write the POSN 2561 biology sheet record, knowledge units and digest.

Run from anywhere: ``python docs/for_admin/sheet_digestion_biology2561.py``. Add a
wave by adding rows to ITEMS once their solvers and generators exist. The private
digest is written only where the maintainers' bank is present.
"""

import json
from importlib import import_module
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = "biology/level/upper-secondary/posn-biology/posn1-61-biology.pdf"
SHA256 = "5ce57ba471b068d9"
SHEET = "posn2561_biology"
TOTAL = 100
LEVEL = "โอลิมปิก (สอวน.)"

# number: (page, slug, title, topic, source paraphrase, figure reading, statement, steps, note)
ITEMS = {
    1: (1, "hairs-that-wave-stand-on-tubules", "เซลล์ที่มีซิเลีย", "โครงสร้างของเซลล์",
        "Which claim about an electron micrograph of a ciliated cell is right.", "Electron micrograph: mitochondria, a tight junction, the cell membrane and long projections marked A.",
        "ซิเลียมีไมโครทูบูลเป็นแกนจึงโบกพัดได้ ส่วนไมโครวิลไลมีแอกทินค้ำและโบกพัดเองไม่ได้",
        ("หาส่วนที่ยื่นจากผิวเซลล์", "ดูว่ามีแกนยาวหรือไม่", "บอกชนิดของเส้นใย"),
        "Cilia are drawn with three lines; a real one has nine outer pairs and two central tubules."),
    2: (1, "which-events-need-the-golgi-body", "เหตุการณ์ในเซลล์กับออร์แกเนลล์", "โครงสร้างของเซลล์",
        "Which of four activities involve the Golgi apparatus.", "",
        "กอลจิบอดีบรรจุเอนไซม์ลงในไลโซโซม และบรรจุโปรตีนที่จะส่งออกนอกเซลล์ ส่วนการถอดรหัสเกิดในนิวเคลียส",
        ("ดูว่าเกิดที่ใด", "ดูทิศการเคลื่อนที่", "จับคู่กับออร์แกเนลล์"),
        "Proteins for export are made on the rough ER and pass through the Golgi body."),
    3: (2, "four-fuels-join-one-road", "สารอาหารกับการหายใจระดับเซลล์", "การหายใจระดับเซลล์",
        "Which claim about cell respiration is right.", "",
        "กลูโคส กลีเซอรอล กรดไขมัน และกรดอะมิโน เข้าสู่การหายใจระดับเซลล์ได้ แต่เข้าคนละจุด",
        ("นับคาร์บอนและดูไนโตรเจน", "ตามลูกศร", "บอกจุดที่เข้าร่วม"),
        "Different amino acids enter at different places; the plate shows one of them. Isolated inner membranes can still make ATP if protons are supplied."),
    4: (2, "four-carbons-and-nadh-means-krebs", "ปฏิกิริยาในไซโทซอลและไมโทคอนเดรีย", "การหายใจระดับเซลล์",
        "Which reaction takes place in mitochondria.", "",
        "มาเลตเปลี่ยนเป็นออกซาโลแอซีเตตพร้อมสร้าง NADH ในเมทริกซ์ของไมโทคอนเดรีย ส่วนปฏิกิริยาที่สารมีหมู่ฟอสเฟตเป็นขั้นของไกลโคลิซิสในไซโทซอล",
        ("นับคาร์บอน", "ดูหมู่ฟอสเฟต", "ดูสารช่วยที่ใช้และได้"),
        "A form of the malate enzyme also works in the cytosol; the paper means the Krebs cycle."),
    5: (2, "no-oxygen-shuts-the-mitochondrion-door", "เซลล์ที่ขาดออกซิเจน", "การหายใจระดับเซลล์",
        "Which reaction is least likely when a cell has no oxygen.", "",
        "เมื่อขาดออกซิเจน NADH ในไมโทคอนเดรียสะสมจนไพรูเวตไม่ถูกเปลี่ยนเป็นแอซีทิลโคเอ แต่ไกลโคลิซิสยังเดินได้เพราะการสร้างแลกเตตคืน NAD+",
        ("แยกไซโทซอลกับไมโทคอนเดรีย", "ดูว่าใครคืน NAD+", "หาขั้นที่หยุด"),
        "The first arrow stands for five enzyme steps that use two ATP."),
    6: (2, "protons-must-pile-up-outside-the-matrix", "ความต่างของ pH กับการสร้าง ATP", "การหายใจระดับเซลล์",
        "Reading a table of pH on both sides of the inner membrane in three solutions.", "A table: X 7 and 5, Y 7 and 7, Z 5 and 7 for the intermembrane space and the matrix.",
        "ไมโทคอนเดรียสร้าง ATP ได้เมื่อช่องระหว่างเยื่อหุ้มเป็นกรดกว่าเมทริกซ์ โปรตอนจึงไหลกลับผ่าน ATP synthase",
        ("เทียบ pH สองด้าน", "บอกทิศที่โปรตอนไหล", "ดูว่าเอนไซม์เปิดอยู่หรือไม่"),
        "Dot counts show which side is more acid, not a true hundredfold ratio."),
    7: (3, "count-the-cells-then-look-for-pairs", "ไมโอซิสในการสร้างไมโครสปอร์", "การแบ่งเซลล์",
        "Which row describes three micrographs of microspore formation correctly.", "Three micrographs: A two cells each with lined-up chromosomes, B one cell with one line of chromosomes, C one cell with sets moving apart.",
        "เมทาเฟส I มีคู่ฮอมอโลกัสเรียงกลางเซลล์เดียว เมทาเฟส II มีสองเซลล์และโครโมโซมเรียงเดี่ยว ซึ่งเป็นระยะที่โอโอไซต์ของคนหยุดรอสเปิร์ม",
        ("นับเซลล์", "ดูว่าเรียงเป็นคู่หรือเดี่ยว", "ตั้งชื่อระยะ"),
        "Picture C is read as anaphase from its separated rows; the micrograph is not sharp."),
    8: (3, "dna-halves-when-the-cell-splits", "ปริมาณ DNA ในวัฏจักรเซลล์", "การแบ่งเซลล์",
        "Order of DNA amount in a cell at four drawn stages of mitosis.", "Four drawings: chromosomes scattered, lined up, moving apart, and two cells being formed.",
        "ปริมาณ DNA ต่อเซลล์เพิ่มเป็นสองเท่าในระยะ S คงที่จนถึงแอนาเฟส และลดลงครึ่งหนึ่งเมื่อแบ่งไซโทพลาซึม",
        ("หาช่วงที่เส้นชันขึ้น", "หาช่วงที่เส้นคงที่", "หาจุดที่เส้นตก"),
        "In the last drawing the two cells are counted separately, as the paper intends."),
    9: (4, "fat-is-built-but-not-a-chain", "หน่วยย่อยของสารชีวโมเลกุล", "สารชีวโมเลกุล",
        "Which pairing of a biomolecule with its monomer is wrong.", "",
        "อะไมโลส โปรตีน และ RNA เป็นพอลิเมอร์ของกลูโคส กรดอะมิโน และนิวคลีโอไทด์ แต่ลิพิดไม่ใช่พอลิเมอร์",
        ("หาหน่วยที่ซ้ำกัน", "ดูว่าต่อเป็นสายหรือไม่", "บอกชื่อหน่วยย่อย"),
        "Fat is one glycerol with three fatty acids; many lipids hold no fatty acid at all."),
    10: (4, "long-chains-take-longer-to-digest", "เครื่องดื่มโปรตีนกับการย่อย", "สารชีวโมเลกุล",
        "How a drink of peptones and peptides compares with soy milk.", "",
        "เพปโทนและโปรตีนนมถั่วเหลืองย่อยแล้วได้กรดอะมิโนเหมือนกัน แต่โปรตีนสายยาวใช้เวลาย่อยนานกว่า",
        ("ดูชนิดของหน่วยย่อย", "ดูความยาวของสาย", "เทียบเวลาที่ใช้ย่อย"),
        "Peptides of two or three amino acids can enter gut cells whole; real soy milk also holds fat and sugar."),
}


def _write(path, data, indent=2):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=indent) + "\n", encoding="utf-8")


def _state():
    done = len(ITEMS)
    return (f"{'COMPLETE' if done == TOTAL else 'PARTIAL'} {done}/{TOTAL}: questions {', '.join(map(str, sorted(ITEMS)))} have independent "
            "solvers, generators and knowledge claims" + ("" if done == TOTAL else "; the other questions are pending")
            + ". The text layer drops some letters; every question is read from rendered pages.")


def main():
    items, digest = [], []
    for number, (page, slug, title, topic, source, figure, statement, steps, note) in sorted(ITEMS.items()):
        key = f"biology.posn2561_q{number:02d}"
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
        "sheet_id": SHEET, "title": "ข้อสอบคัดเลือกค่าย 1 สอวน. ชีววิทยา ปี 2561",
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
                 "paraphrased from rendered pages", ""]
        for item in digest:
            lines += [f"## {item['number']}", ""]
            if item["figure"]:
                lines += [f"*(figure on p.{item['pages'][0]})*", ""]
            lines += [item["stem"], "", f"**ตอบ** {item['answer']}", ""]
        target = bank / "_digest" / Path(SOURCE).with_suffix(".md")
        target.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
