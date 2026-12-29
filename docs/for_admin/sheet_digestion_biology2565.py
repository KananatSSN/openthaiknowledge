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
    11: (2, "black-in-males-yellow-in-females", "ลักษณะที่เพศมีผลต่อการแสดงออก", "การถ่ายทอดลักษณะทางพันธุกรรม",
        "How body colour of a fly is inherited, from two reciprocal crosses with counts.", "",
        "ถ้าผลของการผสมสลับพ่อแม่เหมือนกัน แต่อัตราส่วนในสองเพศกลับกัน (3:1 กับ 1:3) ยีนอยู่บนออโตโซม และเพศมีอิทธิพลต่อการแสดงออก",
        ("แยกตามเพศ", "หาอัตราส่วน", "เทียบสองเพศ"),
        "The question continues on page 3."),
    12: (3, "testcross-ratio-of-linked-genes", "การผสมทดสอบกับยีนที่อยู่บนโครโมโซมเดียวกัน", "การถ่ายทอดลักษณะทางพันธุกรรม",
        "Which cross and ratio shows two genes on the same chromosome.", "",
        "การผสมทดสอบของยีนที่แยกอิสระให้ลูก 1:1:1:1 ถ้ายีนอยู่บนโครโมโซมเดียวกัน ลูกแบบเดิมจะมากกว่าแบบที่เกิดจากครอสซิงโอเวอร์ เช่น 4:1:1:4",
        ("หาแท่งที่สูง", "จับคู่แอลลีลเดิม", "ดูลูกแบบใหม่"),
        "The ratio in ข does not come from any simple cross of two double heterozygotes."),
    13: (3, "dominant-short-legs-on-the-x", "ยีนเด่นบนโครโมโซม X ของแมลงหวี่", "การถ่ายทอดลักษณะทางพันธุกรรม",
        "Which conclusion fits two reciprocal crosses of short-legged and long-legged flies.", "A table of parents and first-generation counts for two crosses.",
        "พ่อที่มีแอลลีลเด่นบน X ให้ลูกสาวแสดงลักษณะทั้งหมด แต่ลูกชายไม่แสดง ผลต่างกันเมื่อสลับพ่อแม่จึงชี้ว่ายีนอยู่บนโครโมโซม X",
        ("หาแอลลีลของแม่", "หาแอลลีลบน X ของพ่อ", "แยกลูกตามเพศ"),
        "The 3:1 in ง counts both sexes together: all daughters and half the sons."),
    14: (3, "feathers-only-cocks-can-show", "ลักษณะที่แสดงออกเฉพาะเพศ", "การถ่ายทอดลักษณะทางพันธุกรรม",
        "What the offspring of two heterozygous short-feathered chickens say about long feathers.", "",
        "ลักษณะที่แสดงเฉพาะเพศ (sex-limited) พบในเพศเดียวเท่านั้น แม้อีกเพศมีจีโนไทป์เดียวกัน ส่วน sex-influenced พบได้ทั้งสองเพศ แต่เฮเทอโรไซโกตแสดงต่างกัน",
        ("หาจีโนไทป์เดียวกัน", "เทียบสองเพศ", "ดู Hh และ hh"),
        "Option ง is not tested by the counts alone, but a gene on a sex chromosome would not give 12:4 and 16:0."),
    15: (3, "from-food-test-to-enzyme", "การทดสอบสารอาหาร", "สารอินทรีย์ในสิ่งมีชีวิต",
        "What is true of a food that turns iodine blue but fails the biuret and paper tests.", "",
        "อาหารที่ทำให้ไอโอดีนเป็นสีน้ำเงินคือแป้ง ซึ่งย่อยด้วยอะไมเลสจากน้ำลายและตับอ่อน",
        ("อ่านสีไอโอดีน", "อ่านสีไบยูเร็ต", "ดูรอยบนกระดาษ"),
        "Colours are model colours."),
    16: (4, "where-cane-sugar-is-split", "แหล่งของเอนไซม์ย่อยอาหาร", "ระบบย่อยอาหาร",
        "What happens to the sugar when fresh cane juice is drunk.", "",
        "ซูโครสในน้ำอ้อยถูกย่อยเป็นกลูโคสและฟรักโทส ด้วยเอนไซม์ซูเครสที่ผนังลำไส้เล็ก ปากและตับอ่อนมีเอนไซม์ย่อยแป้ง",
        ("ระบุอวัยวะ", "ดูสารตั้งต้น", "ดูหน่วยที่ได้"),
        "The pancreas also sends enzymes for protein and fat; only starch is drawn."),
    17: (4, "digestion-is-hydrolysis", "ปฏิกิริยาในการย่อยอาหาร", "ระบบย่อยอาหาร",
        "Which statement about chemical digestion is right.", "",
        "การย่อยอาหารทางเคมีเป็นไฮโดรลิซิส คือใช้น้ำสลายพันธะ เอนไซม์ช่วยลดพลังงานกระตุ้นของปฏิกิริยา",
        ("หาโมเลกุลน้ำ", "ดูทิศของลูกศร", "ดูพันธะก่อนและหลัง"),
        "Combustion is also a redox reaction; the last case asks for the picture that shows the electrons."),
    18: (4, "acid-in-the-brain-fluid-speeds-breathing", "การควบคุมการหายใจ", "ระบบหายใจ",
        "What raises the breathing rate during exercise.", "",
        "CO₂ ที่เพิ่มขึ้นทำให้น้ำเลี้ยงสมองและไขสันหลังเป็นกรดมากขึ้น ตัวรับที่เมดัลลาออบลองกาตาจึงกระตุ้นให้หายใจเร็วขึ้น",
        ("หาก้านสมอง", "แยกพอนส์กับเมดัลลา", "หาตัวรับที่หลอดเลือดแดง"),
        "The artery sensors sit in the carotid arteries and the aorta, not the pulmonary artery of options ค and ง."),
    19: (4, "platelets-before-fibrin", "ลำดับการห้ามเลือด", "ระบบหมุนเวียนเลือด",
        "Which step of clotting comes first after a wound.", "",
        "เมื่อหลอดเลือดฉีกขาด หลอดเลือดหดตัว เกล็ดเลือดมาเกาะและถูกกระตุ้น จากนั้นโพรทรอมบินเป็นทรอมบิน ซึ่งเปลี่ยนไฟบริโนเจนเป็นไฟบริน",
        ("ดูความกว้างของหลอดเลือด", "หาเกล็ดเลือด", "หาเส้นใย"),
        "In the body the steps overlap."),
    20: (4, "heart-and-vessels-after-blood-loss", "การตอบสนองเมื่อเสียเลือด", "ระบบหมุนเวียนเลือด",
        "How the body answers a loss of blood.", "",
        "เมื่อเสียเลือด ความดันเลือดลดลง ประสาทซิมพาเทติกจึงกระตุ้นหัวใจให้เต้นเร็วขึ้น และทำให้หลอดเลือดหดตัว",
        ("นับคลื่นหัวใจ", "ดูรูหลอดเลือด", "จับคู่กับสถานการณ์"),
        "Traces are drawn for one equal length of time."),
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
