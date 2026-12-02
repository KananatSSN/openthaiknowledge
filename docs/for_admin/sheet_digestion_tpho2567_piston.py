"""Idempotent knowledge mapping for the TPhO 2567 piston wave."""

from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[2]
SOURCE = "physics/level/upper-secondary/posn-physics/tpho-67-physics/TPhO2024_Theory_Question.pdf"
UNITS = [
    (
        "force",
        (1,),
        "แรงดันไอโซเทอร์มอล",
        "แก๊สอุดมคติอุณหภูมิคงที่ในกระบอกมี P=NkT/(Ax) จึง F=PA=NkT/x เมื่อภายนอกเป็นสุญญากาศ",
    ),
    (
        "work",
        (2,),
        "งานของแก๊สอุณหภูมิคงที่",
        "W=integral_a^x NkT dx/x=NkT ln(x/a); งานที่ x=2a คือ NkT ln2 ไม่ใช่แรงเริ่มต้นคูณระยะ",
    ),
    (
        "speed",
        (3,),
        "อัตราเร็วลูกสูบแนวนอน",
        "ลูกสูบแนวนอนเริ่มหยุดนิ่ง ไม่มีแรงเสียดทานและแรงภายนอก ได้ v²=2NkT ln(x/a)/M จากงานของแก๊สที่คง T",
    ),
    (
        "vertical",
        (4, 5, 11),
        "สมดุลและการสั่นเล็กของลูกสูบแนวดิ่ง",
        "M xddot=NkT/x-Mg; b=NkT/(Mg), omega²=NkT/(Mb²)=g/b สำหรับ T คงที่; เมื่อมีแรงหน่วงบวกและไม่มีแรงขับ x→b",
    ),
    (
        "dynamic-work",
        (8,),
        "งานจากความดันไดนามิกอันดับแรก",
        "เมื่อ r=Mgas/M<<1 ใช้ความเร็วจากแรงสมดุลในแรงแก้ F′=(NkT/x)[1-(4/sqrt(pi))sqrt(r)sqrt(ln(x/a))]; ขยาย a→lambda*a ให้ W′=NkT ln(lambda)[1-(8/3)sqrt(ln(lambda)/pi)sqrt(r)]",
    ),
    (
        "damping",
        (9,),
        "แฟกเตอร์หน่วงของลูกสูบ",
        "ลิเนียไรซ์แรง P′A=PA[1-8xdot/(pi vg)] รอบสมดุล ให้ delta_ddot+2gamma*omega*delta_dot+omega²delta=0 และ gamma=sqrt(2r/pi); แยกจากสัมประสิทธิ์เต็ม 2gamma*omega",
    ),
    (
        "envelope",
        (10,),
        "ซองการสั่นหน่วงอ่อน",
        "A_dot=-gamma*omega*A ให้ A(t)=A0 exp(-gamma*omega*t); ซองนี้ไม่อ้างว่าใช้ความถี่ไม่หน่วงแทนความถี่หน่วงได้อย่างแม่นตรงทุกอันดับ",
    ),
]


def main():
    path = ROOT / "otk/knowledge/physics/isothermal-piston.json"
    data = (
        json.loads(path.read_text())
        if path.exists()
        else dict(subject="ฟิสิกส์", topic="แรงดันบนลูกสูบ", level="โอลิมปิก (สอวน.)", units=[])
    )
    byid = {u["id"]: u for u in data["units"]}
    for suffix, numbers, title, statement in UNITS:
        uid = "phys.isothermal_piston." + suffix.replace("-", "_")
        if uid not in byid:
            unit = dict(
                id=uid,
                kind="procedure",
                title=title,
                statement=statement,
                steps=[
                    "ระบุเงื่อนไขไอโซเทอร์มอลและขอบเขตการประมาณ",
                    "ใช้แรง งานหรือสมการเชิงอนุพันธ์พร้อมตรวจหน่วย",
                ],
                sources=[],
                covered_by=[],
            )
            data["units"].append(unit)
            byid[uid] = unit
        unit = byid[uid]
        for n in numbers:
            source = dict(sheet=SOURCE, item=n)
            if source not in unit["sources"]:
                unit["sources"].append(source)
            key = f"phys.tpho2567_q{n:02}"
            if key not in unit["covered_by"]:
                unit["covered_by"].append(key)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")
    path = ROOT / "otk/knowledge/physics/elastic-collision-1d.json"
    data = json.loads(path.read_text())
    unit = next(u for u in data["units"] if u["id"] == "phys.elastic_collision_1d.procedure")
    for n in (6, 7):
        source = dict(sheet=SOURCE, item=n)
        if source not in unit["sources"]:
            unit["sources"].append(source)
        key = f"phys.tpho2567_q{n:02}"
        if key not in unit["covered_by"]:
            unit["covered_by"].append(key)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    main()
