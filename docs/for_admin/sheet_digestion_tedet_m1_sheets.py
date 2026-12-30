"""Write ``sheet.json`` for the TEDET mathematics papers of ม.1 (re-runnable).

The rest of each record comes from the bank digest, the solver's docstring (title) and the unit that claims the item's
tag (topic).

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_tedet_m1_sheets.py``
"""
import importlib
import json

import sheet_digestion_wichasaman_sheets as base

FOLDER = 'mathematics/level'
# bank number -> year of the test
PAPERS = {2553: '2557', 2551: '2558', 2549: '2559', 11230: '2560', 10778: '2561', 2543: '2562 รอบ All Star',
          11325: '2562', 10692: '2563', 10827: '2564', 9804: '2565',
          10699: '2566', 11364: '2567', 2529: '2568', 2527: '2569'}
# papers with a printed answer key
KEYED = set()
# (bank number, item) -> how the item is read
NOTES = {
    (10699, 27): 'พิจารณาเศษส่วนหน่วยที่ตัวส่วนหาร 32 ลงตัวตามตัวเลือก',
    (11364, 22): 'รูปลูกเต๋าบนตารางเป็นภาพมองจากด้านบน ตัวเลขบนหน้าใหญ่คือหน้าบน จึงตรงกับข้อความว่าหน้าบนเป็น 5 และหน้าด้านหน้าเป็น 6',
    (2529, 8): 'นับพีระมิดฐานสี่เหลี่ยมจัตุรัสและทรงแปดหน้าด้วย เพราะเงาเมื่อฉายตามแกนเป็นรูปสี่เหลี่ยมจัตุรัส',
    (2529, 17): 'ข้อความ C หมายถึงไม่ใช่ทุกระดับที่ลดลง (ระดับปานกลางคงที่)',
    (2529, 25): 'ถือว่า 1 ปีมี 365 วัน',
    (2543, 21): 'ถือว่า x, y, z เป็นจำนวนเต็มบวก ถ้ารวมศูนย์และจำนวนลบ ผลบวกเป็น 1 หรือ 3 ได้ด้วย',
    (11325, 18): 'กองที่มองไม่เห็นสูง 1 ก้อน ได้จากจำนวนรวม 22 ก้อน',
    (10692, 23): 'ห่วงแรกและห่วงสุดท้ายเป็นห่วงขนาดใหญ่ตามรูป',
    (9804, 26): 'ถือว่าลูกบาศก์วางซ้อนขึ้นจากพื้น ไม่มีลูกใดลอย',
    (2553, 16): 'พื้นที่ผิว 849.5 ปัดเป็น 850',
    (2549, 16): 'วงกลมสองวงรัศมีเท่ากันมีเส้นสัมผัสร่วม 2, 3 หรือ 4 เส้น',
    (2549, 18): 'แบบพิมพ์แสดงเฉพาะหน้าที่อยู่นอกสุดของแต่ละด้าน นับรูปที่ใช้ลูกบาศก์น้อยที่สุด',
    (11230, 29): 'นับเวลาเปิดประตูทุกครั้งที่ลิฟต์หยุด รวมทั้งที่ชั้น 1 ก่อนออกเดินทางรอบใหม่',
}


def build(number):
    sheet_id = f'tedet{number}_math'
    pdf, = (base.BANK / FOLDER).glob(f'secondary-*/{number}-*.pdf')
    rel = pdf.relative_to(base.BANK).as_posix()
    digest = json.loads((base.BANK / '_digest' / rel).with_suffix('.json').read_text())
    pkg = base.ROOT / 'otk' / 'sheets' / sheet_id
    topics, items = base.topics_by_tag(), []
    for it in digest['items']:
        n = it['number']
        choices = '  '.join(f'({k}) {v}' for k, v in it.get('choices', {}).items())
        source = 'ต้นฉบับไม่มีเฉลย คำตอบได้จากตัวแก้และการตรวจอิสระ'
        if number in KEYED:
            source = 'คำตอบได้จากตัวแก้และการตรวจอิสระ' if (number, n) in NOTES else 'เฉลยท้ายเอกสารตรงกับตัวแก้'
        if (number, n) in NOTES:
            source += '; ' + NOTES[number, n]
        items.append({
            'number': n,
            'solver': f'q{n:02d}',
            'title': base.title_of(pkg / f'q{n:02d}.py', n),
            'source': it['stem'] + ('\n' + choices if choices else ''),
            'page': it['pages'][0] if it.get('pages') else 0,
            'figure': 'อ่านค่าจากรูปหรือตาราง; ดู docstring ของตัวแก้' if it.get('figure') else '',
            'figure_asset': '',
            'topic': topics[it['tag']],
            'answer': str(importlib.import_module(f'otk.sheets.{sheet_id}.q{n:02d}').ANSWER),
            'generator': '',
            'note': source,
        })
    sheet = {
        'sheet_id': sheet_id,
        'title': f'TEDET คณิตศาสตร์ ม.1 ปี {PAPERS[number]}',
        'source_pdf': f'openthaiknowledge-bank/{rel}',
        'subject': 'คณิตศาสตร์',
        'level': 'ม.1',
        'note': base.NOTE_FILL_IN,
        'items': items,
    }
    (pkg / 'sheet.json').write_text(json.dumps(sheet, ensure_ascii=False, indent=2) + '\n')
    print(f'{sheet_id}: {len(items)} items')


if __name__ == '__main__':
    for number in PAPERS:
        build(number)
