"""Idempotently write the POSN 2564 biology sheet record, knowledge units and digest.

Run from anywhere: ``python docs/for_admin/sheet_digestion_biology2564.py``. Add a
wave by adding rows to ITEMS once their solvers and generators exist. The private
digest is written only where the maintainers' bank is present.
"""

import json
from importlib import import_module
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = "biology/level/upper-secondary/posn-biology/posn1-64-biology.pdf"
SHA256 = "9f3a01bdc5b812b2"
SHEET = "posn2564_biology"
TOTAL = 100
LEVEL = "โอลิมปิก (สอวน.)"

# number: (page, slug, title, topic, source paraphrase, figure reading, statement, steps, note)
ITEMS = {
    1: (2, "read-ploidy-from-a-dye", "ปริมาณดีเอ็นเอในเซลล์อัณฑะ", "การแบ่งเซลล์",
        "What the cells in each region of a DNA-content graph are.", "Peaks at 200, 400 and 800 with a low stretch between the last two.",
        "ในอัณฑะ เซลล์แฮพลอยด์มีดีเอ็นเอหนึ่งส่วน เซลล์ก่อนจำลองดีเอ็นเอมีสองส่วน และเซลล์ในระยะโพรเฟส I มีสี่ส่วน ครอสซิงโอเวอร์จึงศึกษาจากเซลล์กลุ่มที่มีสี่ส่วน",
        ("หาค่าของเซลล์แฮพลอยด์", "หารค่าอื่นด้วยค่านั้น", "ระบุระยะ"),
        "The graph is redrawn; the peak heights are not the paper's data."),
    2: (2, "glycolysis-stalls-without-nad", "ไกลโคลิซิสต้องใช้ NAD⁺", "การหายใจระดับเซลล์",
        "Why glycolysis in a cytoplasm extract stops with glucose left.", "",
        "ไกลโคลิซิสในไซโทพลาซึมที่แยกออกมาหยุดเมื่อ NAD⁺ หมด แลกเทตดีไฮโดรจีเนสเปลี่ยน NADH กลับเป็น NAD⁺ จึงสร้าง ATP ต่อได้",
        ("ดูว่ากลูโคสเหลือหรือไม่", "ดูไพรูเวต", "ดูแลกเทต"),
        "Curves are schematic, not measured. Two lactates form from each glucose."),
    3: (3, "what-a-cut-through-a-sperm-shows", "ภาพตัดขวางของสเปิร์ม", "โครงสร้างของเซลล์",
        "Which claim about the parts of a developing sperm is right.", "A sperm taking shape, its whole length, and cuts through the tail.",
        "เซนทริโอลมีไมโครทูบูลเก้าชุดโดยไม่มีคู่กลาง (9+0) ส่วนหางทุกช่วงมีแบบ 9+2 ไมโทคอนเดรียอยู่เฉพาะส่วนกลาง และไดนีนทำให้หางโบก",
        ("นับชุดของไมโครทูบูล", "ดูคู่กลาง", "ดูสิ่งที่หุ้ม"),
        "In some mammals the sperm's distal centriole loses the regular pattern; the paper means the textbook one."),
    4: (3, "where-the-electron-line-stops", "การยับยั้งการถ่ายทอดอิเล็กตรอน", "การหายใจระดับเซลล์",
        "Which claim about blocking the electron transport chain is right.", "",
        "เมื่อโคเอนไซม์ Q หรือไซโทโครม c ถูกยับยั้ง อิเล็กตรอนไหลต่อไม่ได้ จึงไม่เกิดความต่างของโปรตอน ถ้าเยื่อหุ้มรั่ว โปรตอนไหลกลับโดยไม่ผ่านเอนไซม์สร้าง ATP",
        ("ไล่เส้นทางอิเล็กตรอน", "ดูโปรตอน", "ดูเอนไซม์สร้าง ATP"),
        "For ง, complex I and III can pump only until the carriers before the block are full; the solver treats the steady state."),
    5: (4, "name-a-cell-part-by-its-proteins", "แถบโปรตีนกับส่วนของเซลล์", "โครงสร้างของเซลล์",
        "Which cell part each lane of a protein blot came from.", "Five lanes tested for five marker proteins.",
        "ส่วนของเซลล์ระบุได้จากโปรตีนที่พบมาก ฮิสโทนอยู่กับดีเอ็นเอในนิวเคลียส เคราทินอยู่ในไซโทสเกเลตัน HSP90 อยู่ในไซโทซอล และโปรตีนปั๊มอยู่ที่เยื่อหุ้ม",
        ("หาแถบเข้มที่สุด", "อ่านชื่อโปรตีน", "ระบุส่วนของเซลล์"),
        "The paper lists calreticulin as a membrane protein; it is mainly dissolved inside the ER, so the plate uses the Na/K pump."),
    6: (4, "shorter-time-means-faster-breathing", "อุณหภูมิกับการหายใจของเมล็ด", "การหายใจระดับเซลล์",
        "What a graph of dye-change time against temperature shows about sprouting beans.", "Bars at 0, 15, 28, 45 and 60 degrees: 35, 19, 16, 4 and 14 minutes.",
        "อัตราการหายใจของเมล็ดแปรผกผันกับเวลาที่สารละลายเปลี่ยนสี สูงที่สุดใกล้อุณหภูมิที่เหมาะสมของเอนไซม์ และลดลงเมื่อร้อนเกินไป",
        ("อ่านเวลา", "กลับเป็นอัตรา", "เทียบกับอุณหภูมิ"),
        "Option ง holds if all tubes end at the same time. If each ends when its own dye changes, equal CO2 has been made and the oxygen left would be the same; the other options are still wrong."),
    7: (5, "four-giant-molecules-by-shape", "สารโมเลกุลใหญ่ในสิ่งมีชีวิต", "สารชีวโมเลกุล",
        "Which claim about four drawn macromolecules is right.", "Glycogen, cellulose, DNA and a proteoglycan aggregate.",
        "ไกลโคเจนเป็นกลูโคสแตกแขนงในสัตว์ เซลลูโลสเป็นกลูโคสสายตรงในพืช ดีเอ็นเอพบในทั้งพืชและสัตว์ ส่วนโปรทีโอไกลแคนมีแกนโปรตีนกับสายคาร์โบไฮเดรตในกระดูกอ่อน",
        ("ดูหน่วยย่อย", "ดูการแตกแขนง", "ระบุแหล่งที่พบ"),
        "Option ง is arguable: some books class proteoglycans among the glycoproteins. Sea squirts, animals that make cellulose, are left out."),
    8: (5, "virus-bacterium-onion-cheek", "ไวรัส โพรแคริโอต และยูแคริโอต", "โครงสร้างของเซลล์",
        "Which claim comparing a virus, a bacterium, hydra, onion root and cheek cells is right.", "",
        "ไวรัสไม่ใช่เซลล์ แบคทีเรียเป็นเซลล์ที่ไม่มีเยื่อหุ้มนิวเคลียสและมีผนังเพปทิโดไกลแคน เซลล์พืชมีนิวเคลียสและผนังเซลลูโลส เซลล์สัตว์มีนิวเคลียสแต่ไม่มีผนัง",
        ("ดูว่าเป็นเซลล์หรือไม่", "หานิวเคลียส", "หาผนังเซลล์"),
        "Sizes are not to one scale; a virus is far smaller than any cell."),
    9: (5, "two-doses-from-the-mother", "แอลลีลในเอนโดสเปิร์ม", "พันธุศาสตร์ของเมนเดล",
        "Which claim about a six-gene cross and its endosperm is false.", "",
        "เอนโดสเปิร์มมีโครโมโซมสามชุด โพลาร์นิวเคลียสสองอันมีแอลลีลเหมือนไข่ จึงได้จากแม่สองชุดที่เหมือนกัน และจากพ่อหนึ่งชุด",
        ("แยกแอลลีลจากแม่", "หาแอลลีลจากพ่อ", "เทียบกับเอ็มบริโอ"),
        "The usual seven-celled embryo sac is assumed."),
    10: (6, "one-sample-three-tests", "การทดสอบสารชีวโมเลกุล", "สารชีวโมเลกุล",
        "What the food tests and the formula say about substance X and glutathione.", "A table of three tests and the formula of glutathione.",
        "สารที่ให้ผลบวกกับเบเนดิกต์และไบยูเรตมีทั้งน้ำตาลรีดิวซ์และพันธะเพปไทด์ กลูตาไทโอนมีกรดแอมิโนสามหน่วยต่อกันด้วยพันธะแบบเพปไทด์สองพันธะ และสร้างโดยเอนไซม์ ไม่ได้แปลรหัสจากยีน",
        ("อ่านผลเบเนดิกต์", "อ่านผลไบยูเรต", "อ่านผลกระดาษ"),
        "One bond of glutathione uses the side chain of glutamate, so strictly it is a gamma-peptide bond."),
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
        key = f"biology.posn2564_q{number:02d}"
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
        "sheet_id": SHEET, "title": "ข้อสอบคัดเลือกค่าย 1 สอวน. ชีววิทยา ปี 2564",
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
