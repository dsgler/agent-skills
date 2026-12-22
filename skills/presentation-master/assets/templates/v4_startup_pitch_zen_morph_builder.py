import json
import os
import subprocess
from pathlib import Path

BASE = Path(os.environ.get("PRESENTATION_BASE_DIR", "."))
ASSETS = BASE / "03_visual_assets" / "v4_pitch"
OUT_PPTX = BASE / "04_presentations" / "v4_startup_pitch_zen_morph_pptx" / "Startup_Pitch_Gold_Medal_Zen_Morph.pptx"

CMDS = []

def oc(*args, allow_fail: bool = False):
    res = subprocess.run(["officecli", *args], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if res.returncode != 0 and not allow_fail:
        raise RuntimeError(f"officecli failed: {' '.join(args)}\n{res.stderr}\n{res.stdout}")
    return res.stdout

def add_slide(morph: bool = True):
    props = {"background": "#090C12"}
    if morph:
        props["transition"] = "morph-1200"
    CMDS.append({"command": "add", "parent": "/", "type": "slide", "props": props})

def add_text(slide_idx: int, text: str, x: float, y: float, w: float, h: float,
             size: int = 24, bold: bool = False, color: str = "#F8FAFC",
             align: str = "left", valign: str = "top", name: str = ""):
    props = {
        "text": text,
        "x": f"{x}cm", "y": f"{y}cm", "width": f"{w}cm", "height": f"{h}cm",
        "font": "Microsoft YaHei UI", "size": str(size), "color": color,
        "align": align, "valign": valign,
        "fill": "none", "line": "none",
    }
    if bold:
        props["bold"] = "true"
    if name:
        props["name"] = name
    CMDS.append({"command": "add", "parent": f"/slide[{slide_idx}]", "type": "shape", "props": props})

def add_bar(slide_idx: int, x: float, y: float, w: float, h: float, color: str, name: str = ""):
    props = {"preset": "rect", "x": f"{x}cm", "y": f"{y}cm", "width": f"{w}cm", "height": f"{h}cm", "fill": color, "line": "none"}
    if name:
        props["name"] = name
    CMDS.append({"command": "add", "parent": f"/slide[{slide_idx}]", "type": "shape", "props": props})

def add_pic(slide_idx: int, img_name: str, x: float, y: float, w: float, h: float):
    CMDS.append({
        "command": "add", "parent": f"/slide[{slide_idx}]", "type": "picture",
        "props": {"path": str(ASSETS / img_name), "x": f"{x}cm", "y": f"{y}cm", "width": f"{w}cm", "height": f"{h}cm"}
    })

def add_visual_pitch_slide(idx: int, kicker: str, headline: str, img_name: str, footer: str, accent: str = "#38BDF8"):
    add_slide(morph=True)
    add_bar(idx, 2.4, 0.75, 2.4, 0.11, accent, name="!!accent_bar")
    add_text(idx, kicker, 2.4, 1.0, 24.0, 0.75, size=11, bold=True, color=accent)
    add_text(idx, f"{idx:02d} / 10", 28.5, 1.0, 3.0, 0.75, size=11, bold=True, color="#64748B", align="right")
    add_text(idx, headline, 2.4, 1.7, 29.0, 2.6, size=23, bold=True, color="#F8FAFC")
    add_pic(idx, img_name, 2.9, 4.3, 28.0, 14.0)
    add_text(idx, footer, 2.4, 18.25, 29.0, 0.7, size=10, color="#64748B")

def main():
    CMDS.clear()

    # P1: Cover
    add_slide(morph=False)
    add_bar(1, 2.6, 1.6, 2.8, 0.12, "#38BDF8", name="!!accent_bar")
    add_text(1, "挑战杯 / 中国国际大学生创新大赛 · 国金 10 页路演范本", 2.6, 1.9, 26.0, 0.8, size=12, bold=True, color="#38BDF8")
    add_text(1, "PulseGuard AI", 2.6, 3.0, 28.6, 2.4, size=50, bold=True, color="#F8FAFC")
    add_text(1, "让每一颗高危心脏，提前 30 分钟收到预警", 2.6, 5.4, 28.6, 1.5, size=26, bold=True, color="#F59E0B")
    add_pic(1, "s01_ecg_pulse_hero.png", 2.8, 7.3, 22.0, 11.0)
    add_text(1, "极简大字锚点 · 零专利证书堆砌 · 原生 Morph 平滑过渡", 2.6, 18.25, 28.8, 0.7, size=10, color="#64748B")

    # P2: Pain Point
    add_slide(morph=True)
    add_bar(2, 2.6, 1.1, 2.8, 0.12, "#EF4444", name="!!accent_bar")
    add_text(2, "02 · 行业痛点（雷军锚点法：单巨型数字直击心智）", 2.6, 1.4, 25.0, 0.8, size=12, bold=True, color="#EF4444")
    add_text(2, "02 / 10", 28.5, 1.4, 3.0, 0.8, size=11, bold=True, color="#64748B", align="right")
    add_text(2, "54.4 万", 2.6, 4.1, 28.6, 5.5, size=108, bold=True, color="#F59E0B", align="center")
    add_text(2, "中国每年心源性猝死人数  ·  87% 发生在医院之外", 2.6, 10.6, 28.6, 1.8, size=28, bold=True, color="#F8FAFC", align="center")
    add_text(2, "黄金抢救窗口仅 4 分钟：现有智能手表只看心率/房颤，院内 Holter 戴不回家", 2.6, 13.0, 28.6, 1.5, size=17, color="#94A3B8", align="center")
    add_text(2, "痛点原则：用真实急迫的社会痛点立住立项理由，30 秒讲透不拖沓", 2.6, 18.25, 28.8, 0.7, size=10, color="#64748B")

    # P3–P6
    add_visual_pitch_slide(
        3, "03 · 核心方案（把“事后抢救”变成“提前预警”）",
        "6 克医疗级贴片 + 端侧轻量化 AI，比发病提前 30 分钟发出高危警报",
        "s03_solution_flow.png",
        "面向普通评委的大白话定位：不讲深度学习网络层数，只讲患者怎么戴、怎么救命", "#38BDF8"
    )
    add_visual_pitch_slide(
        4, "04 · 核心壁垒（胜负手 ① · 象限图取代参数表）",
        "端侧脉冲网络实现 1.8 ms 延迟与 98.4% 灵敏度，构筑双维护城河",
        "s04_tech_moat_quadrant.png",
        "国金评委最关注“技术是否可被轻易替代”：一张右上角象限散点图比 10 行竞品表格更有杀伤力", "#38BDF8"
    )
    add_visual_pitch_slide(
        5, "05 · 市场空间（TAM - SAM - SOM 极简同心圆）",
        "切入中国 1.1 亿心血管高危人群院外随访刚需，三年锚定 18 亿可及市场",
        "s05_market_rings.png",
        "数据来源：国家心血管病中心《中国心血管健康与疾病报告》 · 拒绝夸大万亿伪市场", "#F59E0B"
    )
    add_visual_pitch_slide(
        6, "06 · 商业闭环（软硬一体单客经济模型）",
        "贴片硬件毛利 58% 低门槛获客，预警 SaaS 实现 76% 续费与 5.6× LTV/CAC",
        "s06_business_flywheel.png",
        "商业逻辑：医院出院医嘱导流 + 家属端月度预警订阅，现金流在第一年即健康滚动", "#F59E0B"
    )

    # P7: Traction (wider/taller boxes + clean 52pt KPIs so zero wrap overflow!)
    add_slide(morph=True)
    add_bar(7, 2.6, 1.1, 2.8, 0.12, "#10B981", name="!!accent_bar")
    add_text(7, "07 · 真实落地成果（胜负手 ② · 拒绝专利证书拼贴墙）", 2.6, 1.4, 25.0, 0.8, size=12, bold=True, color="#10B981")
    add_text(7, "07 / 10", 28.5, 1.4, 3.0, 0.8, size=11, bold=True, color="#64748B", align="right")
    add_text(7, "已完成 3 家三甲医院前瞻性验证，斩获首批 420 万临床试产订单", 2.6, 2.4, 28.8, 2.2, size=25, bold=True, color="#F8FAFC")

    tractions = [
        ("12,400+", "真实动态心电临床样本\n敏感度 98.4% · 误报降 72%", "#38BDF8"),
        ("420 万", "已签意向及试产合同金额\n覆盖 6 家地市级胸痛中心", "#F59E0B"),
        ("8 项", "已授权核心发明专利\n（芯片级压缩 + 柔性电极）", "#10B981"),
    ]
    for i, (num, desc, col) in enumerate(tractions):
        cx = 2.6 + i * 10.0
        add_bar(7, cx, 6.0, 8.8, 0.1, col)
        add_text(7, num, cx, 6.6, 8.8, 3.6, size=48, bold=True, color=col)
        add_text(7, desc, cx, 10.5, 8.8, 3.4, size=17, color="#CBD5E1")
    add_text(7, "评委铁律：把真金白银的临床例数与合同大字放出来；详细检测报告与伦理批件放入 Slide 11+ 备查",
             2.6, 18.25, 28.8, 0.7, size=10, color="#64748B")

    # P8: Milestones & Financials
    add_visual_pitch_slide(
        8, "08 · 里程碑与财务预测（2027 跨越盈亏平衡）",
        "2026 年取得二类医疗器械证，2027 年实现 2,400 万营收并全面盈利",
        "s08_financial_curve.png",
        "零多余网格线的单曲线预测图：清晰展示二类证取证、胸痛中心放量、盈亏平衡三大里程碑", "#10B981"
    )

    # P9: Team (taller role height 2.5cm so zero wrap overflow)
    add_slide(morph=True)
    add_bar(9, 2.6, 1.1, 2.8, 0.12, "#38BDF8", name="!!accent_bar")
    add_text(9, "09 · 核心团队（医工交叉互补铁三角）", 2.6, 1.4, 25.0, 0.8, size=12, bold=True, color="#38BDF8")
    add_text(9, "09 / 10", 28.5, 1.4, 3.0, 0.8, size=11, bold=True, color="#64748B", align="right")
    add_text(9, "临床心内科权威 × 端侧 AI 算法主创 × 医疗器械注册实战专家", 2.6, 2.4, 28.8, 2.2, size=26, bold=True, color="#F8FAFC")

    team = [
        ("首席算法 · 工学博士", "深耕轻量化 ECG 时序模型 5 年\n曾任某医疗 AI 独角兽端侧架构师", "#38BDF8"),
        ("临床指导 · 主任医师", "三甲医院心内科起搏电生理主任\n主导多中心 1.2 万例临床队列标注", "#F59E0B"),
        ("产业化 · 注册总监", "12 年 NMPA 二/三类器械注册经验\n曾带队完成 2 款穿戴监测产品获证", "#10B981"),
    ]
    for i, (role, bio, col) in enumerate(team):
        cx = 2.6 + i * 10.0
        add_bar(9, cx, 6.2, 8.8, 0.12, col)
        add_text(9, role, cx, 6.8, 8.8, 2.4, size=21, bold=True, color=col)
        add_text(9, bio, cx, 9.4, 8.8, 4.0, size=16, color="#CBD5E1")
    add_text(9, "路演铁律：不放学生证件照与奖学金列表，直接证明“为什么只有这支团队能打赢”",
             2.6, 18.25, 28.8, 0.7, size=10, color="#64748B")

    # P10: Ask & Closing Vision
    add_slide(morph=True)
    add_bar(10, 2.6, 1.1, 2.8, 0.12, "#F59E0B", name="!!accent_bar")
    add_text(10, "10 · 融资诉求与答辩钩子（非“谢谢聆听”终局）", 2.6, 1.4, 25.0, 0.8, size=12, bold=True, color="#F59E0B")
    add_text(10, "10 / 10", 28.5, 1.4, 3.0, 0.8, size=11, bold=True, color="#64748B", align="right")
    add_text(10, "寻求 500 万天使轮融资\n用算法守住生命的黄金 30 分钟", 2.6, 4.2, 28.6, 4.6, size=44, bold=True, color="#F8FAFC")
    add_text(10, "资金规划：50% NMPA 二类临床注册  ·  30% 贴片产线良率爬坡  ·  20% 胸痛中心渠道拓展", 2.6, 10.6, 28.6, 1.8, size=18, bold=True, color="#38BDF8")
    add_text(10, "欢迎评委提问（备查附录已准备：临床敏感度 ROC 曲线 / 贴片 BOM 成本清单 / 竞品拆解数据）",
             2.6, 14.5, 28.6, 1.8, size=15, color="#94A3B8")
    add_text(10, "PulseGuard AI · 国金极简路演 Morph 范本", 2.6, 18.25, 28.8, 0.7, size=10, color="#64748B")

    # Reliable clean-slate idiom: close -> rm -> create -> batch -> close
    oc("close", str(OUT_PPTX), allow_fail=True)
    if OUT_PPTX.exists():
        OUT_PPTX.unlink()
    oc("create", str(OUT_PPTX))
    batch_file = OUT_PPTX.parent / "_batch_v4.json"
    batch_file.write_text(json.dumps(CMDS, ensure_ascii=False, indent=2), encoding="utf-8")
    try:
        oc("batch", str(OUT_PPTX), "--input", str(batch_file))
    finally:
        oc("close", str(OUT_PPTX), allow_fail=True)
        if batch_file.exists():
            batch_file.unlink()
    print("Built and flushed", OUT_PPTX)

if __name__ == "__main__":
    main()
