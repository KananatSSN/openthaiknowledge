"""Idempotently map the reviewed TPhO 2569 semiconductor laboratory."""

from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[2]
SOURCE = "physics/level/upper-secondary/posn-physics/tpho-69-physics/TPhO2026_Experiment_Question.pdf"
UNITS = [
    (
        "multimeter_uncertainty",
        (28, 31),
        "ค่าคลาดเคลื่อนจากมัลติมิเตอร์และการคำนวณกระแส",
        "±(a%+k) หมายถึง a% ของค่าที่อ่านบวก k เท่าของความละเอียดของช่วงวัดนั้น; กระแส I=V_R/R มี ΔI/I=ΔV_R/V_R+ΔR/R",
    ),
    (
        "resistor_chain_divider",
        (29,),
        "วงจรแบ่งความต่างศักย์จากตัวต้านทานอนุกรม",
        "ΔV_PB=R_y/(R_x+R_y)·ΔV_AB; ตัวต้านทานเท่ากัน 20 ตัว จุดถัดจาก R_i ได้ ΔV_iB=(20−i)/20·ΔV_AB",
    ),
    (
        "diode_ideality_fit",
        (30,),
        "หา ideality factor จากกราฟ ln I กับ V_d",
        "เมื่อ e^{qV_d/(nk_BT)}≫1: ln I=qV_d/(nk_BT)+ln I_s เป็นเส้นตรง ความชัน q/(nk_BT) จึงได้ n=q/(k_BT·slope) (V_d เป็นโวลต์ T เป็นเคลวิน)",
    ),
    (
        "zener_dynamic_resistance",
        (32,),
        "dynamic resistance ของซีเนอร์ไดโอดในย่านเบรกดาวน์",
        "R_d=ΔV/ΔI จากสองจุดที่ความต่างศักย์ผันกลับสูงสุด โดย I=V_R/R_z ไม่ใช่ V/I ของจุดเดียว",
    ),
    (
        "jfet_linearised_fits",
        (33, 34, 35, 36, 37),
        "พารามิเตอร์ของ JFET จากกราฟเส้นตรง",
        "ย่านโอห์มมิก: R₀ เป็นความชัน V_DS–I_DS ที่ V_GS=0 และ 1/R_DS=1/R₀−V_GS/(R₀V_P) ให้ R₀=1/จุดตัด, V_P=−จุดตัด/ความชัน; ย่านอิ่มตัว: √I_DS=√I_DSS(1−V_GS/V_P) ให้ I_DSS=จุดตัด², V_P=−จุดตัด/ความชัน",
    ),
]


def main():
    path = ROOT / "otk/knowledge/physics/semiconductor-device-characteristics.json"
    data = (
        json.loads(path.read_text())
        if path.exists()
        else dict(subject="ฟิสิกส์", topic="สมบัติของอุปกรณ์กึ่งตัวนำ", level="โอลิมปิก (สอวน.)", units=[])
    )
    byid = {u["id"]: u for u in data["units"]}
    for suffix, numbers, title, statement in UNITS:
        uid = "phys.semiconductor_lab." + suffix
        if uid not in byid:
            unit = dict(
                id=uid,
                kind="procedure",
                title=title,
                statement=statement,
                steps=[
                    "แปลงค่าที่อ่านจากมิเตอร์เป็นกระแสหรือความต้านทาน พร้อมหน่วยที่ถูกต้อง",
                    "จัดสมการให้เป็นเส้นตรง ฟิตด้วยกำลังสองน้อยที่สุด แล้วอ่านพารามิเตอร์จากความชันและจุดตัด",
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
            key = f"phys.tpho2569_q{n:02}"
            if key not in unit["covered_by"]:
                unit["covered_by"].append(key)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    main()
