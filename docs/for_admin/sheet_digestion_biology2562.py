"""Idempotently write the POSN 2562 biology sheet record, knowledge units and digest.

Run from anywhere: ``python docs/for_admin/sheet_digestion_biology2562.py``. Add a
wave by adding rows to ITEMS once their solvers and generators exist. The private
digest is written only where the maintainers' bank is present.
"""

import json
from importlib import import_module
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = "biology/level/upper-secondary/posn-biology/posn1-62-biology.pdf"
SHA256 = "ddc70e98903b7976"
SHEET = "posn2562_biology"
TOTAL = 100
LEVEL = "โอลิมปิก (สอวน.)"

# number: (page, slug, title, topic, source paraphrase, figure reading, statement, steps, note)
ITEMS = {
    1: (1, "follow-a-swallowed-germ", "การย่อยสลายภายในเซลล์สัตว์", "โครงสร้างของเซลล์",
        "Which three structures take part in digestion inside an animal cell.", "",
        "สิ่งที่เซลล์กลืนเข้ามาอยู่ในเอนโดโซม แล้วรวมกับไลโซโซมซึ่งมีเอนไซม์ย่อยสลายที่บรรจุจากกอลจิบอดี",
        ("ตามถุงที่กลืนเข้ามา", "หาถุงที่มีเอนไซม์", "หาแหล่งบรรจุเอนไซม์"),
        "The enzymes are first made on the rough ER, which the plate leaves out."),
    2: (1, "sugars-start-in-one-place-end-in-another", "การเติมน้ำตาลให้โปรตีน", "โครงสร้างของเซลล์",
        "Where adding sugar to a membrane glycoprotein starts and ends.", "",
        "โปรตีนที่สร้างบนเอนโดพลาสมิกเรติคูลัมแบบขรุขระได้รับน้ำตาลชุดแรกที่นั่น แล้วส่งไปกอลจิบอดีเพื่อตัดแต่งและเติมน้ำตาลให้สมบูรณ์ก่อนไปเยื่อหุ้มเซลล์",
        ("หาที่ที่เริ่มมีน้ำตาล", "ตามถุงขนส่ง", "หาที่ที่น้ำตาลครบ"),
        "Some sugars are added only in the Golgi body; the paper means the main route."),
    3: (1, "count-the-loaded-carriers", "สารพลังงานสูงจากการสลายกลูโคส", "การหายใจระดับเซลล์",
        "Which lettered electron carriers come from glycolysis and the Krebs cycle.", "An electron transport chain: A feeds the first pump, B the second complex, C and D are carriers.",
        "กลูโคสหนึ่งโมเลกุลให้ 2 NADH ในไกลโคลิซิส 2 NADH ในขั้นเชื่อม และ 6 NADH กับ 2 FADH2 ในวัฏจักรเครบส์",
        ("นับ NADH", "นับ FADH2", "นับ ATP"),
        "ATP in the Krebs cycle may be made as GTP first."),
    4: (1, "who-takes-the-electrons-last", "ลูกโซ่ถ่ายทอดอิเล็กตรอน", "การหายใจระดับเซลล์",
        "Which claim about a drawn electron transport chain is false.", "The same lettered chain, with ATP made below the membrane.",
        "อิเล็กตรอนจาก NADH ผ่านโปรตีนในเยื่อหุ้มชั้นในไปยังออกซิเจนซึ่งเป็นตัวรับสุดท้าย โปรตอนไหลกลับผ่านเอนไซม์สร้าง ATP ซึ่งให้ ATP ในเมทริกซ์",
        ("เริ่มที่ NADH", "ตามอิเล็กตรอน", "ตามโปรตอน"),
        "Iron in cytochrome c switches between Fe2+ and Fe3+. Complex II is left out."),
    5: (2, "phosphate-handed-straight-to-adp", "การสร้าง ATP ระดับสารตั้งต้น", "การหายใจระดับเซลล์",
        "Which claim about a drawn enzyme step is false.", "An enzyme moves a phosphate from its substrate to ADP.",
        "การสร้าง ATP ระดับสารตั้งต้นคือการย้ายหมู่ฟอสเฟตจากสารตั้งต้นไปยัง ADP โดยตรง พบในไกลโคลิซิสและในเมทริกซ์ของไมโทคอนเดรีย",
        ("ดูว่าอะไรย้าย", "ดูว่าย้ายไปที่ใด", "ตั้งชื่อปฏิกิริยา"),
        "In animals the matrix enzyme often makes GTP rather than ATP."),
    6: (2, "yeast-with-air-and-without", "การหายใจระดับเซลล์ของยีสต์", "การหายใจระดับเซลล์",
        "Which claim about cell respiration in yeast is right.", "",
        "ยีสต์ที่มีออกซิเจนสลายกลูโคสเป็นคาร์บอนไดออกไซด์และน้ำ ได้ ATP มาก เมื่อขาดออกซิเจนจะหมักได้เอทานอล คาร์บอนไดออกไซด์ และ ATP สองโมเลกุล",
        ("ดูสารที่เหลือ", "นับคาร์บอนไดออกไซด์", "นับ ATP"),
        "About 30 ATP is a usual modern estimate; older books give 36 or 38."),
    7: (2, "count-dots-then-count-arms", "จำนวนโครมาทิดในระยะต่าง ๆ", "การแบ่งเซลล์",
        "Which comparison of chromatid counts at different stages is right.", "",
        "จำนวนโครมาทิดเพิ่มเป็นสองเท่าหลังระยะ S และลดลงครึ่งหนึ่งเมื่อจบไมโอซิส I เซลล์ในแอนาเฟส I ยังมีโครมาทิดเท่ากับโพรเฟส",
        ("นับเซนโทรเมียร์", "ดูว่าแต่ละแท่งมีกี่โครมาทิด", "คูณกัน"),
        "Once parted, each chromatid counts as a chromosome; the paper still counts it as one chromatid."),
    8: (2, "straight-coiled-branched-or-with-nitrogen", "พอลิแซ็กคาไรด์สี่ชนิด", "สารชีวโมเลกุล",
        "Which claim about sugars and sugar chains is right.", "",
        "ไคทินเป็นสายของ N-แอซีทิลกลูโคซามีน เซลลูโลสเป็นกลูโคสเชื่อมด้วยพันธะบีตา 1,4 อะไมโลสและไกลโคเจนเป็นกลูโคสเชื่อมด้วยพันธะแอลฟา โดยไกลโคเจนแตกแขนงมาก",
        ("ดูหมู่ข้าง", "ดูว่าตรงหรือขด", "ดูการแตกแขนง"),
        "Real chains hold hundreds to thousands of units."),
    9: (2, "wall-or-no-wall-in-two-liquids", "ออสโมซิสของเซลล์พืชและสัตว์", "การลำเลียงสารผ่านเซลล์",
        "Which claims about red cells and water-weed cells in two beakers hold.", "",
        "ในสารละลายไฮเพอร์โทนิก น้ำออกจากเซลล์ เซลล์สัตว์เหี่ยวและเซลล์พืชเกิดพลาสโมไลซิส ในสารละลายไฮโพโทนิก น้ำเข้าเซลล์ เซลล์สัตว์แตกแต่เซลล์พืชเต่ง ออสโมซิสไม่ใช้พลังงาน",
        ("ดูความเข้มข้นภายนอก", "หาทิศทางของน้ำ", "ดูว่ามีผนังเซลล์หรือไม่"),
        "Red cells are drawn large beside the plant cell."),
    10: (3, "count-tails-then-read-the-head", "ลิพิดสี่ชนิด", "สารชีวโมเลกุล",
        "Which claims about a drawn glycolipid hold.", "The formula of a cerebroside: sphingosine, one fatty acid and one sugar ring.",
        "ไตรเอซิลกลีเซอรอลมีสามหางและไม่มีหัวชอบน้ำ ฟอสโฟลิพิดและไกลโคลิพิดมีสองหางกับหัวชอบน้ำ จึงเป็นแอมฟิพาทิก คอเลสเตอรอลมีวงแหวนสี่วง",
        ("นับหาง", "ดูส่วนหัว", "ตั้งชื่อ"),
        "Sphingosine is itself built from the amino acid serine, so claim 1 is a tempting trap."),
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
        key = f"biology.posn2562_q{number:02d}"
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
        "sheet_id": SHEET, "title": "ข้อสอบคัดเลือกค่าย 1 สอวน. ชีววิทยา ปี 2562",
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
