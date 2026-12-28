"""Idempotently write the POSN 2569 biology sheet record, knowledge units and digest.

Run from anywhere: ``python docs/for_admin/sheet_digestion_biology2569.py``. Add a
wave by adding rows to ITEMS once their solvers and generators exist. The private
digest is written only where the maintainers' bank is present.
"""

import json
from importlib import import_module
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = "biology/level/upper-secondary/posn-biology/posn1-69-biology.pdf"
SHA256 = "766cd645ee294175"
SHEET = "posn2569_biology"
TOTAL = 120
LEVEL = "โอลิมปิก (สอวน.)"

# number: (page, slug, title, topic, source paraphrase, figure reading, statement, steps, note)
ITEMS = {
    1: (2, "glucose-storage-osmosis", "การสะสมกลูโคสกับสมดุลน้ำ", "สารอินทรีย์ในสิ่งมีชีวิต",
        "Why a cell stores polysaccharide rather than much free glucose.", "",
        "แรงดันออสโมติกขึ้นกับจำนวนอนุภาคของตัวละลาย การรวมกลูโคสเป็นพอลิแซ็กคาไรด์จึงรบกวนสมดุลน้ำน้อยกว่า",
        ("นับจำนวนโมเลกุลที่ละลาย ไม่ใช่จำนวนหน่วยกลูโคส", "เซลล์ที่มีอนุภาคมากกว่าดึงน้ำเข้ามากกว่า"),
        "Recast on four cells holding the same 48 glucose units."),
    2: (2, "membrane-fluidity", "กรดไขมันกับความเหลวของเยื่อหุ้มเซลล์", "เยื่อหุ้มเซลล์",
        "Fatty acids expected in membranes of bacteria living at 70 °C and at -2 °C.",
        "Table of five fatty acids: carbons, double bonds and melting point.",
        "พันธะคู่ทำให้สายกรดไขมันงอ เรียงชิดกันไม่ได้ จุดหลอมเหลวจึงต่ำ สิ่งมีชีวิตในที่เย็นมีกรดไขมันไม่อิ่มตัวมากกว่า",
        ("นับพันธะคู่ในหางกรดไขมัน", "ที่ร้อนใช้จุดหลอมเหลวสูง ที่เย็นใช้จุดหลอมเหลวต่ำ"),
        "Recast on four drawn membranes; melting points are the paper's."),
    3: (2, "ribonuclease-folding", "การคลายตัวและพับตัวของ ribonuclease", "สารอินทรีย์ในสิ่งมีชีวิต",
        "Which statement about urea and beta-mercaptoethanol acting on ribonuclease A is wrong.",
        "Native, denatured and randomly cross-linked ribonuclease, joined by arrows.",
        "urea ทำลายพันธะไฮโดรเจนและแรงที่ช่วยพับ β-mercaptoethanol รีดิวซ์พันธะไดซัลไฟด์ ลำดับกรดแอมิโนกำหนดรูปร่างสามมิติ",
        ("ดูว่ามีสารใดอยู่ขณะที่พันธะไดซัลไฟด์เกิด", "ถ้ายังมี urea พันธะจะจับคู่แบบสุ่ม"),
        "Recast on four original drawings; disulfide bonds hold tertiary, not secondary, structure."),
    4: (3, "straw-cellulose", "พอลิแซ็กคาไรด์กับเอนไซม์ที่ย่อย", "สารอินทรีย์ในสิ่งมีชีวิต",
        "Which polysaccharide to test the enzymes of Trichoderma reesei on, for bioethanol from rice straw.",
        "Table of monomer, bond and form for four polysaccharides.",
        "ฟางข้าวมีเซลลูโลสเป็นส่วนใหญ่ เซลลูโลสเป็นสายตรงของกลูโคสที่ต่อกันด้วยพันธะ β-1,4 และไม่ละลายน้ำ",
        ("หาชนิดของน้ำตาลและพันธะในสายหลัก", "ดูว่ามีกิ่งหรือไม่"),
        "Generated with original chains, bonds labelled."),
    5: (3, "one-amino-acid-change", "ผลของการเปลี่ยนกรดแอมิโนหนึ่งหน่วย", "สารอินทรีย์ในสิ่งมีชีวิต",
        "Why changing one amino acid can affect the work of a whole protein.", "",
        "ลำดับกรดแอมิโนกำหนดการพับตัว การเปลี่ยนที่กระทบรูปร่างของช่องจับทำให้โปรตีนเสียหน้าที่ แต่บางตำแหน่งไม่มีผล",
        ("เทียบลำดับว่าต่างกันกี่หน่วย", "ดูว่าสารตั้งต้นยังเข้าช่องได้หรือไม่"),
        "Recast on four original mutants."),
    6: (3, "objective-and-brightness", "กำลังขยายกับความสว่างของภาพ", "กล้องจุลทรรศน์",
        "What is true when a light microscope is switched to a stronger objective.", "",
        "เลนส์กำลังขยายสูงให้ภาพใหญ่ขึ้น พื้นที่ที่เห็นแคบลง และภาพมืดลง จึงต้องเปิดไดอะแฟรมให้กว้างขึ้น",
        ("ดูการเปลี่ยนขนาดของเซลล์", "ดูการเปลี่ยนความสว่าง"),
        "Recast on original views beside a 10x view; the brightness steps are illustrative."),
    7: (3, "micrometer-calibration", "การวัดขนาดเซลล์ด้วยไมโครมิเตอร์", "กล้องจุลทรรศน์",
        "Length of a cell 30 ocular divisions long, from the matched scales.",
        "20 small stage divisions of 0.005 mm (numbered 0-100) lie over 40 ocular divisions.",
        "ความยาวจริงของ 1 ช่อง ocular = (จำนวนช่อง stage × ค่าต่อช่อง) ÷ จำนวนช่อง ocular ที่ตรงกัน",
        ("หาค่าของ 1 ช่อง ocular จากช่วงที่ตรงกัน", "คูณด้วยจำนวนช่องที่วัดได้"),
        "The paper numbers the stage scale 0-100 but draws 20 small divisions; the generator numbers the divisions."),
    8: (3, "choosing-a-microscope", "การเลือกใช้กล้องจุลทรรศน์", "กล้องจุลทรรศน์",
        "Microscopes for a live paramecium, a whole small insect and the surface of pollen.", "",
        "กล้องเชิงประกอบใช้แสงผ่านตัวอย่างบาง สเตอริโอดูวัตถุทั้งชิ้น SEM ดูพื้นผิวสามมิติ TEM ดูโครงสร้างภายในเซลล์",
        ("ดูว่าภาพเป็นสีจริงหรือขาวดำ", "ดูว่าเห็นพื้นผิวหรือเห็นภายใน"),
        "Recast on four original images; TEM added."),
    9: (4, "cytoskeleton-jobs", "หน้าที่ของไซโทสเกเลตัน", "โครงสร้างของเซลล์",
        "Which cytoskeletal protein colchicine acts on, and what it stops.", "",
        "microtubule สร้างจาก tubulin ใช้แยกโครโมโซม microfilament สร้างจาก actin ใช้คอดเซลล์และค้ำไมโครวิลไล "
        "keratin เป็น intermediate filament ที่ช่วยยึดเซลล์",
        ("ระบุโครงสร้างในภาพ", "จับคู่กับโปรตีนที่เป็นส่วนประกอบ"),
        "Recast on four original cells."),
    10: (4, "egg-cell-at-ovulation", "ระยะของเซลล์ไข่มนุษย์", "การแบ่งเซลล์แบบไมโอซิส",
        "Which statement about the human cell that enters the oviduct from the ovary is wrong.", "",
        "เซลล์ที่ตกไข่คือ secondary oocyte ที่หยุดในเมทาเฟส II มีโครโมโซมชุดเดียว แต่ละแท่งมีสองโครมาทิด",
        ("นับ polar body", "ดูว่าฮอมอโลกัสโครโมโซมยังเข้าคู่กันหรือไม่"),
        "Recast on four original stages; human egg spindles are drawn without centrioles."),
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
        key = f"biology.posn2569_q{number:02d}"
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
        "sheet_id": SHEET, "title": "ข้อสอบคัดเลือกค่าย 1 สอวน. ชีววิทยา ปี 2569",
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
