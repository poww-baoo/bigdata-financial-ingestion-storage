#!/usr/bin/env python3
"""
Sinh toàn bộ 14 hình minh họa tối giản chuẩn học thuật ACM/IEEE (300 DPI) cho Báo cáo Cuối kỳ
và Thuyết minh Đề tài NCKHSV (Nhóm 4 — Đề tài C).

Nguyên tắc thiết kế tối giản:
  - Bảng màu đơn sắc hài hòa (2–3 tông Navy / Steel Blue / Cool Gray trên nền trắng).
  - TUYỆT ĐỐI KHÔNG dùng họa tiết gạch chéo / chấm bi (no hatch).
  - TUYỆT ĐỐI KHÔNG chèn hộp thoại chú thích dài dòng hay tiêu đề phụ rườm rà trong ảnh.
  - Khung viền mảnh sắc nét, nhãn ngắn gọn, dễ đọc khi in trắng đen lẫn màu.
"""

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches

VAULT = Path(__file__).resolve().parents[2]
OUT_DIR = VAULT / "99 - Đính kèm (Attachments)" / "clean_v2"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# Bảng màu học thuật tối giản (Monochrome Navy-Slate)
NAVY = "#1F4E79"       # Nhấn chính / Đề xuất / Tốt nhất
STEEL = "#5B8EC9"      # Phụ trợ / Trung gian
SOFT_BLUE = "#DCE7F5"  # Nền hộp nhấn nhẹ
LIGHT_GRAY = "#F2F4F7" # Nền hộp cơ sở
MID_GRAY = "#94A3B8"   # Cột đối chứng trung tính
DARK_GRAY = "#475569"  # Đường kẻ phụ / Nhãn phụ
TEXT = "#111827"       # Chữ chính
GRID = "#E5E7EB"       # Lưới mảnh

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "axes.edgecolor": "#374151",
    "axes.linewidth": 0.9,
    "text.color": TEXT,
    "axes.labelcolor": TEXT,
    "xtick.color": TEXT,
    "ytick.color": TEXT,
})


def style_axes(ax, grid_axis="y"):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    if grid_axis:
        ax.grid(axis=grid_axis, color=GRID, linestyle="-", linewidth=0.7, zorder=0)
    ax.set_axisbelow(True)


def draw_box(ax, x, y, w, h, title, sub="", fc="#FFFFFF", ec=NAVY, lw=1.1,
             title_size=9.5, sub_size=8.2, title_color=TEXT, bold=True):
    rect = mpatches.FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.02,rounding_size=0.08",
        facecolor=fc, edgecolor=ec, linewidth=lw, zorder=3
    )
    ax.add_patch(rect)
    if sub:
        ax.text(x + w / 2, y + h * 0.65, title, ha="center", va="center",
                fontsize=title_size, fontweight="bold" if bold else "normal",
                color=title_color, zorder=4)
        ax.text(x + w / 2, y + h * 0.28, sub, ha="center", va="center",
                fontsize=sub_size, color=DARK_GRAY, zorder=4)
    else:
        ax.text(x + w / 2, y + h / 2, title, ha="center", va="center",
                fontsize=title_size, fontweight="bold" if bold else "normal",
                color=title_color, zorder=4)


def arrow(ax, x1, y1, x2, y2, color="#374151", lw=1.1, style="-|>"):
    ax.annotate(
        "", xy=(x2, y2), xytext=(x1, y1),
        arrowprops=dict(arrowstyle=style, color=color, lw=lw, shrinkA=2, shrinkB=2),
        zorder=5
    )


def save_fig(fig, name):
    out_png = OUT_DIR / f"{name}.png"
    fig.savefig(out_png, dpi=300, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"[OK] {out_png.name}")


# -----------------------------------------------------------------------------
# Hình 2.1: Cây quyết định nén đệ quy BtrBlocks
# -----------------------------------------------------------------------------
def fig_2_1_btrblocks_tree():
    fig, ax = plt.subplots(figsize=(10.5, 5.6))
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 7.6)
    ax.axis("off")

    ax.text(7.0, 7.35, "Cây quyết định mã hóa đệ quy của BtrBlocks (độ sâu tối đa = 3)",
            ha="center", va="center", fontsize=11.5, fontweight="bold")

    # Nhóm 1: Double (trên)
    ax.text(0.4, 6.75, "Double", fontsize=9.5, fontweight="bold", color=NAVY)
    draw_box(ax, 6.0, 6.2, 2.0, 0.55, "Double", fc=NAVY, ec=NAVY, title_color="white")
    d_schemes = [
        (1.0, "Frequency", ["Bitmap", "Double"]),
        (3.4, "OneValue", []),
        (5.2, "RLE", ["Int", "Double"]),
        (7.5, "Dict", ["Int"]),
        (9.3, "Uncomp.", []),
        (11.2, "Pseudodec.", ["Double", "Int"]),
    ]
    for sx, sname, leaves in d_schemes:
        draw_box(ax, sx, 5.0, 1.55, 0.5, sname, fc=SOFT_BLUE, ec=NAVY, title_size=8.6)
        arrow(ax, 7.0, 6.2, sx + 0.775, 5.5, lw=0.9)
        if len(leaves) == 1:
            fc_l = LIGHT_GRAY if leaves[0] == "Bitmap" else "#FFFFFF"
            draw_box(ax, sx + 0.15, 4.05, 1.25, 0.42, leaves[0], fc=fc_l, ec=DARK_GRAY, title_size=8.2, bold=False)
            arrow(ax, sx + 0.775, 5.0, sx + 0.775, 4.47, lw=0.8)
        elif len(leaves) == 2:
            for k, lf in enumerate(leaves):
                lx = sx - 0.2 + k * 0.98
                fc_l = LIGHT_GRAY if lf == "Bitmap" else "#FFFFFF"
                draw_box(ax, lx, 4.05, 0.9, 0.42, lf, fc=fc_l, ec=DARK_GRAY, title_size=7.8, bold=False)
                arrow(ax, sx + 0.775, 5.0, lx + 0.45, 4.47, lw=0.8)

    # Đường phân cách nhẹ
    ax.plot([0.3, 13.7], [3.7, 3.7], color=GRID, lw=1.0)

    # Nhóm 2: String (trái dưới)
    ax.text(0.4, 3.35, "String", fontsize=9.5, fontweight="bold", color=NAVY)
    draw_box(ax, 2.5, 2.85, 1.8, 0.5, "String", fc=NAVY, ec=NAVY, title_color="white")
    s_schemes = [
        (0.4, "FSST", []),
        (1.85, "Dict+FSST", ["Int", "FSST"]),
        (3.65, "Dict", ["Int", "Raw"]),
        (5.35, "Uncomp.", []),
    ]
    for sx, sname, leaves in s_schemes:
        draw_box(ax, sx, 1.75, 1.3, 0.48, sname, fc=SOFT_BLUE, ec=NAVY, title_size=8.3)
        arrow(ax, 3.4, 2.85, sx + 0.65, 2.23, lw=0.9)
        for k, lf in enumerate(leaves):
            lx = sx - 0.12 + k * 0.78
            fc_l = LIGHT_GRAY if lf in ("FSST", "Raw") else "#FFFFFF"
            draw_box(ax, lx, 0.85, 0.72, 0.4, lf, fc=fc_l, ec=DARK_GRAY, title_size=7.8, bold=False)
            arrow(ax, sx + 0.65, 1.75, lx + 0.36, 1.25, lw=0.8)

    # Đường phân cách dọc nhẹ
    ax.plot([7.0, 7.0], [0.6, 3.55], color=GRID, lw=1.0)

    # Nhóm 3: Integer (phải dưới)
    ax.text(7.35, 3.35, "Integer", fontsize=9.5, fontweight="bold", color=NAVY)
    draw_box(ax, 9.6, 2.85, 1.8, 0.5, "Integer", fc=NAVY, ec=NAVY, title_color="white")
    i_schemes = [
        (7.35, "RLE", ["Int", "Int"]),
        (9.05, "FastPFOR", []),
        (10.55, "FastBP128", []),
        (12.15, "Dict", ["Int"]),
    ]
    for sx, sname, leaves in i_schemes:
        draw_box(ax, sx, 1.75, 1.35, 0.48, sname, fc=SOFT_BLUE, ec=NAVY, title_size=8.2)
        arrow(ax, 10.5, 2.85, sx + 0.675, 2.23, lw=0.9)
        if len(leaves) == 1:
            draw_box(ax, sx + 0.25, 0.85, 0.85, 0.4, leaves[0], fc="#FFFFFF", ec=DARK_GRAY, title_size=7.8, bold=False)
            arrow(ax, sx + 0.675, 1.75, sx + 0.675, 1.25, lw=0.8)
        elif len(leaves) == 2:
            for k, lf in enumerate(leaves):
                lx = sx - 0.05 + k * 0.75
                draw_box(ax, lx, 0.85, 0.68, 0.4, lf, fc="#FFFFFF", ec=DARK_GRAY, title_size=7.8, bold=False)
                arrow(ax, sx + 0.675, 1.75, lx + 0.34, 1.25, lw=0.8)

    # Chú giải tối giản 1 dòng
    leg = [
        mpatches.Patch(facecolor=NAVY, edgecolor=NAVY, label="Kiểu dữ liệu đầu vào"),
        mpatches.Patch(facecolor=SOFT_BLUE, edgecolor=NAVY, label="Lược đồ nén ứng viên"),
        mpatches.Patch(facecolor="#FFFFFF", edgecolor=DARK_GRAY, label="Đầu ra đệ quy tiếp"),
        mpatches.Patch(facecolor=LIGHT_GRAY, edgecolor=DARK_GRAY, label="Lá kết thúc"),
    ]
    ax.legend(handles=leg, loc="lower center", bbox_to_anchor=(0.5, -0.02),
              ncol=4, frameon=False, fontsize=8.5)
    save_fig(fig, "Hinh_2_1_BtrBlocks_CayNen")


# -----------------------------------------------------------------------------
# Hình 2.2: Thông lượng quét S3 & Chi phí BtrBlocks vs Parquet
# -----------------------------------------------------------------------------
def fig_2_2_btrblocks_s3():
    fig, ax = plt.subplots(figsize=(8.2, 4.8))
    style_axes(ax, grid_axis="both")

    pts = [
        ("BtrBlocks", 86.2, 10.31, "o", NAVY, 110, (-12, -18), "right"),
        ("Parquet + Zstd", 24.8, 5.88, "D", STEEL, 85, (0, 22), "center"),
        ("Parquet + Snappy", 33.2, 5.75, "^", STEEL, 90, (-8, -24), "right"),
        ("Parquet (không nén)", 52.6, 4.05, "s", MID_GRAY, 85, (10, 4), "left"),
    ]
    ax.axvline(91.0, color=DARK_GRAY, linestyle="--", linewidth=1.1, zorder=2)
    ax.text(92.2, 2.0, "Giới hạn S3 (~91 Gbps)", rotation=90, va="bottom",
            ha="left", fontsize=8.8, color=DARK_GRAY)

    for label, x, y, mk, col, sz, offset, ha in pts:
        ax.scatter(x, y, s=sz, marker=mk, color=col, edgecolor=TEXT, linewidth=0.9, zorder=4)
        ax.annotate(
            f"{label}\n({x:.1f} Gbps | {y:.2f} lượt/$)",
            xy=(x, y), xytext=offset, textcoords="offset points",
            ha=ha, va="center", fontsize=8.8,
            fontweight="bold" if label == "BtrBlocks" else "normal",
            color=NAVY if label == "BtrBlocks" else TEXT,
        )

    ax.set_xlim(0, 102)
    ax.set_ylim(0, 12.0)
    ax.set_xlabel("Thông lượng quét trên dữ liệu nén Tc (Gbps)", fontweight="bold")
    ax.set_ylabel("Số lượt quét S3 trên mỗi USD", fontweight="bold")
    ax.set_title("Thông lượng quét S3 và hiệu quả chi phí (Public BI, AWS c5n.18xlarge)",
                 fontsize=11, fontweight="bold", pad=10)
    save_fig(fig, "Hinh_2_2_BtrBlocks_S3Scan")


# -----------------------------------------------------------------------------
# Hình 2.3: Đường ống Medallion Delta Lake
# -----------------------------------------------------------------------------
def fig_2_3_delta_medallion():
    fig, ax = plt.subplots(figsize=(10.0, 3.8))
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 5.0)
    ax.axis("off")

    ax.text(7.0, 4.65, "Kiến trúc đường ống Medallion trên tầng bảng ACID Delta Lake",
            ha="center", va="center", fontsize=11.2, fontweight="bold")

    # Khung Delta Lake
    outer = mpatches.FancyBboxPatch(
        (3.15, 0.55), 7.65, 3.65,
        boxstyle="round,pad=0.05,rounding_size=0.1",
        facecolor=LIGHT_GRAY, edgecolor=NAVY, linewidth=1.1, zorder=1
    )
    ax.add_patch(outer)
    ax.text(6.97, 3.92, "Delta Lake — Tầng bảng giao dịch ACID (_delta_log)",
            ha="center", va="center", fontsize=9.2, fontweight="bold", color=NAVY)

    # Nguồn dữ liệu
    draw_box(ax, 0.3, 2.75, 2.2, 0.9, "Dữ liệu luồng", "Kafka / Streaming", fc="#FFFFFF", ec=DARK_GRAY)
    draw_box(ax, 0.3, 1.25, 2.2, 0.9, "Dữ liệu lô", "Batch / ERP / CSV", fc="#FFFFFF", ec=DARK_GRAY)

    # 3 tầng Medallion
    draw_box(ax, 3.5, 1.95, 2.0, 1.1, "Bronze", "Dữ liệu thô gốc", fc="#FFFFFF", ec=NAVY, sub_size=7.6)
    draw_box(ax, 6.0, 1.95, 2.0, 1.1, "Silver", "Làm sạch & lọc", fc=SOFT_BLUE, ec=NAVY, sub_size=7.6)
    draw_box(ax, 8.5, 1.95, 2.0, 1.1, "Gold", "Tổng hợp đặc trưng", fc=NAVY, ec=NAVY, title_color="white", sub_size=7.4)
    ax.patches[-1].set_zorder(3)
    for t in ax.texts[-1:]:
        t.set_color("#E2E8F0")

    # Dải tính năng dưới đáy khung
    draw_box(ax, 3.45, 0.8, 7.1, 0.65,
             "OCC  |  Data Skipping  |  Z-Order  |  Time Travel  |  Object Storage",
             fc="#FFFFFF", ec=STEEL, lw=0.9, title_size=7.8, bold=False)

    # Đích sử dụng
    draw_box(ax, 11.3, 2.75, 2.45, 0.9, "Phân tích BI / SQL", "Spark / DuckDB", fc="#FFFFFF", ec=DARK_GRAY, title_size=8.8)
    draw_box(ax, 11.3, 1.25, 2.45, 0.9, "Học máy (ML/AI)", "Huấn luyện mô hình", fc="#FFFFFF", ec=DARK_GRAY, title_size=8.8)

    arrow(ax, 2.5, 3.2, 3.5, 2.65)
    arrow(ax, 2.5, 1.7, 3.5, 2.35)
    arrow(ax, 5.5, 2.5, 6.0, 2.5)
    arrow(ax, 8.0, 2.5, 8.5, 2.5)
    arrow(ax, 10.5, 2.65, 11.3, 3.2)
    arrow(ax, 10.5, 2.35, 11.3, 1.7)

    save_fig(fig, "Hinh_2_3_DeltaLake_Medallion")


# -----------------------------------------------------------------------------
# Hình 2.4: Thời gian thực thi TPC-DS 1 TB (Delta Lake)
# -----------------------------------------------------------------------------
def fig_2_4_delta_tpcds():
    fig, ax = plt.subplots(figsize=(7.6, 4.4))
    style_axes(ax, grid_axis="y")

    systems = ["Databricks\nDelta Lake", "Databricks\nParquet", "3rd-Party\nSpark Parquet", "3rd-Party\nPresto Parquet"]
    vals = [0.93, 0.99, 1.44, 3.76]
    cols = [NAVY, STEEL, MID_GRAY, MID_GRAY]

    bars = ax.bar(systems, vals, color=cols, edgecolor=TEXT, linewidth=0.8, width=0.5, zorder=3)
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, v + 0.08, f"{v:.2f} giờ",
                ha="center", va="bottom", fontsize=9.5, fontweight="bold")

    ax.set_ylim(0, 4.35)
    ax.set_ylabel("Thời gian chạy TPC-DS 1 TB (giờ)", fontweight="bold")
    ax.set_title("Thời gian thực thi TPC-DS 1 TB Power Test (thấp hơn tốt hơn)",
                 fontsize=10.8, fontweight="bold", pad=10)
    save_fig(fig, "Hinh_2_4_DeltaLake_TPCDS")


# -----------------------------------------------------------------------------
# Hình 2.5: Hệ số tăng tốc & Tiết kiệm thời gian Delta Lake
# -----------------------------------------------------------------------------
def fig_2_5_delta_speedup():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.2))
    systems = ["Presto\n(Mốc 1,0×)", "3rd-Party\nSpark", "Databricks\nParquet", "Databricks\nDelta Lake"]
    durations = [3.76, 1.44, 0.99, 0.93]
    speedups = [3.76 / d for d in durations]
    saved = [(1 - d / 3.76) * 100 for d in durations]
    cols = [MID_GRAY, MID_GRAY, STEEL, NAVY]

    style_axes(ax1, "y")
    b1 = ax1.bar(systems, speedups, color=cols, edgecolor=TEXT, linewidth=0.8, width=0.52, zorder=3)
    ax1.axhline(1.0, color=DARK_GRAY, linestyle="--", linewidth=0.9, zorder=2)
    for b, v in zip(b1, speedups):
        ax1.text(b.get_x() + b.get_width() / 2, v + 0.1, f"{v:.2f}×",
                 ha="center", va="bottom", fontsize=9.2, fontweight="bold")
    ax1.set_ylim(0, 4.7)
    ax1.set_ylabel("Hệ số tăng tốc (×)", fontweight="bold")
    ax1.set_title("(a) Hệ số tăng tốc so với Presto", fontsize=10.2, fontweight="bold")

    style_axes(ax2, "y")
    b2 = ax2.bar(systems, saved, color=cols, edgecolor=TEXT, linewidth=0.8, width=0.52, zorder=3)
    for b, v in zip(b2, saved):
        lbl = "0,0%" if v == 0 else f"−{v:.1f}%"
        ax2.text(b.get_x() + b.get_width() / 2, v + 2.2, lbl,
                 ha="center", va="bottom", fontsize=9.2, fontweight="bold")
    ax2.set_ylim(0, 92)
    ax2.set_ylabel("Thời gian tiết kiệm (%)", fontweight="bold")
    ax2.set_title("(b) Tỷ lệ thời gian cắt giảm", fontsize=10.2, fontweight="bold")

    fig.suptitle("Hiệu quả tăng tốc và tiết kiệm thời gian của Delta Lake (TPC-DS 1 TB)",
                 fontsize=11, fontweight="bold", y=1.02)
    fig.tight_layout()
    save_fig(fig, "Hinh_2_5_DeltaLake_Speedup")


# -----------------------------------------------------------------------------
# Hình 2.6: Kiến trúc Photon tích hợp trong Databricks Runtime
# -----------------------------------------------------------------------------
def fig_2_6_photon_arch():
    fig, ax = plt.subplots(figsize=(10.2, 4.8))
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 6.5)
    ax.axis("off")

    ax.text(7.0, 6.2, "Kiến trúc động cơ vector hóa Photon tích hợp trong Databricks Runtime",
            ha="center", va="center", fontsize=11.2, fontweight="bold")

    # Khung Runtime
    rt = mpatches.FancyBboxPatch(
        (0.5, 2.25), 13.0, 3.55,
        boxstyle="round,pad=0.05,rounding_size=0.1",
        facecolor=LIGHT_GRAY, edgecolor=DARK_GRAY, linewidth=1.0, zorder=1
    )
    ax.add_patch(rt)
    ax.text(7.0, 5.55, "Databricks Runtime (Apache Spark)", ha="center", va="center",
            fontsize=9.5, fontweight="bold", color=TEXT)

    # Driver
    draw_box(ax, 0.9, 2.55, 3.3, 2.65, "", fc="#FFFFFF", ec=DARK_GRAY, lw=0.9)
    ax.text(2.55, 4.98, "Driver", ha="center", va="center", fontsize=9.2, fontweight="bold")
    draw_box(ax, 1.15, 3.9, 2.8, 0.72, "Task Scheduler", fc=LIGHT_GRAY, ec=DARK_GRAY, title_size=8.6, bold=False)
    draw_box(ax, 1.15, 2.85, 2.8, 0.72, "Catalyst Optimizer", fc=LIGHT_GRAY, ec=DARK_GRAY, title_size=8.6, bold=False)
    arrow(ax, 2.55, 3.57, 2.55, 3.9, lw=0.9)

    # Executor
    draw_box(ax, 4.7, 2.55, 3.5, 2.65, "", fc="#FFFFFF", ec=DARK_GRAY, lw=0.9)
    ax.text(6.45, 4.98, "Executor (JVM)", ha="center", va="center", fontsize=9.2, fontweight="bold")
    draw_box(ax, 4.95, 3.9, 1.35, 0.72, "CPU 0", fc=LIGHT_GRAY, ec=DARK_GRAY, title_size=8.5, bold=False)
    draw_box(ax, 6.55, 3.9, 1.4, 0.72, "Photon C++", fc=NAVY, ec=NAVY, title_color="white", title_size=8.5)
    draw_box(ax, 4.95, 2.85, 1.35, 0.72, "CPU 2", fc=LIGHT_GRAY, ec=DARK_GRAY, title_size=8.5, bold=False)
    draw_box(ax, 6.55, 2.85, 1.4, 0.72, "CPU 3", fc=LIGHT_GRAY, ec=DARK_GRAY, title_size=8.5, bold=False)
    arrow(ax, 3.95, 4.26, 4.95, 4.26, lw=0.9)
    ax.annotate(
        "", xy=(7.25, 4.62), xytext=(3.95, 4.48),
        arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1.0, connectionstyle="arc3,rad=-0.18", shrinkA=2, shrinkB=2),
        zorder=5
    )

    # Chi tiết Photon Pipeline
    draw_box(ax, 8.75, 2.55, 4.4, 2.65, "", fc=SOFT_BLUE, ec=NAVY, lw=1.2)
    ax.text(10.95, 4.98, "Nhân thực thi Photon (SIMD)", ha="center", va="center",
            fontsize=9.2, fontweight="bold", color=NAVY)
    draw_box(ax, 9.05, 4.15, 3.8, 0.52, "Vectorized Hash Join", fc="#FFFFFF", ec=NAVY, title_size=8.3)
    draw_box(ax, 9.05, 3.45, 3.8, 0.52, "Filter (Position List / Adaptive)", fc="#FFFFFF", ec=NAVY, title_size=8.1)
    draw_box(ax, 9.05, 2.75, 3.8, 0.52, "FileScan (Zero-copy JNI ~23 ns)", fc="#FFFFFF", ec=NAVY, title_size=8.0)
    arrow(ax, 10.95, 3.27, 10.95, 3.45, color=NAVY, lw=0.9)
    arrow(ax, 10.95, 3.97, 10.95, 4.15, color=NAVY, lw=0.9)
    arrow(ax, 7.95, 4.26, 8.75, 4.26, color=NAVY, lw=1.2)

    # Dưới đáy: Truy vấn & Delta Lake
    draw_box(ax, 0.5, 0.45, 5.8, 1.2, "Truy vấn SQL / DataFrame", "Spark SQL API", fc="#FFFFFF", ec=DARK_GRAY)
    draw_box(ax, 7.7, 0.45, 5.8, 1.2, "Delta Lake & Apache Parquet", "Cloud Object Storage (S3 / ADLS / GCS)",
             fc=SOFT_BLUE, ec=NAVY)

    arrow(ax, 2.55, 1.65, 2.55, 2.85, lw=1.1)
    arrow(ax, 10.95, 1.65, 10.95, 2.75, color=NAVY, lw=1.2)

    save_fig(fig, "Hinh_2_6_Photon_Arch")


# -----------------------------------------------------------------------------
# Hình 2.7: Tác động Adaptive Join Compaction (TPC-DS Q24)
# -----------------------------------------------------------------------------
def fig_2_7_photon_q24():
    fig, ax = plt.subplots(figsize=(7.2, 4.2))
    style_axes(ax, "y")

    labels = ["DBR\n(Spark Code-Gen)", "Photon\n(Không Compaction)", "Photon\n(Adaptive Compaction)"]
    vals = [118, 120, 76]
    cols = [MID_GRAY, STEEL, NAVY]

    bars = ax.bar(labels, vals, color=cols, edgecolor=TEXT, linewidth=0.8, width=0.48, zorder=3)
    ax.axhline(118, color=DARK_GRAY, linestyle="--", linewidth=0.9, zorder=2)
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, v + 2.5, f"{v} giây",
                ha="center", va="bottom", fontsize=9.5, fontweight="bold")

    ax.set_ylim(0, 142)
    ax.set_ylabel("Thời gian thực thi Q24 (giây)", fontweight="bold")
    ax.set_title("Hiệu quả Adaptive Join Compaction trên TPC-DS Q24 (cụm 16 nút)",
                 fontsize=10.6, fontweight="bold", pad=10)
    save_fig(fig, "Hinh_2_7_Photon_Q24")


# -----------------------------------------------------------------------------
# Hình 2.8: Kiến trúc tích hợp FeathrPO
# -----------------------------------------------------------------------------
def fig_2_8_feathrpo_arch():
    fig, ax = plt.subplots(figsize=(10.0, 4.5))
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 6.2)
    ax.axis("off")

    ax.text(7.0, 5.9, "Kiến trúc tích hợp các mô-đun tối ưu của FeathrPO trong Feathr",
            ha="center", va="center", fontsize=11.2, fontweight="bold")

    # Registry trên cùng
    draw_box(ax, 0.5, 4.55, 13.0, 0.95, "Feature Registry (Kho đăng ký đặc trưng)",
             "Purview / SQL Metadata", fc=LIGHT_GRAY, ec=DARK_GRAY)

    # Trái: Client
    draw_box(ax, 0.5, 2.35, 2.2, 1.65, "Python SDK", "Người dùng ML", fc=LIGHT_GRAY, ec=DARK_GRAY)

    # Giữa trên: Layout Selector + Client
    draw_box(ax, 3.25, 2.35, 3.1, 1.65, "", fc="#FFFFFF", ec=DARK_GRAY, lw=0.9)
    draw_box(ax, 3.45, 3.22, 2.7, 0.62, "Data Layout Selector", "BIP + KLL (Mới)",
             fc=NAVY, ec=NAVY, title_color="white", title_size=8.6, sub_size=7.6)
    ax.texts[-1].set_color("#E2E8F0")
    draw_box(ax, 3.45, 2.48, 2.7, 0.6, "Feathr Client", fc=LIGHT_GRAY, ec=DARK_GRAY, title_size=8.6)

    # Giữa dưới: Spark Runtime
    draw_box(ax, 3.25, 0.55, 6.5, 1.35, "", fc="#FFFFFF", ec=DARK_GRAY, lw=0.9)
    ax.text(6.5, 0.74, "Apache Spark Runtime", ha="center", va="center", fontsize=8.5, fontweight="bold", color=DARK_GRAY)
    draw_box(ax, 3.45, 1.0, 2.0, 0.72, "Reuse Optimizer", "Semijoin (Mới)",
             fc=NAVY, ec=NAVY, title_color="white", title_size=8.3, sub_size=7.4)
    ax.texts[-1].set_color("#E2E8F0")
    draw_box(ax, 5.65, 1.0, 1.8, 0.72, "Logical Plan", fc=LIGHT_GRAY, ec=DARK_GRAY, title_size=8.3)
    draw_box(ax, 7.65, 1.0, 1.9, 0.72, "Physical Plan", fc=LIGHT_GRAY, ec=DARK_GRAY, title_size=8.3)

    # Phải: Stores
    draw_box(ax, 10.4, 2.45, 3.1, 1.5, "Offline Stores", "Blob / Data Lake", fc=LIGHT_GRAY, ec=DARK_GRAY)
    draw_box(ax, 10.4, 0.55, 3.1, 1.35, "Online Stores", "Redis / Cosmos DB", fc=LIGHT_GRAY, ec=DARK_GRAY)

    arrow(ax, 4.8, 4.0, 4.8, 4.55, style="<->")
    arrow(ax, 2.7, 3.15, 3.25, 3.15)
    arrow(ax, 4.45, 2.35, 4.45, 1.75, style="<->")
    arrow(ax, 6.35, 3.2, 10.4, 3.2, style="<->")
    arrow(ax, 5.45, 1.36, 5.65, 1.36)
    arrow(ax, 7.45, 1.36, 7.65, 1.36)
    arrow(ax, 9.55, 1.45, 10.4, 2.65)
    arrow(ax, 9.55, 1.2, 10.4, 1.2)

    leg = [
        mpatches.Patch(facecolor=NAVY, edgecolor=NAVY, label="Mô-đun mới của FeathrPO"),
        mpatches.Patch(facecolor=LIGHT_GRAY, edgecolor=DARK_GRAY, label="Thành phần gốc của Feathr"),
    ]
    ax.legend(handles=leg, loc="lower center", bbox_to_anchor=(0.5, -0.05), ncol=2, frameon=False, fontsize=8.6)
    save_fig(fig, "Hinh_2_8_FeathrPO_Arch")


# -----------------------------------------------------------------------------
# Hình 2.9: Hệ số cải thiện FeathrPO (KHÔNG HATCH, 4 sắc xanh-xám đơn sắc)
# -----------------------------------------------------------------------------
def fig_2_9_feathrpo_speedup():
    fig, ax = plt.subplots(figsize=(9.0, 4.6))
    style_axes(ax, "y")

    methods = ["Feathr ZipPartition\n(Cloud)", "Early-stop Sort Merge\n(Local)", "Union Merge\n(Local)"]
    uc7 = [1.80, 1.32, 1.58]
    uc10 = [3.00, 2.02, 2.50]
    favorita = [1.56, 1.40, 1.90]
    ecom = [1.96, 1.54, 1.98]

    x = np.arange(len(methods))
    w = 0.18
    series = [
        ("TPCx-AI UC10 (SF10)", uc10, NAVY, -1.5 * w),
        ("Kaggle-eCommerce", ecom, STEEL, -0.5 * w),
        ("TPCx-AI UC7 (SF10)", uc7, "#93B5DC", 0.5 * w),
        ("Kaggle-Favorita", favorita, "#CBD5E1", 1.5 * w),
    ]
    for lbl, vals, col, dx in series:
        bars = ax.bar(x + dx, vals, w, label=lbl, color=col, edgecolor=TEXT, linewidth=0.7, zorder=3)
        for b, v in zip(bars, vals):
            ax.text(b.get_x() + b.get_width() / 2, v + 0.05, f"{v:.2f}×",
                    ha="center", va="bottom", fontsize=8.0, fontweight="bold")

    ax.axhline(1.0, color=DARK_GRAY, linestyle="--", linewidth=0.9, label="Mốc cơ sở (1,0×)", zorder=2)
    ax.set_xticks(x)
    ax.set_xticklabels(methods, fontweight="bold")
    ax.set_ylim(0, 3.55)
    ax.set_ylabel("Hệ số cải thiện (×)", fontweight="bold")
    ax.set_title("Hệ số cải thiện hiệu năng PIT Join của FeathrPO trên 4 tập dữ liệu",
                 fontsize=10.8, fontweight="bold", pad=10)
    ax.legend(ncol=3, loc="upper right", frameon=False, fontsize=8.4)
    save_fig(fig, "Hinh_2_9_FeathrPO_Speedup")


# -----------------------------------------------------------------------------
# Hình 2.10: Mô hình ước lượng độ trễ AUTOTUNE (tf.data)
# -----------------------------------------------------------------------------
def fig_2_10_tfdata_autotune():
    fig, ax = plt.subplots(figsize=(9.5, 5.4))
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 8.2)
    ax.axis("off")

    ax.text(7.0, 7.9, "Mô hình duyệt hai chiều ước lượng độ trễ của AUTOTUNE (tf.data)",
            ha="center", va="center", fontsize=11.2, fontweight="bold")

    ax.text(2.4, 7.35, "Tốc độ tiêu thụ y (calls/s)", ha="center", fontsize=9.2, fontweight="bold", color=NAVY)
    ax.text(6.8, 7.35, "Cây toán tử Iterator", ha="center", fontsize=9.2, fontweight="bold", color=TEXT)
    ax.text(11.15, 7.35, "Độ trễ đầu ra (ms)", ha="center", fontsize=9.2, fontweight="bold", color=NAVY)

    nodes = [
        (6.2, "data consumer", "Yêu cầu mỗi 10 ms", "y = 100", "Gửi tới GPU/TPU", LIGHT_GRAY, DARK_GRAY),
        (5.0, "prefetch (bất đồng bộ)", "buffer n = 2", "y = 100", "36,5 × p_empty = 27,0 ms", SOFT_BLUE, NAVY),
        (3.8, "batch (đồng bộ)", "batch = 10, self = 1 ms", "y = 1000", "10 × 3,55 + 1 = 36,5 ms", "#FFFFFF", DARK_GRAY),
        (2.6, "map (bất đồng bộ)", "p = 5, buffer n = 5", "y = 1000", "4,55 × p_empty = 3,55 ms", SOFT_BLUE, NAVY),
        (1.4, "interleave (bất đồng bộ)", "p = 1, n = 1, cycle = 2", "y = 500", "5,0 × p_empty = 4,15 ms", SOFT_BLUE, NAVY),
        (0.25, "from_file (nguồn đọc)", "Đọc gốc = 5 ms", "—", "5,0 ms", LIGHT_GRAY, DARK_GRAY),
    ]
    for cy, name, sub, left_txt, right_txt, fc, ec in nodes:
        draw_box(ax, 4.7, cy, 4.2, 0.8, name, sub, fc=fc, ec=ec, title_size=9.0, sub_size=8.0)
        ax.text(2.4, cy + 0.4, left_txt, ha="center", va="center", fontsize=8.8, color=TEXT)
        ax.text(11.15, cy + 0.4, right_txt, ha="center", va="center", fontsize=8.2,
                fontweight="bold" if "ms" in right_txt else "normal", color=NAVY if "p_empty" in right_txt else TEXT)

    for i in range(len(nodes) - 1):
        arrow(ax, 6.8, nodes[i + 1][0] + 0.8, 6.8, nodes[i][0], lw=1.0)

    # Hai mũi tên duyệt mảnh gọn
    arrow(ax, 0.8, 6.8, 0.8, 0.7, color=STEEL, lw=1.5)
    ax.text(0.45, 3.75, "Duyệt xuống", rotation=90, ha="center", va="center", fontsize=8.6, color=STEEL, fontweight="bold")
    arrow(ax, 13.3, 0.7, 13.3, 6.8, color=NAVY, lw=1.5)
    ax.text(13.65, 3.75, "Duyệt lên", rotation=90, ha="center", va="center", fontsize=8.6, color=NAVY, fontweight="bold")

    save_fig(fig, "Hinh_2_10_tfdata_Autotune")


# -----------------------------------------------------------------------------
# Hình 2.11: Tăng tốc MLPerf (tf.data) — KHÔNG HATCH, KHÔNG CALLOUT BOX
# -----------------------------------------------------------------------------
def fig_2_11_tfdata_mlperf():
    fig, ax = plt.subplots(figsize=(9.2, 4.6))
    style_axes(ax, "y")

    models = ["ResNet-50\n(ImageNet)", "SSD\n(COCO)", "Mask-RCNN\n(COCO)", "GNMT\n(WMT16)", "Transformer\n(WMT17)"]
    par = [10.4, 17.9, 3.1, 1.4, 2.0]
    exp = [20.8, 21.9, 4.3, 1.6, 2.0]
    auto = [21.0, 22.0, 4.4, 1.5, 2.0]

    x = np.arange(len(models))
    w = 0.25
    for lbl, vals, col, dx in [
        ("Song song hóa thủ công", par, "#CBD5E1", -w),
        ("Chuyên gia chỉnh tay", exp, STEEL, 0),
        ("Tự động AUTOTUNE", auto, NAVY, w),
    ]:
        bars = ax.bar(x + dx, vals, w, label=lbl, color=col, edgecolor=TEXT, linewidth=0.7, zorder=3)
        for b, v in zip(bars, vals):
            ax.text(b.get_x() + b.get_width() / 2, v + 0.35, f"{v:.1f}×",
                    ha="center", va="bottom", fontsize=8.0, fontweight="bold")

    ax.axhline(1.0, color=DARK_GRAY, linestyle="--", linewidth=0.9, label="Tuần tự (1,0×)", zorder=2)
    ax.axvline(2.5, color=GRID, linestyle="-", linewidth=1.2, zorder=1)
    ax.text(1.0, 24.5, "Thị giác máy tính", ha="center", fontsize=9.0, color=DARK_GRAY, fontweight="bold")
    ax.text(3.5, 24.5, "Xử lý ngôn ngữ", ha="center", fontsize=9.0, color=DARK_GRAY, fontweight="bold")

    ax.set_xticks(x)
    ax.set_xticklabels(models, fontweight="bold")
    ax.set_ylim(0, 26.5)
    ax.set_ylabel("Hệ số tăng tốc hội tụ đầu-cuối (×)", fontweight="bold")
    ax.set_title("Hệ số tăng tốc huấn luyện của tf.data trên bộ chuẩn MLPerf (8×TPUv3)",
                 fontsize=10.8, fontweight="bold", pad=10)
    ax.legend(ncol=4, loc="upper center", bbox_to_anchor=(0.5, -0.15), frameon=False, fontsize=8.6)
    save_fig(fig, "Hinh_2_11_tfdata_MLPerf")


# -----------------------------------------------------------------------------
# Hình 3.1 (MỚI — Tối giản): Kiến trúc đề xuất OpenML-LakeOpt 5 tầng mã nguồn mở
# -----------------------------------------------------------------------------
def fig_3_1_openml_lakeopt_arch():
    fig, ax = plt.subplots(figsize=(10.2, 6.2))
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 9.0)
    ax.axis("off")

    ax.text(7.0, 8.65, "Kiến trúc khung tối ưu hóa xuyên tầng mã nguồn mở OpenML-LakeOpt",
            ha="center", va="center", fontsize=11.5, fontweight="bold")

    # Đỉnh: Ứng dụng ML
    draw_box(ax, 1.0, 7.55, 8.8, 0.72, "Huấn luyện mô hình phát hiện gian lận (LightGBM / XGBoost / MLP)",
             fc=NAVY, ec=NAVY, title_color="white", title_size=9.3)

    # 5 tầng xếp chồng tối giản
    layers = [
        (6.25, "Tầng 5: Đường ống nạp ML", "tf.data (AUTOTUNE, prefetch) + Bộ nhớ đệm chia sẻ liên tác vụ", SOFT_BLUE, NAVY),
        (5.00, "Tầng 4: Feature Store tối ưu", "Point-in-Time Join (t_feat ≤ t_obs), Semijoin & Tái sử dụng delta", "#FFFFFF", NAVY),
        (3.75, "Tầng 3: Thực thi vector hóa", "DuckDB (C++/SIMD) + Trao đổi không sao chép Apache Arrow", SOFT_BLUE, NAVY),
        (2.50, "Tầng 2: Bảng giao dịch ACID", "Delta Lake (_delta_log, Phân vùng thời gian, Z-Order, Time Travel)", "#FFFFFF", NAVY),
        (1.25, "Tầng 1: Định dạng tệp cột", "Parquet nén nhẹ (Zstd/Snappy/Dict/RLE) + Đẩy phép chiếu & lọc sớm", SOFT_BLUE, NAVY),
    ]
    for cy, title, sub, fc, ec in layers:
        draw_box(ax, 1.0, cy, 8.8, 0.92, title, sub, fc=fc, ec=ec, title_size=9.3, sub_size=8.3)

    # Đáy: Object Store
    draw_box(ax, 1.0, 0.25, 8.8, 0.65, "Lưu trữ đối tượng chuẩn S3: MinIO (PaySim 6,36M & TPCx-AI UC10)",
             fc=LIGHT_GRAY, ec=DARK_GRAY, title_size=9.0)

    # Mũi tên dòng dữ liệu đi lên
    for y_from, y_to in [(0.9, 1.25), (2.17, 2.5), (3.42, 3.75), (4.67, 5.0), (5.92, 6.25), (7.17, 7.55)]:
        arrow(ax, 5.4, y_from, 5.4, y_to, color=NAVY, lw=1.2)

    # Trụ phản hồi ngữ nghĩa xuyên tầng (khớp 1-1 với từng tầng bên trái)
    draw_box(ax, 10.55, 1.25, 2.95, 5.92, "", fc=LIGHT_GRAY, ec=NAVY, lw=1.2)
    ax.text(12.025, 6.72, "Gợi ý ngữ nghĩa\nxuyên tầng (H)\n& Chia sẻ cache", ha="center", va="center",
            fontsize=8.8, fontweight="bold", color=NAVY)

    hints = [
        (5.46, "Trích xuất cột dùng,\nkhóa & cửa sổ thời gian"),
        (4.21, "Chạy PIT Join SQL &\nArrow Zero-copy"),
        (2.96, "Căn chỉnh phân vùng\n& Z-Order Delta Lake"),
        (1.71, "Đẩy phép chiếu &\nlọc sớm tệp Parquet"),
    ]
    for hy, htxt in hints:
        draw_box(ax, 10.75, hy - 0.36, 2.55, 0.72, htxt, fc="#FFFFFF", ec=STEEL, lw=0.8, title_size=7.9, bold=False)

    # Mũi tên hai chiều ở Tầng 5 (trích xuất H & chia sẻ cache), đi vào từ Tầng 4, truyền xuống Tầng 3-2-1
    arrow(ax, 9.8, 6.82, 10.55, 6.82, color=NAVY, lw=1.1)
    arrow(ax, 10.55, 6.56, 9.8, 6.56, color=NAVY, lw=1.1)
    arrow(ax, 9.8, 5.46, 10.55, 5.46, color=NAVY, lw=1.1)
    arrow(ax, 10.55, 4.21, 9.8, 4.21, color=NAVY, lw=1.1)
    arrow(ax, 10.55, 2.96, 9.8, 2.96, color=NAVY, lw=1.1)
    arrow(ax, 10.55, 1.71, 9.8, 1.71, color=NAVY, lw=1.1)

    save_fig(fig, "Hinh_3_1_OpenML_LakeOpt_Arch")


# -----------------------------------------------------------------------------
# Hình 3.2 (MỚI — Tối giản): Giao thức kiểm chứng 5 bước tăng dần (Ablation)
# -----------------------------------------------------------------------------
def fig_3_2_ablation_protocol():
    fig, ax = plt.subplots(figsize=(10.5, 3.6))
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 4.8)
    ax.axis("off")

    ax.text(7.0, 4.45, "Giao thức kiểm chứng đầu-cuối 5 bước tăng dần (PaySim 6,36M & TPCx-AI UC10)",
            ha="center", va="center", fontsize=10.8, fontweight="bold")

    steps = [
        ("B0", "Cơ sở (1,0×)", "Spark + Parquet thô", LIGHT_GRAY, DARK_GRAY, TEXT),
        ("S1", "+ Tầng 1", "Nén cột & Lọc sớm", "#FFFFFF", NAVY, TEXT),
        ("S2", "+ Tầng 2", "Delta ACID + Z-Order", "#FFFFFF", NAVY, TEXT),
        ("S3", "+ Tầng 3", "DuckDB + Arrow", SOFT_BLUE, NAVY, TEXT),
        ("S4", "+ Tầng 4", "PIT Join + Semijoin", SOFT_BLUE, NAVY, TEXT),
        ("S5", "+ Tầng 5", "tf.data + Cache", NAVY, NAVY, "white"),
    ]
    w, gap = 1.92, 0.35
    x0 = 0.35
    for idx, (code, title, sub, fc, ec, tcol) in enumerate(steps):
        x = x0 + idx * (w + gap)
        draw_box(ax, x, 1.9, w, 1.75, f"{code}: {title}", sub, fc=fc, ec=ec,
                 title_color=tcol, title_size=8.4, sub_size=7.2)
        if tcol == "white":
            ax.texts[-1].set_color("#E2E8F0")
        if idx < len(steps) - 1:
            arrow(ax, x + w, 2.77, x + w + gap, 2.77, color=NAVY, lw=1.1)

    # Dải tiêu chí đo đạc dưới đáy (2 dòng gọn, không tràn viền)
    draw_box(ax, 0.35, 0.35, 13.27, 1.05,
             "Quy trình đo chuẩn hóa (≥ 5 lần lặp độc lập, tách biệt Cold Cache / Warm Cache)",
             "Chỉ số đánh giá: Trung vị & P95  |  Thông lượng I/O  |  CPU/RAM  |  0% Data Leakage  |  PR-AUC & F1-Score",
             fc=LIGHT_GRAY, ec=DARK_GRAY, lw=0.9, title_size=8.5, sub_size=8.1, bold=True)

    save_fig(fig, "Hinh_3_2_Ablation_Protocol")


# -----------------------------------------------------------------------------
# Hình 3.3: Tổng hợp định lượng 5 công trình (KHÔNG HATCH, 2 màu tối giản)
# -----------------------------------------------------------------------------
def fig_3_3_tong_hop_5tang():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.8, 4.6), sharey=True)

    labels = [
        "Tầng 5: tf.data (MLPerf đỉnh*)",
        "Tầng 5: tf.data (MLPerf TB)",
        "Tầng 4: FeathrPO (UC10*)",
        "Tầng 3: Photon (TPC-H TB)",
        "Tầng 3: Photon (Q24)",
        "Tầng 2: Delta Lake (TPC-DS)",
        "Tầng 1: BtrBlocks (Public BI)",
    ]
    speedups = [21.0, 7.0, 3.0, 4.0, 1.55, 1.55, 2.22]
    saved = [(1 - 1 / s) * 100 for s in speedups]
    is_upper = [True, False, True, False, False, False, False]
    cols = [STEEL if u else NAVY for u in is_upper]

    y = np.arange(len(labels))

    style_axes(ax1, "x")
    ax1.barh(y, speedups, color=cols, edgecolor=TEXT, linewidth=0.7, height=0.58, zorder=3)
    ax1.set_xscale("log")
    ax1.axvline(1.0, color=DARK_GRAY, linestyle="--", linewidth=0.9, zorder=2)
    ax1.set_xticks([1, 2, 4, 10, 20, 40])
    ax1.set_xticklabels(["1×", "2×", "4×", "10×", "20×", "40×"])
    ax1.set_xlim(0.85, 50)
    for yi, s in zip(y, speedups):
        ax1.text(s * 1.09, yi, f"{s:.2f}×", va="center", ha="left", fontsize=8.6, fontweight="bold")
    ax1.set_yticks(y)
    ax1.set_yticklabels(labels, fontsize=8.8)
    ax1.set_xlabel("Hệ số tăng tốc (thang logarit)", fontweight="bold")
    ax1.set_title("(a) Hệ số cải thiện riêng từng tầng", fontsize=10.2, fontweight="bold")

    style_axes(ax2, "x")
    ax2.barh(y, saved, color=cols, edgecolor=TEXT, linewidth=0.7, height=0.58, zorder=3)
    ax2.set_xlim(0, 114)
    for yi, p in zip(y, saved):
        ax2.text(p + 1.8, yi, f"−{p:.1f}%", va="center", ha="left", fontsize=8.6, fontweight="bold")
    ax2.set_xlabel("Tỷ lệ thời gian cắt giảm (%)", fontweight="bold")
    ax2.set_title("(b) Thời gian thực thi tiết kiệm tương ứng", fontsize=10.2, fontweight="bold")

    leg = [
        mpatches.Patch(facecolor=NAVY, edgecolor=TEXT, label="Giá trị trung bình / đại diện"),
        mpatches.Patch(facecolor=STEEL, edgecolor=TEXT, label="Giá trị cận trên (*) theo bài báo gốc"),
    ]
    fig.legend(handles=leg, loc="lower center", bbox_to_anchor=(0.5, -0.05),
               ncol=2, frameon=False, fontsize=8.8)
    fig.suptitle("Tổng hợp định lượng hiệu quả cải thiện từ 05 công trình nền tảng (đối chứng 1,0× riêng)",
                 fontsize=10.8, fontweight="bold", y=1.01)
    fig.tight_layout()
    save_fig(fig, "Hinh_3_3_TongHop_5Tang")


def main():
    fig_2_1_btrblocks_tree()
    fig_2_2_btrblocks_s3()
    fig_2_3_delta_medallion()
    fig_2_4_delta_tpcds()
    fig_2_5_delta_speedup()
    fig_2_6_photon_arch()
    fig_2_7_photon_q24()
    fig_2_8_feathrpo_arch()
    fig_2_9_feathrpo_speedup()
    fig_2_10_tfdata_autotune()
    fig_2_11_tfdata_mlperf()
    fig_3_1_openml_lakeopt_arch()
    fig_3_2_ablation_protocol()
    fig_3_3_tong_hop_5tang()
    print(f"[DONE] Đã xuất 14 hình tối giản tại: {OUT_DIR}")


if __name__ == "__main__":
    main()
