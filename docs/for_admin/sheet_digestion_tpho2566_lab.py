"""Idempotent claims for the reviewed TPhO 2566 laboratory."""

from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[2]
SOURCE = (
    "physics/level/upper-secondary/posn-physics/tpho-66-physics/TPhO2023_Experiment_Question.pdf"
)
UNITS = [
    (
        "coil-scaling",
        (35, 46),
        "สมบัติส่วนสปริงสม่ำเสมอ",
        "m1=mN/N; ส่วนยืด n ขดมี m=nm1, k=k1/n; รวบ N-n ขดเป็นมวลปลายให้ m′/m=(N-n)/n โดยไม่นับมวลอุปกรณ์อื่น",
    ),
    (
        "division-uncertainty",
        (36,),
        "ความไม่แน่นอนเมื่อหารจำนวนขด",
        "ถ้า N แน่นอน L1=L/N และ ΔL1=ΔL/N; สำหรับกราฟ y_n/n มี Δ(y_n/n)=Δy_n/n",
    ),
    (
        "self-weight-fit",
        (37, 38, 40),
        "สลิงกี้ยืดด้วยน้ำหนักตนเอง",
        "y_n/n=L0,1+[m1g/(2k1)]n; ความชัน b=m1g/(2k1), จุดตัดแกน L0,1 และอัตราส่วน L0,1/LT,1 แยกความยาวธรรมชาติจากความหนาขด; ระบุวิธีฟิตและหน่วย",
    ),
    (
        "inverse-slope-error",
        (39,),
        "ความไม่แน่นอนจากความชันผกผัน",
        "k1=m1g/(2b) ลดเมื่อ b เพิ่ม; คำนวณขอบ k จากขอบความชัน แล้วใช้ค่าคลาดเคลื่อนจากค่ากลางมากที่สุด",
    ),
    (
        "ratio-error",
        (41,),
        "ความไม่แน่นอนอันดับหนึ่งของอัตราส่วน",
        "R=A/B มี ΔR≈ΔA/B+AΔB/B² แบบบวกค่าสูงสุดอันดับหนึ่ง ไม่ใช่ RSS หรือขอบเขตไม่เชิงเส้นที่แน่นอน",
    ),
    (
        "normal-period",
        (42,),
        "คาบนอร์มัลโหมดจากเวลา",
        "จับเวลา N รอบหลายครั้ง หาค่าเฉลี่ยเวลาก่อนหาร N แล้ว ω²=(2π/T)²; ไม่ใช้เวลาหลายรอบเป็นคาบ",
    ),
    (
        "normal-fit",
        (43, 44),
        "กราฟนอร์มัลโหมดของลูกตุ้มควบคู่",
        "เฟสตรงข้ามมี ω2²=g/ell+2k/M; กราฟ ω2² กับ 1/ell ให้ g เป็นความชันและ 2k/M เป็นจุดตัดแกน ต้องระบุฟิตจากข้อมูลแทนการยึด g จริง",
    ),
    (
        "beat-coupling",
        (45,),
        "การควบคู่จากการถ่ายพลังงาน",
        "Tb คือเวลาจากลูกเดิมหยุดนิ่งจนกลับมาหยุดอีกครั้ง; Δω=2π/Tb, c=2k/M=(Δω)²+2Δω sqrt(g/ell); หาค่าจากแต่ละแถวแล้วเฉลี่ย",
    ),
    (
        "continuous-spring",
        (48,),
        "มวลยังผลของสปริงต่อเนื่อง",
        "แบบจำลองสปริงสม่ำเสมอต่อเนื่องมี r=m′/m, rx tan x=1 สำหรับรากพื้นฐาน; β=1/x²-r, β(0)=4/π² และ β→1/3 เมื่อ r→∞; แยกแบบจำลองอุดมคติจากค่าที่วัดได้",
    ),
]


def main():
    path = ROOT / "otk/knowledge/physics/slinky-coupled-pendulum.json"
    data = (
        json.loads(path.read_text())
        if path.exists()
        else dict(subject="ฟิสิกส์", topic="สลิงกี้และลูกตุ้มควบคู่", level="โอลิมปิก (สอวน.)", units=[])
    )
    byid = {u["id"]: u for u in data["units"]}
    for suffix, numbers, title, statement in UNITS:
        uid = "phys.slinky_lab." + suffix.replace("-", "_")
        if uid not in byid:
            unit = dict(
                id=uid,
                kind="procedure",
                title=title,
                statement=statement,
                steps=["ระบุหน่วยและวิธีอ่านหรือฟิตข้อมูล", "ใช้สมการแบบจำลองและวิธีวิเคราะห์ความไม่แน่นอนที่ระบุ"],
                sources=[],
                covered_by=[],
            )
            data["units"].append(unit)
            byid[uid] = unit
        unit = byid[uid]
        for number in numbers:
            source = dict(sheet=SOURCE, item=number)
            if source not in unit["sources"]:
                unit["sources"].append(source)
            key = f"phys.tpho2566_q{number:02}"
            if key not in unit["covered_by"]:
                unit["covered_by"].append(key)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n")
    path = ROOT / "otk/knowledge/physics/spring-effective-mass.json"
    data = json.loads(path.read_text())
    unit = next(u for u in data["units"] if u["id"] == "phys.spring_effective_mass.procedure")
    source = dict(sheet=SOURCE, item=47)
    if source not in unit["sources"]:
        unit["sources"].append(source)
    if "phys.tpho2566_q47" not in unit["covered_by"]:
        unit["covered_by"].append("phys.tpho2566_q47")
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    main()
