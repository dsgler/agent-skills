import json
import os
import subprocess
from pathlib import Path

BASE = Path(os.environ.get("PRESENTATION_BASE_DIR", "."))
ASSETS = BASE / "03_visual_assets" / "v2_3dgs"
OUT_PPTX = BASE / "04_presentations" / "v2_academic_3dgs_oral_pptx" / "3DGS_Academic_Oral_Masterpiece.pptx"

CMDS = []

def oc(*args, allow_fail: bool = False):
    res = subprocess.run(["officecli", *args], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if res.returncode != 0 and not allow_fail:
        raise RuntimeError(f"officecli failed: {' '.join(args)}\n{res.stderr}\n{res.stdout}")
    return res.stdout

def add_text(slide_idx: int, text: str, x: float, y: float, w: float, h: float,
             size: int = 24, bold: bool = False, color: str = "#0F172A",
             align: str = "left", valign: str = "top", font: str = "Microsoft YaHei UI"):
    props = {
        "text": text,
        "x": f"{x}cm", "y": f"{y}cm", "width": f"{w}cm", "height": f"{h}cm",
        "font": font, "size": str(size), "color": color,
        "align": align, "valign": valign,
        "fill": "none", "line": "none",
    }
    if bold:
        props["bold"] = "true"
    CMDS.append({"command": "add", "parent": f"/slide[{slide_idx}]", "type": "shape", "props": props})

def add_line(slide_idx: int, x: float, y: float, w: float, color: str = "#1D4ED8", thick: float = 1.5):
    CMDS.append({
        "command": "add", "parent": f"/slide[{slide_idx}]", "type": "shape",
        "props": {
            "preset": "rect", "x": f"{x}cm", "y": f"{y}cm",
            "width": f"{w}cm", "height": f"{thick/28.35:.3f}cm",
            "fill": color, "line": "none"
        }
    })

def add_pic(slide_idx: int, img_path: Path, x: float, y: float, w: float, h: float):
    CMDS.append({
        "command": "add", "parent": f"/slide[{slide_idx}]", "type": "picture",
        "props": {
            "path": str(img_path), "x": f"{x}cm", "y": f"{y}cm",
            "width": f"{w}cm", "height": f"{h}cm"
        }
    })

def add_assertion_slide(idx: int, kicker: str, assertion: str, img_name: str, footer: str):
    CMDS.append({"command": "add", "parent": "/", "type": "slide", "props": {"background": "#FAFBFD"}})
    add_text(idx, kicker, 2.4, 0.55, 24.0, 0.75, size=11, bold=True, color="#1D4ED8")
    add_text(idx, f"{idx:02d} / 10", 28.5, 0.55, 3.0, 0.75, size=11, bold=True, color="#64748B", align="right")
    add_text(idx, assertion, 2.4, 1.2, 29.0, 2.6, size=22, bold=True, color="#0F172A")
    add_line(idx, 2.4, 3.85, 29.0, color="#E2E8F0", thick=1.0)
    add_pic(idx, ASSETS / img_name, 2.8, 4.05, 28.2, 14.1)
    add_text(idx, footer, 2.4, 18.25, 29.0, 0.7, size=10, color="#64748B")

def main():
    CMDS.clear()
    # Slide 1
    CMDS.append({"command": "add", "parent": "/", "type": "slide", "props": {"background": "#FAFBFD"}})
    add_text(1, "SIGGRAPH 2023 ORAL · 学术顶会重构示范（对比 AI 版 3DGS）", 2.6, 2.2, 24.0, 0.9, size=12, bold=True, color="#1D4ED8")
    add_text(1, "3D Gaussian Splatting\n显式高斯实现 134 FPS 实时渲染", 2.6, 4.0, 19.5, 5.5, size=33, bold=True, color="#0F172A")
    add_text(1, "Kerbl, Kopanas, Leimkühler, Drettakis (Inria / MPI)\n零卡片边框 · 零密集表格 · 断言-证据结构重塑", 2.6, 10.6, 19.5, 2.8, size=16, color="#475569")
    add_line(1, 22.8, 3.6, 0.08, color="#E2E8F0", thick=1.0)
    add_text(1, "134", 22.8, 4.6, 9.2, 4.2, size=88, bold=True, color="#1D4ED8", align="center")
    add_text(1, "FPS @ 1080p\n相比 Mip-NeRF 360 提速 2,200×", 22.8, 9.2, 9.2, 2.6, size=16, bold=True, color="#475569", align="center")
    add_text(1, "Assertion-Evidence 学术范本 · 10 页 · 01 / 10", 2.6, 17.6, 28.0, 0.8, size=11, color="#64748B")

    slides_spec = [
        (2, "PROBLEM · 研究痛点",
         "传统隐式 NeRF 必须沿像素发射上百次 MLP 查询，导致单帧渲染慢至 16.7 秒（0.06 FPS）",
         "s02_nerf_bottleneck.png",
         "基线瓶颈：在 1080p 分辨率下反复查询神经网络，无法支撑任何实时漫游交互"),
        (3, "CORE IDEA · 核心突破",
         "抛弃隐式体渲染射线，直接用数百万个显式 3D 高斯椭球投影光栅化（Splatting）",
         "s03_explicit_splats.png",
         "核心直觉：从 Sparse SfM 点云起步，把“看不见的采样场”变成“可直接投影的显式彩雾”"),
        (4, "REPRESENTATION · 数学表示",
         "每个 3D 高斯基元仅用 4 个可解释物理属性描述：位置、协方差形状、透明度与球谐颜色",
         "s04_gaussian_anatomy.png",
         "关键工程巧思：将 Σ 分解为旋转四元数 R 与缩放 S（Σ = R S Sᵀ Rᵀ），天然保证优化半正定"),
        (5, "OPTIMIZATION · 自适应密度控制",
         "训练中动态执行克隆（Clone）、分裂（Split）与剪枝（Prune），自动贴合复杂几何细节",
         "s05_adaptive_density.png",
         "每 100 次迭代清理 α 低于阈值的透明冗余，既保住高频锐度又抑制漂浮伪影"),
        (6, "SYSTEM · 硬件友好的快速光栅器",
         "将屏幕切分为 16×16 图块并执行单次 GPU 全局基数排序，实现 O(N) 极速前向混合",
         "s06_tile_rasterizer.png",
         "Key = (Tile_ID | Depth)：一次排序完成全屏所有图块的由前向后精确 α 合成与早停"),
        (7, "MAIN RESULTS · 主结果（告别 7 列表格）",
         "在 Mip-NeRF 360 上匹配最高画质的同时，3DGS 渲染速度达到 134 FPS（提速 2,200×）",
         "s07_speed_quality_pareto.png",
         "数据集 Mip-NeRF 360 · 单张 A6000 1080p 实测：SSIM 0.815 与 LPIPS 0.214 均反超隐式基线"),
        (8, "EFFICIENCY · 训练效率与权衡",
         "单卡训练耗时从 48 小时锐减至 41 分钟（缩短 69×），代价是百兆级显存占用",
         "s08_training_time.png",
         "诚实呈现 Trade-off：显存平均约 734 MB（高于 MLP 权重），效率红利完全集中于推理阶段"),
        (9, "LIMITATIONS · 诚实的学术边界",
         "3DGS 仍在镜面高光反射、稀疏视角几何退化与显存压缩上面临开放边界",
         "s09_limitations.png",
         "顶级 Oral 不掩盖缺陷：明确边界反而为后续 4DGS 与高斯压缩工作指明方向")
    ]
    for idx, kicker, assertion, img_name, footer in slides_spec:
        add_assertion_slide(idx, kicker, assertion, img_name, footer)

    # Slide 10
    CMDS.append({"command": "add", "parent": "/", "type": "slide", "props": {"background": "#FAFBFD"}})
    add_text(10, "TAKEAWAYS & OPEN QUESTIONS · 非“谢谢聆听”终局", 2.6, 1.0, 22.0, 0.8, size=12, bold=True, color="#1D4ED8")
    add_text(10, "10 / 10", 28.5, 1.0, 3.0, 0.8, size=12, bold=True, color="#64748B", align="right")
    add_text(10, "带走三个核心洞察：显式表达重启实时辐射场", 2.6, 2.2, 28.8, 2.0, size=32, bold=True, color="#0F172A")
    add_line(10, 2.6, 4.4, 28.8, color="#1D4ED8", thick=2.0)

    points = [
        ("1. 表达决定上限", "用各向异性显式高斯替代盲目采样 MLP，直接消除空域计算浪费。"),
        ("2. 算法贴合硬件", "16×16 Tile 切分 + 单次基数排序，把 1080p 渲染从 16.7 秒压缩到 7 毫秒。"),
        ("3. 用清晰对比取代密集表格", "全套仅用 10 页、0 张卡片与 0 个复杂表格，每页结论 3 秒即可带走。")
    ]
    y_cursor = 5.4
    for title, desc in points:
        add_text(10, title, 2.6, y_cursor, 28.8, 1.55, size=24, bold=True, color="#1D4ED8")
        add_text(10, desc, 2.6, y_cursor + 1.3, 28.8, 1.4, size=17, color="#334155")
        y_cursor += 3.3

    add_text(10, "开源代码与项目页：repo-sam.inria.fr/fungraph/3d-gaussian-splatting  ·  欢迎讨论与提问",
             2.6, 17.4, 28.8, 0.9, size=13, bold=True, color="#64748B")

    # Reliable clean-slate idiom: close -> rm -> create -> batch -> close
    oc("close", str(OUT_PPTX), allow_fail=True)
    if OUT_PPTX.exists():
        OUT_PPTX.unlink()
    oc("create", str(OUT_PPTX))
    batch_file = OUT_PPTX.parent / "_batch_v2.json"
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
