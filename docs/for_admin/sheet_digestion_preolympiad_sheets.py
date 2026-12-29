"""Write ``sheet.json`` for the pre-Olympiad camp selection sheets (re-runnable).

The solvers live in ``otk/sheets/preolympiad<bank number>_math/qNN.py``. Titles, topics and
answers come from the same places as for the วิชาสามัญ sheets. The papers print no key, so
every note says the answer rests on the solver and its separate check; ``REMARKS`` adds the
defects and the readings chosen.

Usage: ``python docs/for_admin/sheet_digestion_preolympiad_sheets.py``
"""
import importlib
import json

from sheet_digestion_wichasaman_sheets import BANK, ROOT, UPPER, title_of, topics_by_tag

PAPERS = {30891: ('30891-2565-4', 2565), 30890: ('30890-2566-5', 2566),
          30886: ('30886-2567-6', 2567), 30894: ('30894-2568-7', 2568)}
NOTE = ('ข้อสอบคัดเลือกเข้าค่ายพรีโอลิมปิก จังหวัดชายแดนภาคใต้ แบบเลือกตอบสี่ตัวเลือก ก ข ค ง (เขียนเป็น (1)–(4) ในที่นี้); '
        'เอกสารไม่มีเฉลย ทุกข้อมีตัวแก้ (solve) และการตรวจแยกอิสระ (check) ที่ตรงกันทั้งที่ค่าคงที่เดิมและที่ VARIANTS; '
        'คำตอบบันทึกเป็นค่าที่คำนวณได้ ในรูปที่ docstring ของตัวแก้ระบุ; '
        'ยังไม่มีชุดโจทย์ที่ผูกกับแต่ละข้อโดยตรง (generator ว่าง)')
NO_KEY = 'เอกสารไม่มีเฉลย; คำตอบได้จากตัวแก้และการตรวจแยกอิสระ'

REMARKS = {
    2565: {
        16: 'พื้นที่หาร 393.75 จึงได้ 394 เมื่อใช้เศษกระเบื้องที่ตัดซ้ำได้; ถ้าใช้เศษซ้ำไม่ได้ต้องใช้ 414 แผ่น ซึ่งไม่มีในตัวเลือก',
        20: 'ตามถ้อยคำ 7 ก็เข้าเงื่อนไข; ใช้ 1267 ตามเจตนาของตัวเลือก',
        28: 'ตัวอักษรหน้าตัวเลือกพิมพ์สลับลำดับ',
        44: 'โจทย์มีข้อบกพร่อง: ค่าคือ 64 แต่ทุกตัวเลือกเป็นจำนวนลบ (ใกล้ที่สุดคือ −64)',
        50: 'อ่าน "คนที่สาม" เป็นลำดับการเกิด ได้ 19 (ค); ถ้านับจากอายุน้อยไปมากได้ 20 (ง)',
    },
    2566: {
        27: 'โจทย์มีข้อบกพร่อง: ตัวเลือก ก และ ข ถูกทั้งคู่',
        46: 'โจทย์ไม่ได้บอกว่า p/q ≠ 5/7; คำตอบ 27 ใช้เงื่อนไขนี้',
        52: 'หยิบสองจำนวนที่ต่างกันพร้อมกัน จึงได้ความน่าจะเป็น 0',
        55: 'โจทย์มีข้อบกพร่อง: มุมยอดคือ 120° ไม่มีในตัวเลือก; 60° เป็นครึ่งหนึ่งของมุมยอด',
        57: 'อ่านข้อความเป็น "ไม่ใช่เลขคี่ หรือไม่ใช่หัว" ได้ 3/4; ถ้าอ่านเป็น "และ" จะได้ 1/4',
    },
    2567: {
        11: 'ตัวเลือก ข โต้แย้งได้',
        19: 'โจทย์มีข้อบกพร่อง: ข้อมูลไม่พอ พหุคูณคี่ของ 153 ทุกตัวเข้าเงื่อนไข; คำตอบที่ผู้ออกข้อสอบน่าจะต้องการคือ 17',
        59: 'มีคำพิมพ์ผิดในโจทย์', 73: 'มีคำพิมพ์ผิดในโจทย์',
        72: 'โจทย์ใช้หน่วยไม่ตรงกัน',
        88: 'ใช้ π = 22/7',
        89: 'ถือว่ากล่องเป็นลูกบาศก์ไม่มีฝา',
        92: 'รูปไม่ได้วาดตามมาตราส่วน',
    },
    2568: {
        18: 'ตัวอักษรหน้าตัวเลือกพิมพ์เป็น ก ค ค ง',
        19: 'โจทย์มีข้อบกพร่อง: ข้อสรุป ข ค และ ง ไม่ถูกต้องทั้งสามข้อ; คำตอบที่น่าจะต้องการคือ ง',
        20: 'โจทย์มีข้อบกพร่อง: จำนวนเต็มที่น้อยที่สุดคือ 3 ไม่มีในตัวเลือก',
        40: 'ถือว่าทุกคนชอบอย่างน้อยหนึ่งวิชา',
        42: 'โจทย์มีข้อบกพร่อง: ตัวเลือก ข และ ค เหมือนกันและถูกทั้งคู่',
        51: 'พิมพ์อัตราส่วน 1 : 1 : 2 จึงตอบ ง; ถ้าเป็น 1 : 1 : √2 จะตอบ ค',
        66: 'โจทย์เขียนว่าสัมผัสที่ A และ B แต่รูปสัมผัสที่ A และ C',
        77: 'โจทย์เรียกวงกลมว่า O แล้วเปลี่ยนเป็น S',
    },
}


def build(number: int, stem: str, year: int, topics: dict):
    sheet_id = f'preolympiad{number}_math'
    pkg = ROOT / 'otk' / 'sheets' / sheet_id
    digest = json.loads((BANK / '_digest' / UPPER / f'{stem}.json').read_text())
    items = []
    for it in digest['items']:
        n = it['number']
        solver = pkg / f'q{n:02d}.py'
        choices = '  '.join(f'({k}) {v}' for k, v in it['choices'].items())
        remark = REMARKS[year].get(n)
        items.append({
            'number': n,
            'solver': solver.stem,
            'title': title_of(solver, n),
            'source': f"{it['stem']}\n{choices}",
            'page': it['pages'][0],
            'figure': 'อ่านค่าจากรูป; ดู docstring ของตัวแก้' if it.get('figure') else '',
            'figure_asset': '',
            'topic': topics[it['tag']],
            'answer': str(importlib.import_module(f'otk.sheets.{sheet_id}.{solver.stem}').ANSWER),
            'generator': '',
            'note': NO_KEY + (f'; {remark}' if remark else ''),
        })
    sheet = {
        'sheet_id': sheet_id,
        'title': f'ข้อสอบคัดเลือกเข้าค่ายพรีโอลิมปิกวิชาการ จังหวัดชายแดนภาคใต้ วิชาคณิตศาสตร์ ปี {year}',
        'source_pdf': f'openthaiknowledge-bank/{UPPER}/{stem}.pdf',
        'subject': 'คณิตศาสตร์',
        'level': 'ม.3',
        'note': NOTE,
        'items': items,
    }
    (pkg / 'sheet.json').write_text(json.dumps(sheet, ensure_ascii=False, indent=2) + '\n')
    print(f'{sheet_id}: {len(items)} items')


if __name__ == '__main__':
    tags = topics_by_tag()
    for number, (stem, year) in PAPERS.items():
        build(number, stem, year, tags)
