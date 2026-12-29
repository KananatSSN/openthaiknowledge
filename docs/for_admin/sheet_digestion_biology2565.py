"""Idempotently write the POSN 2565 biology sheet record, knowledge units and digest.

Run from anywhere: ``python docs/for_admin/sheet_digestion_biology2565.py``. Add a
wave by adding rows to ITEMS once their solvers and generators exist. The private
digest is written only where the maintainers' bank is present.
"""

import json
from importlib import import_module
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = "biology/level/upper-secondary/posn-biology/posn1-65-biology.pdf"
SHA256 = "4fe25ed0db1cd934"
SHEET = "posn2565_biology"
TOTAL = 100
LEVEL = "โอลิมปิก (สอวน.)"

# number: (page, slug, title, topic, source paraphrase, figure reading, statement, steps, note)
ITEMS = {
    1: (1, "four-duties-of-the-cell-surface", "หน้าที่ของเยื่อหุ้มเซลล์", "โครงสร้างของเซลล์",
        "Which of five listed jobs belong to the cell membrane.", "",
        "เยื่อหุ้มเซลล์แสดงขอบเขตของเซลล์ ควบคุมสารเข้าออก รับสัญญาณ และเชื่อมกับเซลล์ข้างเคียง ส่วนการแบ่งห้องภายในเซลล์เป็นหน้าที่ของเยื่อหุ้มออร์แกเนลล์",
        ("ดูว่าสารผ่านหรือไม่", "หาตัวรับหรือช่อง", "นับจำนวนเยื่อหุ้ม"),
        "Item d is also a job of the membrane, but no option lists a, c, d and e together."),
    2: (1, "molecules-that-build-the-cell-surface", "โมเลกุลในเยื่อหุ้มเซลล์", "โครงสร้างของเซลล์",
        "Which membrane molecule receives signals from outside.", "",
        "ไกลโคโปรตีนเป็นโปรตีนที่มีสายน้ำตาล หลายชนิดเป็นตัวรับสัญญาณ ฟอสโฟลิพิดเรียงเป็นสองชั้น คอเลสเทอรอลแทรกระหว่างหาง และโปรตีนช่องให้ไอออนผ่าน",
        ("หาชั้นไขมัน", "หาโปรตีน", "ดูว่ามีสายน้ำตาลหรือช่อง"),
        "Schematic; molecules are not to scale."),
    3: (1, "why-yeast-makes-ethanol", "การหมักแอลกอฮอล์ของยีสต์", "การหายใจระดับเซลล์",
        "Why yeast cells turn pyruvate into alcohol.", "",
        "เมื่อไม่มีออกซิเจน ยีสต์เปลี่ยนไพรูเวตเป็นเอทานอล เพื่อเปลี่ยน NADH กลับเป็น NAD⁺ ให้ไกลโคลิซิสดำเนินต่อได้",
        ("หาไกลโคลิซิส", "หาจุดที่เสียคาร์บอนไดออกไซด์", "ตาม NADH กลับเป็น NAD⁺"),
        "Recast on one original map."),
    4: (1, "muscle-molecules-with-and-without-oxygen", "สารในกล้ามเนื้อเมื่อมีและขาดออกซิเจน", "การหายใจระดับเซลล์",
        "Which molecules appear in muscle respiration with and without enough oxygen.", "",
        "กลูโคสและ NADH พบทั้งเมื่อมีและขาดออกซิเจน คาร์บอนไดออกไซด์เกิดเมื่อมีออกซิเจน กรดแลกติกสะสมเมื่อขาดออกซิเจน กล้ามเนื้อไม่สร้างเอทานอล",
        ("แยกสองสภาวะ", "ดูว่าเกิดในไกลโคลิซิสหรือไม่", "ดูผลของการหมักในกล้ามเนื้อ"),
        "A resting muscle makes a little lactate as well; the plate shows what builds up."),
    5: (1, "how-cytosol-nadh-reaches-the-mitochondrion", "การผ่านเยื่อหุ้มไมโทคอนเดรีย", "การหายใจระดับเซลล์",
        "What a cell does with cytosol NADH that cannot enter the matrix.", "",
        "NADH ในไซโทซอลผ่านเยื่อหุ้มชั้นในของไมโทคอนเดรียไม่ได้ จึงส่งอิเล็กตรอนให้สารตัวกลางนำเข้าไปแทน",
        ("หาด้านในของไมโทคอนเดรีย", "ดูสิ่งที่ผ่านเยื่อหุ้ม", "แยกโมเลกุลจากอิเล็กตรอน"),
        "The shuttle is drawn as one carrier; real shuttles use several proteins."),
    6: (1, "acetyl-coa-from-fat-and-sugar", "acetyl CoA จากไขมันและน้ำตาล", "การหายใจระดับเซลล์",
        "Why fat gives more energy than the same weight of carbohydrate.", "",
        "กรดไขมันถูกตัดทีละ 2 คาร์บอนเป็น acetyl CoA จึงได้มากกว่ากลูโคส ซึ่งให้เพียง 2 โมเลกุล",
        ("นับคาร์บอน", "แยกน้ำตาลจากกรดไขมัน", "หารด้วย 2"),
        "Fat is also more reduced than sugar, which adds to its energy."),
    7: (2, "colchicine-stops-the-spindle", "ผลของ colchicine ต่อการแบ่งเซลล์", "การแบ่งเซลล์",
        "Two like cells started mitosis together, one in colchicine; which statement is right.", "A cell with chromosomes lined up on a spindle, and a cell with scattered chromosomes and no spindle.",
        "colchicine ยับยั้งการสร้างเส้นใยสปินเดิล โครมาทิดจึงไม่ถูกแยก แต่ละโครโมโซมยังมี 2 โครมาทิด และเซลล์ไม่แบ่งไซโทพลาซึม",
        ("หาเส้นใยสปินเดิล", "นับโครมาทิดต่อโครโมโซม", "นับเซลล์"),
        "Option ง follows the cell while the drug is present."),
    8: (2, "telling-the-big-molecules-apart", "ประเภทของสารชีวโมเลกุล", "สารอินทรีย์ในสิ่งมีชีวิต",
        "Which class of biomolecule a drawn helix belongs to.", "A single coiled chain with repeating carbon and nitrogen, side groups marked R and dotted hydrogen bonds.",
        "เกลียวแอลฟาเป็นสายพอลิเพปไทด์สายเดียวที่ขดและยึดด้วยพันธะไฮโดรเจน ส่วนกรดนิวคลีอิกเป็นเกลียวคู่ที่มีคู่เบสอยู่ตรงกลาง",
        ("นับจำนวนสาย", "ดูหน่วยย่อย", "ดูพันธะระหว่างสาย"),
        "The plate is a new drawing, not a copy of the paper's helix."),
    9: (2, "the-sugar-chain-a-banana-peel-lacks", "แหล่งที่พบพอลิแซ็กคาไรด์", "สารอินทรีย์ในสิ่งมีชีวิต",
        "Which carbohydrate is not found in a banana peel.", "",
        "เปลือกกล้วยมีเพกทิน เซลลูโลส และแป้ง แต่ไม่มีไคทิน ซึ่งพบในโครงร่างภายนอกของสัตว์ขาปล้องและผนังเซลล์ของฟังไจ",
        ("ระบุแหล่ง", "แยกพืชกับสัตว์", "จับคู่กับชนิดของสาร"),
        "Recast on four original drawings."),
    10: (2, "who-supplies-the-membranes-pumps", "การลำเลียงสารผ่านเยื่อหุ้มเซลล์", "การลำเลียงสารผ่านเซลล์",
        "Which statement about transport across the cell membrane is right.", "",
        "กอลจิบอดีส่งโปรตีนลำเลียงไปยังเยื่อหุ้มเซลล์ วิตามินดีละลายในไขมันจึงแพร่ผ่านได้ น้ำผ่านโปรตีนช่องได้เร็ว และ facilitated diffusion ไม่ใช้พลังงาน",
        ("ระบุสาร", "ดูทางผ่าน", "ดูว่าใช้พลังงานหรือไม่"),
        "Option ค is reached by ruling out the other three; the Golgi body supplies the pumps but does not itself do active transport."),
}


def _write(path, data, indent=2):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=indent) + "\n", encoding="utf-8")


def _state():
    done = len(ITEMS)
    return (f"{'COMPLETE' if done == TOTAL else 'PARTIAL'} {done}/{TOTAL}: questions {', '.join(map(str, sorted(ITEMS)))} have independent "
            "solvers, generators and knowledge claims" + ("" if done == TOTAL else "; the other questions are pending")
            + ". The file is a scan without a text layer; every question is read from rendered pages.")


def main():
    items, digest = [], []
    for number, (page, slug, title, topic, source, figure, statement, steps, note) in sorted(ITEMS.items()):
        key = f"biology.posn2565_q{number:02d}"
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
        "sheet_id": SHEET, "title": "ข้อสอบคัดเลือกค่าย 1 สอวน. ชีววิทยา ปี 2565",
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
