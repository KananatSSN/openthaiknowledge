"""Idempotently write the POSN 2568 biology sheet record, knowledge units and digest.

Run from anywhere: ``python docs/for_admin/sheet_digestion_biology2568.py``. Add a
wave by adding rows to ITEMS once their solvers and generators exist. The private
digest is written only where the maintainers' bank is present.
"""

import json
from importlib import import_module
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = "biology/level/upper-secondary/posn-biology/posn1-68-biology.pdf"
SHA256 = "f95226a8c12e7565"
SHEET = "posn2568_biology"
TOTAL = 100
LEVEL = "โอลิมปิก (สอวน.)"

# number: (page, slug, title, topic, source paraphrase, figure reading, statement, steps, note)
ITEMS = {
    1: (2, "reporting-results-as-found", "การรายงานผลการทดลองตามจริง", "กระบวนการทางวิทยาศาสตร์",
        "Which practice is acceptable under bioethics.", "",
        "นักวิจัยต้องรายงานผลตามที่พบ แม้ไม่สอดคล้องกับสมมติฐาน การตัด แก้ หรือสร้างข้อมูลถือว่าผิดจริยธรรม",
        ("เทียบรายงานกับบันทึกผลจริงทีละค่า", "ดูว่ามีค่าหาย ค่าเปลี่ยน หรือค่าเกินมาหรือไม่"),
        "Recast on four original reports of one notebook."),
    2: (2, "one-variable-and-a-control", "ตัวแปรและชุดควบคุมในการทดลอง", "กระบวนการทางวิทยาศาสตร์",
        "Which statement about variables, question and hypothesis fits an experiment giving white blood cells IL-2 at four strengths.", "Table of cell numbers after 48 hours at 0, 20, 100 and 500 IU/mL of IL-2.",
        "การทดลองที่สรุปผลได้ต้องเปลี่ยนตัวแปรต้นเพียงอย่างเดียว ควบคุมตัวแปรอื่นให้เท่ากัน และมีชุดควบคุมไว้เปรียบเทียบ",
        ("หาตัวแปรที่ผู้ทดลองตั้งใจเปลี่ยน", "ตรวจว่าตัวแปรอื่นเท่ากันทุกชุด", "หาชุดที่ไม่ได้รับตัวแปรต้น"),
        "Recast on four original pairs of wells."),
    3: (2, "steps-of-engineering-design", "ขั้นตอนการออกแบบเชิงวิศวกรรม", "กระบวนการทางวิทยาศาสตร์",
        "Which step of engineering design is comparing dry weights of black soldier fly larvae and left-over feed for three feeds.", "",
        "กระบวนการออกแบบเชิงวิศวกรรมเริ่มจากระบุปัญหา รวบรวมข้อมูล ออกแบบวิธี ลงมือทำ ทดสอบและประเมินผล แล้วจึงนำเสนอ",
        ("ดูว่ามีผลการวัดแล้วหรือยัง", "การเปรียบเทียบผลที่วัดได้คือขั้นทดสอบและประเมินผล"),
        "Recast on four original scenes."),
    4: (2, "lipid-structures-and-properties", "โครงสร้างของลิพิดชนิดต่าง ๆ", "สารอินทรีย์ในสิ่งมีชีวิต",
        "Which statement fits a plant lipid rich in unsaturated fatty acids with a sterol like cholesterol.", "",
        "กรดไขมันไม่อิ่มตัวมีพันธะคู่ จึงหลอมเหลวที่อุณหภูมิต่ำและถูกออกซิไดซ์ง่าย ฟอสโฟลิพิดและสเตอรอลเป็นส่วนประกอบของเยื่อหุ้มเซลล์",
        ("นับพันธะคู่ในกรดไขมัน", "ดูว่ามีหมู่ฟอสเฟตหรือวงแหวนสี่วงหรือไม่"),
        "Recast on four original structures. Plant sterols are not used directly to make human sex hormones."),
    5: (2, "reducing-sugars-and-benedict", "น้ำตาลรีดิวซ์กับสารละลายเบเนดิกต์", "สารอินทรีย์ในสิ่งมีชีวิต",
        "What follows when two of four carbohydrates turn Benedict's solution brick red.", "",
        "สารละลายเบเนดิกต์ให้ตะกอนสีแดงอิฐกับน้ำตาลที่มีหมู่แอลดีไฮด์หรือคีโตนอิสระ ซูโครสไม่มีหมู่นี้ จึงไม่ให้ผล",
        ("หาปลายที่เปิดได้", "เทียบจำนวนปลายกับจำนวนหน่วยน้ำตาล"),
        "Recast on four drawn sugars."),
    6: (3, "side-chains-and-protein-properties", "หมู่ข้างของกรดแอมิโนกับสมบัติของโปรตีน", "สารอินทรีย์ในสิ่งมีชีวิต",
        "Properties of a protein rich in glutamic acid, tyrosine and lysine but with no cysteine.", "Structures of glutamic acid, tyrosine, lysine and cysteine.",
        "หมู่ข้างกำหนดสมบัติของโปรตีน วงแหวนของไทโรซีนดูดกลืนแสงที่ 280 nm ซิสเทอีนสร้างพันธะไดซัลไฟด์ กลูตาเมตมีประจุลบ และไลซีนมีประจุบวก",
        ("แยกหมู่ข้างออกจากส่วนที่เหมือนกัน", "มองหาวงแหวน กำมะถัน และประจุ"),
        "Structures redrawn as they are at pH 7."),
    7: (3, "elements-of-organic-compounds", "ธาตุองค์ประกอบของสารอินทรีย์", "สารอินทรีย์ในสิ่งมีชีวิต",
        "Which statement about the elements in proteins, lipids, carbohydrates and nucleic acids is right.", "",
        "คาร์โบไฮเดรตและไตรกลีเซอไรด์มี C, H, O โปรตีนมี N เสมอและมักมี S กรดนิวคลีอิกมี N และ P แต่ไม่มี S",
        ("ดูว่ามี N, P และ S หรือไม่", "ถ้ามีเพียง C, H, O ให้เทียบสัดส่วนของ O กับ C"),
        "Shares worked out from starch, tristearin, serum albumin and the four DNA nucleotides."),
    8: (3, "hydrogen-bonds-in-water", "พันธะและขั้วของโมเลกุลน้ำ", "น้ำและสารอนินทรีย์",
        "Which statement about water is right.", "",
        "ออกซิเจนในน้ำดึงอิเล็กตรอนแรงกว่าไฮโดรเจน โมเลกุลจึงมีขั้วและยึดกันด้วยพันธะไฮโดรเจน การสลายพันธะนี้ใช้ความร้อนมาก น้ำจึงมีความจุความร้อนจำเพาะสูง",
        ("แยกพันธะภายในโมเลกุลกับระหว่างโมเลกุล", "ออกซิเจนมีขั้ว δ− ไฮโดรเจนมีขั้ว δ+"),
        "Recast on one drawn group of water molecules."),
    9: (3, "enzymes-and-activation-energy", "เอนไซม์กับพลังงานกระตุ้น", "เอนไซม์",
        "Which statement about enzymes is right.", "",
        "เอนไซม์ลดพลังงานกระตุ้น ทำให้ปฏิกิริยาเกิดเร็วขึ้น แต่ไม่เปลี่ยนพลังงานของสารตั้งต้นและผลิตภัณฑ์",
        ("หาระดับของสารตั้งต้น ยอดกราฟ และผลิตภัณฑ์", "พลังงานกระตุ้นคือระยะจากสารตั้งต้นถึงยอด"),
        "Recast on an original energy graph."),
    10: (3, "facilitated-diffusion-of-glucose", "การแพร่แบบฟาซิลิเทตของกลูโคส", "การลำเลียงสารผ่านเซลล์",
        "Glucose entering two like cells by facilitated diffusion when one of them cannot make ATP.", "",
        "การแพร่แบบฟาซิลิเทตใช้โปรตีนตัวพาแต่ไม่ใช้ ATP อัตราขึ้นกับความต่างของความเข้มข้นและจำนวนตัวพา จึงมีค่าสูงสุดเมื่อตัวพาถูกใช้หมด",
        ("ถามว่าการลำเลียงนี้ใช้ ATP หรือไม่", "อัตราสูงสุดบอกจำนวนตัวพา สารแย่งจับทำให้ต้องใช้กลูโคสมากขึ้น"),
        "Recast on original uptake curves. True at the start only: a cell with ATP soon traps glucose as glucose 6-phosphate."),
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
        key = f"biology.posn2568_q{number:02d}"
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
        "sheet_id": SHEET, "title": "ข้อสอบคัดเลือกค่าย 1 สอวน. ชีววิทยา ปี 2568",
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
