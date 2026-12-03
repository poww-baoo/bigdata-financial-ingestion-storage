#!/usr/bin/env python3
"""
Trình dựng Thuyết minh Đề tài Nghiên cứu Khoa học cấp Trường của Sinh viên (Trường ĐH Sài Gòn)
bám sát 100% cấu trúc 16 mục của biểu mẫu `Thuyet minh de tai NCKHSV 2025.docx.pdf`.

Đầu ra:
  - ThuyetMinh_NCKHSV_DeTaiC_Nhom4.docx
  - ThuyetMinh_NCKHSV_DeTaiC_Nhom4.pdf (chuyển đổi qua LibreOffice)
"""

import subprocess
from pathlib import Path
import docx
from docx.shared import Cm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

VAULT = Path(__file__).resolve().parents[2]
DRAFTS = VAULT / "04 - Viết bài & Xuất bản (Writing & Publication)" / "Bản thảo (Drafts)"
ATTACH = VAULT / "99 - Đính kèm (Attachments)"

DOCX_PATH = DRAFTS / "ThuyetMinh_NCKHSV_DeTaiC_Nhom4.docx"
PDF_PATH = DRAFTS / "ThuyetMinh_NCKHSV_DeTaiC_Nhom4.pdf"

IMG_ARCH_5TANG = ATTACH / "clean_v2" / "Hinh_3_1_OpenML_LakeOpt_Arch.png"
IMG_PERF_5TANG = ATTACH / "clean_v2" / "Hinh_3_3_TongHop_5Tang.png"

BLACK = RGBColor(0x00, 0x00, 0x00)
GRAY_HEADER = "EFEFEF"
FONT_MAIN = "Times New Roman"


def set_run(run, size=12, bold=False, italic=False, underline=False, font=FONT_MAIN):
    run.font.name = font
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    run.underline = underline
    run.font.color.rgb = BLACK
    rPr = run._r.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.insert(0, rFonts)
    for attr in ("ascii", "hAnsi", "eastAsia", "cs"):
        rFonts.set(qn(f"w:{attr}"), font)


def add_p(
    doc,
    text="",
    size=12,
    bold=False,
    italic=False,
    align=WD_ALIGN_PARAGRAPH.JUSTIFY,
    space_before=0,
    space_after=4,
    line_spacing=1.18,
    first_indent=0.0,
    left_indent=0.0,
    keep_with_next=False,
):
    p = doc.add_paragraph()
    p.alignment = align
    pf = p.paragraph_format
    pf.space_before = Pt(space_before)
    pf.space_after = Pt(space_after)
    pf.line_spacing = line_spacing
    if first_indent:
        pf.first_line_indent = Cm(first_indent)
    if left_indent:
        pf.left_indent = Cm(left_indent)
    pf.keep_with_next = keep_with_next
    if text:
        r = p.add_run(text)
        set_run(r, size=size, bold=bold, italic=italic)
    return p


def add_mixed_p(
    doc,
    segments,
    size=12,
    align=WD_ALIGN_PARAGRAPH.JUSTIFY,
    space_before=0,
    space_after=4,
    line_spacing=1.18,
    first_indent=0.0,
    left_indent=0.0,
    keep_with_next=False,
):
    """segments: list of tuples (text, bold, italic)."""
    p = add_p(
        doc,
        text="",
        size=size,
        align=align,
        space_before=space_before,
        space_after=space_after,
        line_spacing=line_spacing,
        first_indent=first_indent,
        left_indent=left_indent,
        keep_with_next=keep_with_next,
    )
    for seg in segments:
        txt = seg[0]
        b = seg[1] if len(seg) > 1 else False
        it = seg[2] if len(seg) > 2 else False
        r = p.add_run(txt)
        set_run(r, size=size, bold=b, italic=it)
    return p


def add_section_heading(doc, number_title, note_italic="", space_before=8):
    segs = [(number_title, True, False)]
    if note_italic:
        segs.append((" " + note_italic, False, True))
    return add_mixed_p(
        doc,
        segs,
        size=12,
        align=WD_ALIGN_PARAGRAPH.JUSTIFY,
        space_before=space_before,
        space_after=4,
        keep_with_next=True,
    )


def add_sub_heading(doc, title, space_before=5):
    return add_p(
        doc,
        title,
        size=12,
        bold=True,
        align=WD_ALIGN_PARAGRAPH.LEFT,
        space_before=space_before,
        space_after=3,
        keep_with_next=True,
    )


def add_bullet(doc, lead_bold, body_text, size=11.8):
    return add_mixed_p(
        doc,
        [("- ", False, False), (lead_bold, True, False), (body_text, False, False)],
        size=size,
        align=WD_ALIGN_PARAGRAPH.JUSTIFY,
        space_before=0,
        space_after=3,
        left_indent=0.5,
    )


def set_cell_borders(cell, **kwargs):
    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = tcPr.first_child_found_in("w:tcBorders")
    if tcBorders is None:
        tcBorders = OxmlElement("w:tcBorders")
        tcPr.append(tcBorders)
    for edge in ("top", "left", "bottom", "right"):
        if edge in kwargs:
            edge_data = kwargs[edge]
            el = tcBorders.find(qn(f"w:{edge}"))
            if el is None:
                el = OxmlElement(f"w:{edge}")
                tcBorders.append(el)
            for k, v in edge_data.items():
                el.set(qn(f"w:{k}"), str(v))


def set_table_borders(table, val="single", sz="4", color="000000"):
    tblPr = table._tbl.tblPr
    borders = tblPr.first_child_found_in("w:tblBorders")
    if borders is not None:
        tblPr.remove(borders)
    xml = (
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:left w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:bottom w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:right w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:insideH w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:insideV w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f"</w:tblBorders>"
    )
    tblPr.append(parse_xml(xml))


def set_cell_shading(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)


def set_cell_margins(cell, top=60, bottom=60, left=100, right=100):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement("w:tcMar")
    for m, val in (("top", top), ("bottom", bottom), ("left", left), ("right", right)):
        node = OxmlElement(f"w:{m}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)


def set_row_cant_split(row):
    trPr = row._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:cantSplit"))


def set_col_widths(table, widths_cm):
    """Áp đặt độ rộng cột tuyệt đối (tblW + tblLayout=fixed + tblGrid + tcW) cho cả MS Word & LibreOffice."""
    table.autofit = False
    tbl = table._tbl
    tblPr = tbl.tblPr

    total_dxa = sum(int(round(w * 567)) for w in widths_cm)

    tblW = tblPr.first_child_found_in("w:tblW")
    if tblW is not None:
        tblPr.remove(tblW)
    tblW = OxmlElement("w:tblW")
    tblW.set(qn("w:w"), str(total_dxa))
    tblW.set(qn("w:type"), "dxa")
    tblPr.append(tblW)

    tblLayout = tblPr.first_child_found_in("w:tblLayout")
    if tblLayout is not None:
        tblPr.remove(tblLayout)
    tblLayout = OxmlElement("w:tblLayout")
    tblLayout.set(qn("w:type"), "fixed")
    tblPr.append(tblLayout)

    old_grid = tbl.find(qn("w:tblGrid"))
    if old_grid is not None:
        tbl.remove(old_grid)
    new_grid = OxmlElement("w:tblGrid")
    for w in widths_cm:
        gc = OxmlElement("w:gridCol")
        gc.set(qn("w:w"), str(int(round(w * 567))))
        new_grid.append(gc)
    tblPr.addnext(new_grid)

    for tr in tbl.findall(qn("w:tr")):
        col_idx = 0
        for tc in tr.findall(qn("w:tc")):
            tcPr = tc.find(qn("w:tcPr"))
            if tcPr is None:
                tcPr = OxmlElement("w:tcPr")
                tc.insert(0, tcPr)
            gridSpanEl = tcPr.find(qn("w:gridSpan"))
            span = int(gridSpanEl.get(qn("w:val"))) if gridSpanEl is not None else 1
            span_w_dxa = sum(
                int(round(widths_cm[c] * 567))
                for c in range(col_idx, min(col_idx + span, len(widths_cm)))
            )
            tcW = tcPr.find(qn("w:tcW"))
            if tcW is None:
                tcW = OxmlElement("w:tcW")
                tcPr.append(tcW)
            tcW.set(qn("w:w"), str(span_w_dxa))
            tcW.set(qn("w:type"), "dxa")
            col_idx += span


def fill_cell(cell, text, size=10.5, bold=False, italic=False, align=WD_ALIGN_PARAGRAPH.LEFT):
    cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
    p = cell.paragraphs[0]
    p.alignment = align
    p.paragraph_format.space_before = Pt(1)
    p.paragraph_format.space_after = Pt(1)
    p.paragraph_format.line_spacing = 1.12
    r = p.add_run(text)
    set_run(r, size=size, bold=bold, italic=italic)
    set_cell_margins(cell, top=55, bottom=55, left=85, right=85)


def add_styled_table(doc, headers, rows, widths_cm, col_aligns=None, font_size=10.2, header_size=10.5):
    table = doc.add_table(rows=len(rows) + 1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(table, val="single", sz="4", color="000000")

    hdr_row = table.rows[0]
    set_row_cant_split(hdr_row)
    for j, h in enumerate(headers):
        cell = hdr_row.cells[j]
        set_cell_shading(cell, GRAY_HEADER)
        fill_cell(cell, h, size=header_size, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
        for p in cell.paragraphs:
            p.paragraph_format.keep_with_next = True

    for i, rdata in enumerate(rows):
        row = table.rows[i + 1]
        set_row_cant_split(row)
        for j, val in enumerate(rdata):
            align = col_aligns[j] if col_aligns else WD_ALIGN_PARAGRAPH.LEFT
            fill_cell(row.cells[j], val, size=font_size, bold=False, align=align)

    set_col_widths(table, widths_cm)
    p_sp = doc.add_paragraph()
    p_sp.paragraph_format.space_before = Pt(0)
    p_sp.paragraph_format.space_after = Pt(4)
    return table


def add_page_number_footer(section):
    section.different_first_page_header_footer = False
    footer = section.footer
    p = footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)

    r_begin = p.add_run()
    set_run(r_begin, size=10.5)
    fld_begin = OxmlElement("w:fldChar")
    fld_begin.set(qn("w:fldCharType"), "begin")
    r_begin._r.append(fld_begin)

    r_instr = p.add_run()
    set_run(r_instr, size=10.5)
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = " PAGE "
    r_instr._r.append(instr)

    r_sep = p.add_run()
    set_run(r_sep, size=10.5)
    fld_sep = OxmlElement("w:fldChar")
    fld_sep.set(qn("w:fldCharType"), "separate")
    r_sep._r.append(fld_sep)

    r_end = p.add_run()
    set_run(r_end, size=10.5)
    fld_end = OxmlElement("w:fldChar")
    fld_end.set(qn("w:fldCharType"), "end")
    r_end._r.append(fld_end)


def build_header_and_title(doc):
    tbl = doc.add_table(rows=1, cols=2)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl, val="none", sz="0", color="FFFFFF")
    set_col_widths(tbl, [7.2, 9.5])

    c_left, c_right = tbl.rows[0].cells
    set_cell_margins(c_left, top=0, bottom=0, left=0, right=40)
    set_cell_margins(c_right, top=0, bottom=0, left=40, right=0)

    p1 = c_left.paragraphs[0]
    p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p1.paragraph_format.space_after = Pt(1)
    set_run(p1.add_run("ỦY BAN NHÂN DÂN\nTHÀNH PHỐ HỒ CHÍ MINH"), size=11, bold=False)

    p2 = c_left.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p2.paragraph_format.space_before = Pt(0)
    p2.paragraph_format.space_after = Pt(2)
    set_run(p2.add_run("TRƯỜNG ĐẠI HỌC SÀI GÒN"), size=11.5, bold=True, underline=True)

    pr1 = c_right.paragraphs[0]
    pr1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pr1.paragraph_format.space_after = Pt(1)
    set_run(pr1.add_run("CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM"), size=11, bold=True)

    pr2 = c_right.add_paragraph()
    pr2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pr2.paragraph_format.space_before = Pt(0)
    pr2.paragraph_format.space_after = Pt(4)
    set_run(pr2.add_run("Độc lập – Tự do – Hạnh phúc"), size=11.5, bold=True, underline=True)

    pr3 = c_right.add_paragraph()
    pr3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    pr3.paragraph_format.space_before = Pt(2)
    pr3.paragraph_format.space_after = Pt(0)
    set_run(pr3.add_run("Thành phố Hồ Chí Minh, ngày … tháng … năm 2026"), size=11, italic=True)

    add_p(
        doc,
        "THUYẾT MINH ĐỀ TÀI NGHIÊN CỨU KHOA HỌC\nCẤP TRƯỜNG CỦA SINH VIÊN",
        size=13.5,
        bold=True,
        align=WD_ALIGN_PARAGRAPH.CENTER,
        space_before=12,
        space_after=10,
        line_spacing=1.22,
    )


def build_section_1_to_7(doc):
    # 1. Tên đề tài
    add_section_heading(doc, "1. Tên đề tài:", space_before=4)
    add_mixed_p(
        doc,
        [
            (
                "Nghiên cứu xây dựng khung tối ưu hóa xuyên tầng và bộ kiểm chứng đầu-cuối cho đường ống dữ liệu học máy trên nền tảng Data Lakehouse mã nguồn mở: Ứng dụng cho bài toán phát hiện gian lận giao dịch tài chính",
                True,
                False,
            )
        ],
        size=12,
        align=WD_ALIGN_PARAGRAPH.JUSTIFY,
        left_indent=0.4,
        space_after=2,
    )
    add_p(
        doc,
        "(Cross-Layer Optimization Framework and End-to-End Benchmark for Machine Learning Data Pipelines on Open-Source Data Lakehouse: An Application to Financial Fraud Detection)",
        size=11.5,
        italic=True,
        align=WD_ALIGN_PARAGRAPH.JUSTIFY,
        left_indent=0.4,
        space_after=6,
    )

    # 2. Lĩnh vực nghiên cứu & Loại đề tài
    add_section_heading(doc, "2. Lĩnh vực nghiên cứu:", space_before=4)
    tbl_field = doc.add_table(rows=5, cols=4)
    tbl_field.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl_field, val="none", sz="0", color="FFFFFF")
    fields = [
        ("Khoa học Tự nhiên", "", "Khoa học Kỹ thuật và Công nghệ", "X"),
        ("Khoa học Y, dược", "", "Khoa học Nông nghiệp", ""),
        ("Khoa học Xã hội", "", "Khoa học Nhân văn", ""),
    ]
    border_box = {"val": "single", "sz": "6", "color": "000000"}
    for idx, (l_txt, l_chk, r_txt, r_chk) in enumerate(fields):
        row = tbl_field.rows[idx * 2]
        set_row_cant_split(row)
        fill_cell(row.cells[0], l_txt, size=11.5, align=WD_ALIGN_PARAGRAPH.LEFT)
        fill_cell(row.cells[1], l_chk, size=11.0, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
        set_cell_margins(row.cells[1], top=30, bottom=30, left=20, right=20)
        set_cell_borders(row.cells[1], top=border_box, bottom=border_box, left=border_box, right=border_box)
        fill_cell(row.cells[2], "     " + r_txt, size=11.5, align=WD_ALIGN_PARAGRAPH.LEFT)
        fill_cell(row.cells[3], r_chk, size=11.0, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
        set_cell_margins(row.cells[3], top=30, bottom=30, left=20, right=20)
        set_cell_borders(row.cells[3], top=border_box, bottom=border_box, left=border_box, right=border_box)
        if idx < 2:
            sp_row = tbl_field.rows[idx * 2 + 1]
            for c in sp_row.cells:
                set_cell_margins(c, top=15, bottom=15, left=0, right=0)
                p_e = c.paragraphs[0]
                p_e.paragraph_format.space_before = Pt(0)
                p_e.paragraph_format.space_after = Pt(0)
                set_run(p_e.add_run(""), size=3)
    set_col_widths(tbl_field, [6.2, 0.75, 9.0, 0.75])

    p_gap = doc.add_paragraph()
    p_gap.paragraph_format.space_before = Pt(2)
    p_gap.paragraph_format.space_after = Pt(2)

    # Loại đề tài row (dùng bảng nhỏ để ô vuông chuẩn 100%, không lỗi font)
    tbl_type = doc.add_table(rows=1, cols=9)
    tbl_type.alignment = WD_TABLE_ALIGNMENT.LEFT
    set_table_borders(tbl_type, val="none", sz="0", color="FFFFFF")
    r_type = tbl_type.rows[0]
    fill_cell(r_type.cells[0], "Loại đề tài:", size=11.5, bold=True)
    type_items = [("A1", ""), ("B1", ""), ("B2", ""), ("C", "X")]
    for idx, (lbl, chk) in enumerate(type_items):
        box_cell = r_type.cells[1 + idx * 2]
        lbl_cell = r_type.cells[2 + idx * 2]
        fill_cell(box_cell, chk, size=10.5, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
        set_cell_margins(box_cell, top=25, bottom=25, left=15, right=15)
        set_cell_borders(box_cell, top=border_box, bottom=border_box, left=border_box, right=border_box)
        fill_cell(lbl_cell, " " + lbl, size=11.5, bold=(chk == "X"))
    set_col_widths(tbl_type, [2.7, 0.65, 1.5, 0.65, 1.5, 0.65, 1.5, 0.65, 1.5])

    # 3. Thời gian thực hiện
    add_mixed_p(
        doc,
        [
            ("3. Thời gian thực hiện: ", True, False),
            ("08 tháng ", True, False),
            ("(dự kiến từ tháng 12/2026 đến tháng 07/2027)", False, True),
        ],
        size=12,
        space_before=6,
        space_after=4,
    )

    # 4. Chủ nhiệm đề tài
    add_section_heading(doc, "4. Chủ nhiệm đề tài", space_before=4)
    add_mixed_p(doc, [("Họ và tên: ", False, False), ("Võ Huỳnh Minh Sang", True, False)], left_indent=0.4, space_after=2)
    add_mixed_p(
        doc,
        [("Chương trình đào tạo: ", False, False), ("Công nghệ Thông tin (Đại học chính quy)", False, False)],
        left_indent=0.4,
        space_after=2,
    )
    add_mixed_p(
        doc,
        [
            ("MSSV: ", False, False),
            ("3123411256", True, False),
            ("          Lớp: ", False, False),
            ("DCT123C4", True, False),
            ("          Khoa: ", False, False),
            ("Công nghệ Thông tin", True, False),
        ],
        left_indent=0.4,
        space_after=2,
    )
    add_mixed_p(
        doc,
        [
            ("Điện thoại di động: ", False, False),
            ("[Cập nhật SĐT]", False, True),
            ("          E-mail: ", False, False),
            ("[Cập nhật Email SGU]", False, True),
        ],
        left_indent=0.4,
        space_after=6,
    )

    # 5. Các thành viên tham gia thực hiện đề tài
    add_section_heading(
        doc,
        "5. Các thành viên tham gia thực hiện đề tài",
        "(cần ghi rõ nhiệm vụ của từng người, kể cả chủ nhiệm đề tài)",
        space_before=4,
    )
    add_styled_table(
        doc,
        ["STT", "Họ và tên", "Đơn vị\n(MSSV, lớp, CTĐT)", "Nội dung nghiên cứu cụ thể được giao", "Chữ ký"],
        [
            [
                "1",
                "Võ Huỳnh Minh Sang\n(Chủ nhiệm đề tài)",
                "3123411256,\nDCT123C4,\nCNTT",
                "Điều phối chung; thiết kế kiến trúc khung tối ưu xuyên tầng 5 lớp (OpenML-LakeOpt); triển khai Tầng 2 (Delta Lake ACID, phân vùng, Z-Order, Time Travel) và Tầng 5 (đường ống tf.data, AUTOTUNE, bộ nhớ đệm chia sẻ); biên tập báo cáo tổng kết và bài báo khoa học.",
                "",
            ],
            [
                "2",
                "Nguyễn Đình Cường",
                "3123411043,\nDCT123C4,\nCNTT",
                "Nghiên cứu và thực nghiệm Tầng 1 (định dạng lưu trữ cột mở Apache Parquet với Zstd/Snappy/Dictionary/RLE và đối chứng nguyên lý nén nhẹ đa tầng BtrBlocks, tách rời siêu dữ liệu, đẩy phép chiếu/lọc trên MinIO S3); đo đạc thông lượng I/O và chi phí lưu trữ.",
                "",
            ],
            [
                "3",
                "Châu Quốc Bảo",
                "3123411024,\nDCT123C4,\nCNTT",
                "Nghiên cứu và triển khai Tầng 3 (động cơ truy vấn vector hóa C++/SIMD mã nguồn mở DuckDB kết hợp trao đổi không sao chép Apache Arrow trên bảng Delta Lake); thiết kế và tự động hóa bộ kiểm chứng đầu-cuối 5 bước tăng dần (Ablation Benchmark) và trực quan hóa số liệu.",
                "",
            ],
            [
                "4",
                "Nguyễn Hoàng Long",
                "3123411179,\nDCT123C4,\nCNTT",
                "Nghiên cứu và triển khai Tầng 4 (lớp Feature Store tối ưu phép ghép chuỗi thời gian Point-in-Time Join không rò rỉ dữ liệu theo nguyên lý FeathrPO: ước lượng phân vị, rút gọn Semijoin, tái sử dụng đặc trưng); huấn luyện mô hình ML phát hiện gian lận và phân tích đánh đổi liên tầng.",
                "",
            ],
        ],
        widths_cm=[1.0, 3.2, 2.7, 8.0, 1.8],
        col_aligns=[
            WD_ALIGN_PARAGRAPH.CENTER,
            WD_ALIGN_PARAGRAPH.LEFT,
            WD_ALIGN_PARAGRAPH.CENTER,
            WD_ALIGN_PARAGRAPH.JUSTIFY,
            WD_ALIGN_PARAGRAPH.CENTER,
        ],
        font_size=10.0,
    )

    # 6. Mô tả năng lực nghiên cứu
    add_section_heading(doc, "6. Mô tả năng lực nghiên cứu chủ nhiệm và các thành viên", space_before=4)
    add_p(
        doc,
        "Nhóm nghiên cứu gồm 04 sinh viên lớp DCT123C4, Khoa Công nghệ Thông tin, Trường Đại học Sài Gòn, hội tụ đầy đủ nền tảng lý thuyết, kỹ năng nghiên cứu khoa học và kinh nghiệm triển khai hệ thống Dữ liệu lớn – Học máy thực tế:",
        size=11.8,
    )
    add_bullet(
        doc,
        "Nền tảng nghiên cứu học thuật đã được kiểm chứng: ",
        "Nhóm đã hoàn thành xuất sắc học phần Phương pháp Nghiên cứu Khoa học trong Công nghệ Thông tin (đạt điểm tối đa 10/10 giai đoạn giữa kỳ với công trình phân tích chuyên sâu và tái lập trực quan hóa bài báo Delta Lake – PVLDB 2020). Đồng thời, nhóm đã hoàn tất khảo cứu hệ thống và tự lập trình bằng Python (matplotlib, chuẩn 300 DPI) tái tạo 14 biểu đồ khoa học từ 05 công trình hàng đầu thế giới thuộc kỷ yếu PVLDB và ACM SIGMOD (Scopus Q1 / WoS / CORE A*) giai đoạn 2020–2023.",
    )
    add_bullet(
        doc,
        "Năng lực triển khai hạ tầng Dữ liệu lớn thực tiễn: ",
        "Nhóm đã tự thiết kế, cài đặt và kiểm chứng thành công hệ thống nguyên mẫu quy trình tiếp nhận – lưu trữ (Ingestion → Storage) luồng giao dịch tài chính thời gian thực trên bộ dữ liệu PaySim (6,36 triệu giao dịch) bằng Docker Compose, Apache Kafka (KRaft), PySpark Structured Streaming, MinIO (S3-compatible Object Storage), Apache Parquet và DuckDB SQL; xây dựng thành công quy trình gom tệp nhỏ (Small Files Compaction) và kịch bản đo hiệu năng tự động.",
    )
    add_bullet(
        doc,
        "Thế mạnh phân công chuyên môn: ",
        "Võ Huỳnh Minh Sang vững về kiến trúc Data Lakehouse, Delta Lake, đường ống huấn luyện TensorFlow (tf.data) và tổ chức viết bài báo khoa học; Nguyễn Đình Cường có kinh nghiệm sâu về định dạng cột, nén dữ liệu và quản trị lưu trữ đối tượng (MinIO); Châu Quốc Bảo thành thạo tối ưu SQL trên động cơ vector hóa (DuckDB, Apache Arrow) và phân tích thống kê benchmark; Nguyễn Hoàng Long có nền tảng tốt về kỹ thuật đặc trưng chuỗi thời gian, Feature Store và mô hình học máy phát hiện gian lận (LightGBM, XGBoost, MLP).",
    )

    # 7. Cán bộ hướng dẫn
    add_section_heading(doc, "7. Cán bộ hướng dẫn sinh viên thực hiện đề tài", space_before=6)
    add_styled_table(
        doc,
        ["Họ và tên", "Số ĐTDĐ", "Khoa", "Chữ ký"],
        [["Vũ Ngọc Thanh Sang", "[Cập nhật SĐT GVHD]", "Công nghệ Thông tin", ""]],
        widths_cm=[5.2, 3.8, 5.2, 2.5],
        col_aligns=[
            WD_ALIGN_PARAGRAPH.LEFT,
            WD_ALIGN_PARAGRAPH.CENTER,
            WD_ALIGN_PARAGRAPH.CENTER,
            WD_ALIGN_PARAGRAPH.CENTER,
        ],
        font_size=11.0,
    )


def add_figure(doc, img_path, caption, width_cm=15.4):
    if not img_path.exists():
        return
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(4)
    p_img.paragraph_format.space_after = Pt(2)
    p_img.paragraph_format.keep_with_next = True
    p_img.add_run().add_picture(str(img_path), width=Cm(width_cm))

    add_p(
        doc,
        caption,
        size=10.5,
        italic=True,
        align=WD_ALIGN_PARAGRAPH.CENTER,
        space_before=0,
        space_after=6,
    )


def build_section_8(doc):
    add_section_heading(
        doc,
        "8. Tình hình nghiên cứu liên quan đến đề tài",
        "(Tổng quan tình hình nghiên cứu trong và ngoài nước; phân tích, đánh giá những kết quả đạt được, xác định những tồn tại hạn chế của công bố liên quan đến lĩnh vực của đề tài; thống kê tài liệu tham khảo đã sử dụng):",
        space_before=6,
    )

    add_sub_heading(doc, "8.1. Tình hình nghiên cứu ngoài nước")
    add_p(
        doc,
        "Trong kỷ nguyên Học máy quy mô lớn (Large-Scale Machine Learning) và điện toán đám mây, hiệu năng huấn luyện mô hình không chỉ phụ thuộc vào kiến trúc thuật toán mà bị quyết định trực tiếp bởi toàn bộ chuỗi hạ tầng quản trị dữ liệu phía sau — từ định dạng lưu trữ tệp cột trên kho đối tượng đám mây (Cloud Object Storage) cho tới đường ống nạp dữ liệu vào bộ tăng tốc GPU/TPU. Khảo cứu 05 công trình khoa học tiêu biểu công bố giai đoạn 2020–2023 tại hai diễn đàn hàng đầu thế giới là PVLDB và ACM SIGMOD (đều đạt xếp hạng CORE A*, lập chỉ mục Scopus Q1 / Web of Science) cùng các công trình nền tảng liên quan cho thấy các giải pháp quốc tế đang tập trung tối ưu hóa từng mắt xích thuộc 05 tầng kiến trúc nối tiếp:",
        size=11.8,
    )
    add_bullet(
        doc,
        "Tầng 1 – Định dạng tệp cột mở và nén nhẹ (BtrBlocks, ACM SIGMOD 2023 [1]): ",
        "Định dạng chuẩn Apache Parquet bộc lộ hiện tượng bão hòa CPU khi giải nén bằng thuật toán đa dụng nặng (Snappy, Zstd) và tốn nhiều lượt HTTP GET để đọc siêu dữ liệu cuối tệp (footer) trên mạng đám mây 100 Gbps. Kuschewski và cộng sự thiết kế BtrBlocks với khung nén đệ quy nhẹ tối đa 3 tầng chuyên biệt theo kiểu dữ liệu (Pseudodecimal cho số thực, Dict + FSST [7] cho chuỗi, SIMD-FastPFOR/FastBP128 [11] cho số nguyên), chọn lược đồ bằng lấy mẫu 1% (10 × 64) và tách rời siêu dữ liệu (orthogonal metadata). Trên Public BI đọc từ AWS S3, BtrBlocks đạt thông lượng quét Tc = 86,2 Gbps (nhanh hơn 2,60×–3,48× và rẻ hơn 1,8× so với Parquet + Snappy/Zstd).",
    )
    add_bullet(
        doc,
        "Tầng 2 – Tầng bảng giao dịch ACID (Delta Lake, PVLDB 2020 [2]): ",
        "Khắc phục việc Data Lake truyền thống thiếu giao dịch ACID, hỏng bảng khi ghi lỗi và chậm thao tác LIST tệp, Armbrust và cộng sự (mở rộng mô hình Lakehouse tại CIDR 2021 [14]) xây dựng nhật ký giao dịch phi máy chủ _delta_log (JSON kèm Checkpoint Parquet mỗi 10 giao dịch), kiểm soát đồng thời lạc quan (OCC), Data Skipping, gom tệp nhỏ (OPTIMIZE), phân cụm đa chiều Z-Order, Time Travel và kiến trúc Medallion (Bronze → Silver → Gold). Trên TPC-DS 1 TB Power Test, Delta Lake nhanh hơn 1,55× so với Spark Parquet (0,93 giờ so với 1,44 giờ) và 4,04× so với Presto (3,76 giờ).",
    )
    add_bullet(
        doc,
        "Tầng 3 – Động cơ thực thi truy vấn vector hóa (Photon, ACM SIGMOD 2022 [3]): ",
        "Khi Delta Lake giảm mạnh I/O, nút thắt dịch chuyển sang chi phí CPU và bộ thu gom rác (GC) của máy ảo JVM trên Apache Spark [6]. Behm và cộng sự (giải SIGMOD 2022 Industry Best Paper) xây dựng Photon bằng C++ thuần theo mô hình thông dịch vector hóa SIMD (Column Batch + Position List [9, 10]), bổ sung thích nghi vi mô cấp batch (Adaptive Join Compaction, all-ASCII SIMD) và tích hợp Zero-copy JNI (chi phí chỉ 0,06%), đạt tăng tốc trung bình 4,0× trên TPC-H SF=3000 (đỉnh 23× ở Q1) và lập kỷ lục thế giới TPC-DS 100 TB. Ở nhánh mã nguồn mở, các động cơ vector hóa C++ như DuckDB (SIGMOD 2019 [15]) kết hợp chuẩn bộ nhớ Apache Arrow cho thấy tiềm năng thay thế rất lớn trong nghiên cứu học thuật.",
    )
    add_bullet(
        doc,
        "Tầng 4 – Kho đặc trưng học máy (FeathrPO, PVLDB 2023 [4]): ",
        "Trong quy trình MLOps, phép ghép theo mốc thời gian Point-in-Time (PIT / As-of) Join (yêu cầu t_feat ≤ t_obs để tuyệt đối tránh rò rỉ dữ liệu tương lai – Data Leakage) gây xáo trộn mạng (shuffle) khổng lồ và tính toán lặp lại. Liu và cộng sự xây dựng lớp tối ưu không xâm lấn FeathrPO gồm mô hình chi phí dựa trên KLL Sketches (độ chính xác ước lượng 96,84%–99,73%, vượt trội Spark 89,61%–92,19%), viết lại tái sử dụng phần chênh lệch (delta), rút gọn Semijoin và Quy hoạch Nguyên Nhị phân (BIP) chọn phân vùng thời gian, đạt tăng tốc tới 3,00× trên bài toán phát hiện gian lận tài chính TPCx-AI UC10 [16].",
    )
    add_bullet(
        doc,
        "Tầng 5 – Đường ống nạp dữ liệu huấn luyện ML (tf.data, PVLDB 2021 [5]): ",
        "Đo đạc trên hàng triệu tác vụ học máy tại Google cho thấy 30% tổng thời gian tính toán bị tiêu tốn cho đường ống đầu vào và 75% tác vụ có dung lượng sau tiền xử lý nhỏ hơn dữ liệu thô đọc qua mạng. Murray và cộng sự thiết kế tf.data với song song hóa phần mềm (interleave, map, prefetch), tối ưu đồ thị tĩnh Grappler và cơ chế tự tinh chỉnh động AUTOTUNE dựa trên mô hình hàng đợi M/M/1/k kết hợp Gradient Descent; trên bộ chuẩn MLPerf [12] (8×TPUv3), tf.data rút ngắn thời gian hội tụ đầu-cuối trung bình 7,0× (đỉnh 21,0× với ResNet-50 và 22,0× với SSD), bám sát cấu hình chuyên gia trong phạm vi dưới 1%.",
    )

    add_styled_table(
        doc,
        ["Tầng kiến trúc", "Công trình (2020–2023)", "Nút thắt giải quyết", "Kết quả định lượng nổi bật", "Hạn chế còn tồn tại"],
        [
            [
                "Tầng 1:\nTệp cột mở",
                "BtrBlocks\n(SIGMOD 2023) [1]",
                "Parquet giải nén chậm trên mạng 100 Gbps",
                "Tc = 86,2 Gbps (2,6×–3,5× Parquet); rẻ hơn 1,8×",
                "Rào cản tương thích hệ sinh thái Parquet/Delta; chưa đo trong SQL engine",
            ],
            [
                "Tầng 2:\nBảng ACID",
                "Delta Lake\n(PVLDB 2020) [2]",
                "Object Store thiếu ACID, tệp nhỏ, LIST chậm",
                "Nhanh 1,55× Spark Parquet, 4,04× Presto (TPC-DS 1 TB)",
                "Phụ thuộc Parquet cũ; xung đột OCC khi ghi nhỏ tần suất cao",
            ],
            [
                "Tầng 3:\nThực thi SQL",
                "Photon\n(SIGMOD 2022) [3]",
                "Chi phí CPU/JVM & GC của Spark SQL",
                "TB 4,0× TPC-H (đỉnh 23× Q1); kỷ lục TPC-DS 100 TB",
                "Mã nguồn đóng độc quyền Databricks; fallback JVM với Python UDF",
            ],
            [
                "Tầng 4:\nFeature Store",
                "FeathrPO\n(PVLDB 2023) [4]",
                "PIT Join chậm, shuffle lớn, tính lặp đặc trưng",
                "Tăng tốc 1,4×–3,00× (TPCx-AI UC10); KLL đạt 99,7%",
                "Can thiệp tầng logic Spark JVM; vật chất hóa cấu hình thủ công",
            ],
            [
                "Tầng 5:\nML Pipeline",
                "tf.data\n(PVLDB 2021) [5]",
                "Nghẽn CPU tiền xử lý làm GPU/TPU nhàn rỗi",
                "Tăng tốc hội tụ 7,0× TB (đỉnh 22×); AUTOTUNE ≤ 1%",
                "Chưa đẩy lọc/chiếu xuống lưu trữ; thiếu chia sẻ cache liên tác vụ",
            ],
        ],
        widths_cm=[2.3, 2.9, 3.4, 3.9, 4.2],
        col_aligns=[
            WD_ALIGN_PARAGRAPH.LEFT,
            WD_ALIGN_PARAGRAPH.LEFT,
            WD_ALIGN_PARAGRAPH.JUSTIFY,
            WD_ALIGN_PARAGRAPH.JUSTIFY,
            WD_ALIGN_PARAGRAPH.JUSTIFY,
        ],
        font_size=9.5,
        header_size=9.8,
    )

    add_figure(
        doc,
        IMG_ARCH_5TANG,
        "Hình 1: Kiến trúc tích hợp 5 tầng hạ tầng quản trị dữ liệu cho học máy tổng hợp từ 05 công trình PVLDB/SIGMOD 2020–2023",
        width_cm=15.5,
    )
    add_figure(
        doc,
        IMG_PERF_5TANG,
        "Hình 2: Tổng hợp đối chiếu định lượng hiệu quả cải thiện rời rạc trên từng tầng kiến trúc",
        width_cm=15.2,
    )

    add_sub_heading(doc, "8.2. Tình hình nghiên cứu trong nước")
    add_p(
        doc,
        "Tại Việt Nam, cùng với Chương trình Chuyển đổi số Quốc gia và sự phát triển mạnh mẽ của thanh toán không dùng tiền mặt, ví điện tử và ngân hàng số, bài toán xử lý dữ liệu giao dịch tài chính quy mô lớn phục vụ phát hiện gian lận và quản trị rủi ro ngày càng trở nên cấp thiết. Tuy nhiên, khảo sát các công trình công bố tại các diễn đàn khoa học trong nước (FAIR, RIVF, NICS) và thực tiễn triển khai cho thấy bức tranh nghiên cứu hiện vẫn phân tách rõ thành hai hướng rời rạc:",
        size=11.8,
    )
    add_bullet(
        doc,
        "Hướng nghiên cứu thuật toán học máy/học sâu: ",
        "Tập trung cải thiện độ chính xác phân loại gian lận (xử lý mất cân bằng dữ liệu, cây tăng cường XGBoost/LightGBM, mạng nơ-ron đồ thị) nhưng chủ yếu thực nghiệm trên tệp CSV tĩnh dung lượng nhỏ, bỏ qua bài toán quản trị giao dịch ACID, tổ chức lưu trữ phân vùng và nguy cơ rò rỉ dữ liệu thời gian (Data Leakage) trong vận hành thực tế.",
    )
    add_bullet(
        doc,
        "Hướng triển khai hạ tầng Dữ liệu lớn: ",
        "Tập trung dựng đường ống thu thập – lưu trữ truyền thống (Kafka, Hadoop/Spark, MinIO) phục vụ báo cáo thống kê BI cơ bản, chưa tích hợp lớp Feature Store chống rò rỉ dữ liệu và chưa tối ưu hóa xuyên tầng cho khâu nạp dữ liệu huấn luyện học máy lặp lại. Đặc biệt, còn thiếu một kiến trúc tham chiếu 100% mã nguồn mở, tái lập hoàn toàn trên hạ tầng máy tính phổ thông phục vụ đào tạo đại học và doanh nghiệp vừa và nhỏ (SMEs) trong nước.",
    )

    add_sub_heading(doc, "8.3. Đánh giá kết quả đạt được và xác định 04 tồn tại, hạn chế (Khoảng trống nghiên cứu)")
    add_p(
        doc,
        "Mặc dù 05 công trình quốc tế đã giải quyết xuất sắc các điểm nghẽn cục bộ trong từng tầng, việc tích hợp đồng bộ vào một đường ống học máy đầu-cuối vẫn còn 04 tồn tại cốt lõi chưa được giải quyết trọn vẹn:",
        size=11.8,
    )
    add_bullet(
        doc,
        "(1) Thiếu cơ chế tối ưu hóa và truyền gợi ý ngữ nghĩa xuyên tầng: ",
        "Tầng học máy (tf.data) và tầng đặc trưng (FeathrPO) chưa truyền ngược thông tin cột thực dùng, khóa thực thể và cửa sổ thời gian xuống Delta Lake (phân vùng, Z-Order) và tầng lưu trữ cột, dẫn tới lãng phí băng thông mạng (75% tác vụ ML giảm dung lượng sau tiền xử lý [5]).",
    )
    add_bullet(
        doc,
        "(2) Rào cản mã nguồn đóng và nút thắt sao chép bộ nhớ C++ ↔ Python: ",
        "Photon [3] là sản phẩm thương mại đóng không thể tái lập độc lập; BtrBlocks [1] chưa tương thích sẵn với Delta Lake; việc chuyển dữ liệu đặc trưng từ Spark JVM sang Python ML vẫn chịu chi phí tuần tự hóa lớn do thiếu trao đổi không sao chép (Zero-copy) như Apache Arrow.",
    )
    add_bullet(
        doc,
        "(3) Lãng phí tài nguyên do tính toán trùng lặp giữa các lượt thử nghiệm mô hình: ",
        "Khi dò siêu tham số (hyperparameter tuning) trên cùng lát cắt dữ liệu gian lận tài chính, nếu thiếu cơ chế tái sử dụng PIT Join kết hợp bộ nhớ đệm chia sẻ liên tác vụ (cross-job caching), toàn bộ chi phí đọc lưu trữ và ghép bảng bị lặp lại nhiều lần.",
    )
    add_bullet(
        doc,
        "(4) Thiếu giao thức và bộ kiểm chứng đầu-cuối thống nhất: ",
        "Năm công trình đo đạc trên 05 bộ dữ liệu, cụm phần cứng và mốc đối chứng 1,0× khác nhau (Public BI, TPC-DS, TPC-H, TPCx-AI, MLPerf). Theo Định luật Amdahl, không thể cộng hoặc nhân các hệ số tăng tốc rời rạc này để dự đoán tốc độ đầu-cuối; cần một giao thức kiểm chứng 5 bước tăng dần (Ablation Benchmark) trên cùng hạ tầng và cùng bài toán thực tế.",
    )

    add_sub_heading(doc, "8.4. Thống kê tài liệu tham khảo đã sử dụng (16 tài liệu chuẩn IEEE)")
    refs = [
        '[1] M. Kuschewski, D. Sauerwein, A. Alhomssi, and V. Leis, "BtrBlocks: Efficient Columnar Compression for Data Lakes," Proc. ACM Manag. Data (PACMMOD), vol. 1, no. 2, Art. 118, pp. 118:1–118:26, Jun. 2023, doi: 10.1145/3589263.',
        '[2] M. Armbrust, T. Das, L. Sun, B. Yavuz, S. Zhu, M. Murthy, et al., "Delta Lake: High-Performance ACID Table Storage over Cloud Object Stores," Proc. VLDB Endow., vol. 13, no. 12, pp. 3411–3424, Aug. 2020, doi: 10.14778/3415478.3415560.',
        '[3] A. Behm, S. Palkar, U. Agarwal, T. Armstrong, D. Cashman, A. Dave, et al., "Photon: A Fast Query Engine for Lakehouse Systems," in Proc. 2022 ACM SIGMOD Int. Conf. Management of Data (SIGMOD \'22), Philadelphia, PA, USA, Jun. 2022, pp. 2326–2339, doi: 10.1145/3514221.3526054.',
        '[4] R. Liu, K. Park, F. Psallidas, X. Zhu, R. Sen, M. Interlandi, et al., "Optimizing Data Pipelines for Machine Learning in Feature Stores," Proc. VLDB Endow., vol. 16, no. 13, pp. 4230–4239, Aug. 2023, doi: 10.14778/3625054.3625060.',
        '[5] D. G. Murray, J. Šimša, A. Klimovic, and I. Indyk, "tf.data: A Machine Learning Data Processing Framework," Proc. VLDB Endow., vol. 14, no. 12, pp. 2945–2958, Aug. 2021, doi: 10.14778/3476311.3476374.',
        '[6] M. Armbrust, R. S. Xin, C. Lian, Y. Huai, D. Liu, J. K. Bradley, et al., "Spark SQL: Relational Data Processing in Spark," in Proc. 2015 ACM SIGMOD Int. Conf. Management of Data, Melbourne, Australia, May 2015, pp. 1383–1394, doi: 10.1145/2723372.2742797.',
        '[7] P. A. Boncz, T. Neumann, and V. Leis, "FSST: Fast Random Access String Compression," Proc. VLDB Endow., vol. 13, no. 11, pp. 2649–2661, Jul. 2020.',
        '[8] D. Abadi, P. A. Boncz, S. Harizopoulos, S. Idreos, and S. Madden, "The Design and Implementation of Modern Column-Oriented Database Systems," Foundations and Trends in Databases, vol. 5, no. 3, pp. 197–280, 2013.',
        '[9] P. A. Boncz, M. Zukowski, and N. Nes, "MonetDB/X100: Hyper-Pipelining Query Execution," in Proc. 2nd Biennial Conf. Innovative Data Systems Research (CIDR), Asilomar, CA, USA, Jan. 2005, pp. 225–237.',
        '[10] T. Kersten, V. Leis, A. Kemper, T. Neumann, A. Pavlo, and P. Boncz, "Everything You Always Wanted to Know About Compiled and Vectorized Queries But Were Afraid to Ask," Proc. VLDB Endow., vol. 11, no. 13, pp. 2209–2222, Sep. 2018, doi: 10.14778/3275366.3275370.',
        '[11] D. Lemire and L. Boytsov, "Decoding billions of integers per second through vectorization," Software: Practice and Experience, vol. 45, no. 1, pp. 1–29, 2015.',
        '[12] P. Mattson, C. Cheng, G. Diamos, C. Coleman, P. Micikevicius, D. Patterson, et al., "MLPerf Training Benchmark," in Proc. Machine Learning and Systems (MLSys), vol. 2, pp. 336–349, 2020.',
        '[13] M. Abadi, P. Barham, J. Chen, Z. Chen, A. Davis, J. Dean, et al., "TensorFlow: A System for Large-Scale Machine Learning," in Proc. 12th USENIX Symp. Operating Systems Design and Implementation (OSDI), 2016, pp. 265–283.',
        '[14] M. Armbrust, A. Ghodsi, R. Xin, and M. Zaharia, "Lakehouse: A New Generation of Open Platforms that Unify Data Warehousing and Advanced Analytics," in Proc. 11th Conf. Innovative Data Systems Research (CIDR), Jan. 2021.',
        '[15] M. Raasveldt and H. Mühleisen, "DuckDB: An Embeddable Analytical Database," in Proc. 2019 ACM SIGMOD Int. Conf. Management of Data (SIGMOD \'19), Amsterdam, Netherlands, Jun. 2019, pp. 1981–1984, doi: 10.1145/3299869.3320212.',
        '[16] E. A. Lopez-Rojas, A. Elmir, and S. Axelsson, "PaySim: A Financial Mobile Money Simulator for Fraud Detection," in Proc. 28th European Modeling and Simulation Symposium (EMSS), Sep. 2016, pp. 249–255; và C. Bruecke et al., "TPCx-AI — An Industry Standard Benchmark for Artificial Intelligence and Machine Learning Systems," Proc. VLDB Endow., vol. 15, no. 12, pp. 3646–3658, 2022.',
    ]
    for ref in refs:
        add_p(doc, ref, size=10.3, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=2, line_spacing=1.12, left_indent=0.3)


def build_sections_9_to_12(doc):
    # 9. Tính cấp thiết
    add_section_heading(
        doc,
        "9. Tính cấp thiết của đề tài",
        "(từ đánh giá tổng quan tình hình nghiên cứu, nêu được hướng giải quyết vấn đề còn tồn tại liên quan đến đề tài; làm rõ mức độ cần thiết của việc thực hiện đề tài, đóng góp mới của đề tài đối với ngành, đối với tổ chức chủ trì, đối với xã hội):",
        space_before=8,
    )
    add_p(
        doc,
        "Từ 04 khoảng trống nghiên cứu chỉ ra tại Mục 8, nhu cầu xây dựng một đường ống dữ liệu học máy vừa có thông lượng cao, vừa bảo đảm tính nhất quán giao dịch ACID, vừa triệt tiêu rò rỉ dữ liệu thời gian (Data Leakage) mà vẫn dựa hoàn toàn trên công nghệ mã nguồn mở là yêu cầu hết sức cấp thiết. Trong lĩnh vực phát hiện gian lận giao dịch tài chính — nơi lưu lượng giao dịch phát sinh hàng triệu bản ghi, tỷ lệ gian lận cực thấp (~0,13%) và đặc trưng hành vi tài khoản biến đổi liên tục theo thời gian — việc tách rời tầng lưu trữ Lakehouse, tầng tính đặc trưng và tầng huấn luyện ML gây tiêu tốn lớn tài nguyên tính toán và tiềm ẩn sai lệch đánh giá mô hình nghiêm trọng.",
        size=11.8,
    )
    add_mixed_p(
        doc,
        [
            ("Hướng giải quyết vấn đề của đề tài: ", True, False),
            (
                "Thay vì dừng ở khảo cứu tổng quan 5 bài báo hay phụ thuộc vào nền tảng thương mại đóng, đề tài thiết kế và hiện thực hóa Khung tối ưu hóa xuyên tầng mã nguồn mở (OpenML-LakeOpt) kết nối đồng bộ 05 tầng: (1) Tối ưu nén cột và đẩy phép chiếu/lọc sớm trên MinIO S3; (2) Quản trị bảng ACID, phân vùng thời gian và Z-Order trên Delta Lake; (3) Sử dụng động cơ vector hóa C++/SIMD mã nguồn mở DuckDB kết nối không sao chép qua Apache Arrow thay thế vai trò thực nghiệm của Photon; (4) Triển khai lớp Feature Store thực thi Point-in-Time Join áp dụng rút gọn Semijoin, kiểm tra phân bố phân vị và tái sử dụng đặc trưng delta theo nguyên lý FeathrPO; và (5) Kết nối trực tiếp vào đường ống tf.data có AUTOTUNE cùng bộ nhớ đệm chia sẻ liên tác vụ. Hiệu quả thực tế được kiểm chứng bằng Giao thức kiểm chứng đầu-cuối 5 bước tăng dần trên bộ dữ liệu PaySim (6,36 triệu giao dịch) và TPCx-AI UC10.",
                False,
                False,
            ),
        ],
        size=11.8,
    )
    add_p(doc, "Đóng góp mới và ý nghĩa khoa học – thực tiễn của đề tài:", size=11.8, bold=True, space_before=2, space_after=2)
    add_bullet(
        doc,
        "Đối với ngành Khoa học Máy tính và Kỹ thuật Dữ liệu: ",
        "Đề xuất cơ chế truyền gợi ý ngữ nghĩa xuyên tầng (đồng bộ đặc tả đặc trưng ML trực tiếp xuống bố cục vật lý Delta Lake và luồng trao đổi Arrow Zero-copy) cùng Giao thức kiểm chứng 5 bước tăng dần tách bạch Cold/Warm Cache, giúp định lượng chính xác tác động tích lũy của từng tầng tối ưu theo Định luật Amdahl.",
    )
    add_bullet(
        doc,
        "Đối với tổ chức chủ trì (Trường Đại học Sài Gòn – Khoa CNTT): ",
        "Xây dựng bộ nguyên mẫu hạ tầng Lakehouse–MLOps mã nguồn mở đóng gói bằng Docker có khả năng tái lập 100% trên máy phòng thực hành, phục vụ trực tiếp giảng dạy, đồ án và nghiên cứu các học phần Dữ liệu lớn, Học máy và Phương pháp NCKH.",
    )
    add_bullet(
        doc,
        "Đối với xã hội và doanh nghiệp: ",
        "Cung cấp kiến trúc tham chiếu không phụ thuộc nhà cung cấp độc quyền (no vendor lock-in), hỗ trợ doanh nghiệp vừa và nhỏ cùng các đơn vị Fintech/ngân hàng tại Việt Nam rút ngắn chu kỳ chuẩn bị dữ liệu huấn luyện chống gian lận tài chính và tối ưu chi phí hạ tầng đám mây.",
    )

    # 10. Mục tiêu đề tài
    add_section_heading(
        doc,
        "10. Mục tiêu đề tài",
        "(Nêu mục tiêu chung, các mục tiêu cụ thể phù hợp với tên đề tài, tính cấp thiết của đề tài, kết quả cuối cùng mà đề tài hướng đến):",
        space_before=8,
    )
    add_sub_heading(doc, "10.1. Mục tiêu chung")
    add_p(
        doc,
        "Xây dựng, tích hợp và đánh giá thực nghiệm một khung tối ưu hóa xuyên tầng mã nguồn mở (OpenML-LakeOpt) cho đường ống dữ liệu học máy trên nền tảng Data Lakehouse 5 tầng, đồng thời thiết lập bộ kiểm chứng hiệu năng đầu-cuối ứng dụng cho bài toán phát hiện gian lận giao dịch tài chính, nhằm rút ngắn mạnh thời gian chuẩn bị – nạp dữ liệu huấn luyện, triệt tiêu hoàn toàn hiện tượng rò rỉ dữ liệu thời gian và cung cấp sản phẩm nghiên cứu tái lập mở.",
        size=11.8,
    )
    add_sub_heading(doc, "10.2. Các mục tiêu cụ thể")
    add_bullet(
        doc,
        "Mục tiêu 1 (MT1 – Thiết kế kiến trúc 5 tầng mở và cơ chế tối ưu xuyên tầng): ",
        "Thiết kế hoàn chỉnh mô hình tích hợp 5 tầng mã nguồn mở trên nền tảng lưu trữ đối tượng chuẩn S3 (MinIO) kèm giao thức truyền gợi ý ngữ nghĩa xuyên tầng (Cross-layer Semantic Hinting) tự động ánh xạ danh sách cột thực dùng, khóa thực thể và cửa sổ thời gian từ tầng ML/Feature Store xuống cấu hình phân vùng, gom tệp nhỏ, Z-Order của Delta Lake và đọc cắt cột/lọc sớm qua DuckDB + Apache Arrow Zero-copy.",
    )
    add_bullet(
        doc,
        "Mục tiêu 2 (MT2 – Xây dựng lớp Feature Store chống rò rỉ dữ liệu và đường ống nạp ML tối ưu): ",
        "Cài đặt thuật toán ghép đặc trưng theo mốc thời gian (Point-in-Time Join) có rút gọn Semijoin, ước lượng phân bố và cơ chế tái sử dụng tập đặc trưng đã vật chất hóa (theo nguyên lý FeathrPO), nối trực tiếp vào đường ống tf.data (AUTOTUNE, prefetch và bộ nhớ đệm chia sẻ giữa các vòng dò siêu tham số), đảm bảo 0% rò rỉ dữ liệu tương lai và rút ngắn tối thiểu 40%–60% tổng thời gian tạo và nạp tập huấn luyện so với đường ống cơ sở (Spark + Parquet tuần tự).",
    )
    add_bullet(
        doc,
        "Mục tiêu 3 (MT3 – Thiết lập Bộ kiểm chứng đầu-cuối 5 bước tăng dần trên dữ liệu tài chính): ",
        "Tự động hóa giao thức kiểm chứng đối chứng 5 bước tăng dần (Ablation Benchmark) trên cùng hạ tầng đối với hai tập dữ liệu phát hiện gian lận tài chính (PaySim 6,36 triệu giao dịch và TPCx-AI UC10 ở các mức SF1–SF10); định lượng đầy đủ thời gian thực thi (Trung vị, P95), thông lượng I/O, tỷ lệ nén, tài nguyên CPU/RAM và chất lượng mô hình phân loại gian lận (PR-AUC, ROC-AUC, F1-Score).",
    )
    add_bullet(
        doc,
        "Mục tiêu 4 (MT4 – Đóng gói sản phẩm khoa học mở và đề xuất lộ trình phát triển): ",
        "Đóng gói hoàn chỉnh kho mã nguồn mở bằng Docker (tái lập 100% quy trình thực nghiệm và biểu đồ), viết và nộp ít nhất 01 bài báo khoa học cấp Trường/Quốc gia cùng bộ khuyến nghị cấu hình và lộ trình phát triển hướng tới AI-Ready Lakehouse.",
    )

    # 11. Đối tượng và phạm vi nghiên cứu
    add_section_heading(
        doc,
        "11. Đối tượng và phạm vi nghiên cứu",
        "(xác định rõ đối tượng nghiên cứu, phạm vi nghiên cứu phù hợp với tên đề tài, mục tiêu của đề tài):",
        space_before=8,
    )
    add_bullet(
        doc,
        "Đối tượng nghiên cứu: ",
        "Kiến trúc tích hợp 5 tầng và các cơ chế tương tác, tối ưu hóa xuyên tầng trong đường ống cung cấp dữ liệu học máy trên Data Lakehouse đám mây (nén tệp cột, bảng ACID, thực thi vector hóa, ghép đặc trưng Point-in-Time Join và đường ống nạp dữ liệu tf.data); giao thức kiểm chứng hiệu năng đầu-cuối và các sự đánh đổi kỹ thuật trên bài toán phát hiện gian lận giao dịch tài chính.",
    )
    add_bullet(
        doc,
        "Phạm vi công nghệ (100% mã nguồn mở): ",
        "MinIO (Object Storage tương thích S3); Apache Parquet (Zstd/Snappy/Dictionary/RLE và đối chứng nguyên lý nén nhẹ từ BtrBlocks); Delta Lake (tầng bảng ACID); DuckDB + Apache Arrow Zero-copy (động cơ vector hóa C++/SIMD đối chứng với Apache Spark làm mốc nền); mô-đun Feature Store tối ưu PIT Join bằng Python/SQL áp dụng nguyên lý FeathrPO; TensorFlow tf.data và các mô hình phân loại gian lận (LightGBM, XGBoost, MLP).",
    )
    add_bullet(
        doc,
        "Phạm vi dữ liệu, không gian và thời gian: ",
        "Tập trung vào dữ liệu bảng chuỗi thời gian giao dịch tài chính gồm PaySim (6.362.620 dòng, ~493 MB) và TPCx-AI UC10 (SF1, SF3, SF10); chưa mở rộng sang dữ liệu video/âm thanh thô hoặc huấn luyện tiền LLM quy mô đa trăm GPU. Triển khai thực nghiệm trên hạ tầng container Docker và máy chủ thí nghiệm tại Khoa Công nghệ Thông tin, Trường Đại học Sài Gòn trong thời gian 08 tháng.",
    )

    # 12. Phương pháp nghiên cứu
    add_section_heading(
        doc,
        "12. Phương pháp nghiên cứu",
        "(trình bày cụ thể cách tiếp cận, các nguồn dữ liệu và cách thu thập dữ liệu; Mô tả chi tiết phương pháp, quy trình chọn mẫu và cách thức thu thập và phân tích số liệu; lý giải việc lựa chọn của tác giả):",
        space_before=8,
    )
    add_sub_heading(doc, "12.1. Cách tiếp cận nghiên cứu")
    add_p(
        doc,
        "Đề tài kết hợp ba cách tiếp cận khoa học bổ trợ: (i) Tiếp cận hệ thống phân tầng nhằm theo dõi sự dịch chuyển nút thắt hiệu năng xuyên 5 tầng theo Định luật Amdahl; (ii) Tiếp cận thực nghiệm đối chứng tăng dần (Experimental Ablation Research) kích hoạt từng tầng tối ưu trên cùng một hệ quy chiếu phần cứng/dữ liệu để cô lập chính xác đóng góp của từng kỹ thuật; và (iii) Tiếp cận tái lập mở (Reproducible Research) thông qua đóng gói hạ tầng bằng Docker Compose.",
        size=11.8,
    )
    add_sub_heading(doc, "12.2. Nguồn dữ liệu, quy trình thu thập và chọn mẫu")
    add_bullet(
        doc,
        "Nguồn dữ liệu thứ cấp: ",
        "Khai thác có hệ thống từ ACM Digital Library, VLDB Endowment, IEEE Xplore, Scopus và Web of Science (2020–2026) theo chuẩn Q1/CORE A*.",
    )
    add_bullet(
        doc,
        "Nguồn dữ liệu thực nghiệm sơ cấp: ",
        "Sử dụng bộ dữ liệu giao dịch tài chính PaySim từ Kaggle (6.362.620 bản ghi, 743 bước thời gian trong 30 ngày, tỷ lệ gian lận 0,129% mất cân bằng nghiêm trọng) kết hợp sinh bảng đặc trưng lịch sử tài khoản theo cửa sổ trượt (1 giờ, 24 giờ, 7 ngày) để tạo bài toán Point-in-Time Join thực tế; đồng thời sử dụng bộ sinh chuẩn TPCx-AI UC10 ở ba mức quy mô (SF1, SF3, SF10) để đánh giá khả năng mở rộng.",
    )
    add_bullet(
        doc,
        "Quy trình chọn mẫu và chia tập chống rò rỉ dữ liệu: ",
        "Áp dụng phân tầng theo trục thời gian nghiêm ngặt (Temporal Split: 70% Huấn luyện ngày 1–21, 15% Kiểm định ngày 22–25, 15% Kiểm thử ngày 26–30) kết hợp điều kiện nhân quả t_feat ≤ t_obs, đảm bảo 0% rò rỉ nhãn tương lai.",
    )

    add_sub_heading(doc, "12.3. Giao thức kiểm chứng 5 bước tăng dần và phương pháp thu thập, phân tích số liệu")
    add_styled_table(
        doc,
        ["Cấu hình", "Thành phần kích hoạt tăng dần", "Mục tiêu đo đạc / Giả thuyết kiểm chứng"],
        [
            [
                "B0\n(Baseline)",
                "Apache Spark + tệp CSV/Parquet cơ sở, PIT Join trực tiếp không lọc, nạp dữ liệu Python tuần tự",
                "Thiết lập mốc cơ sở (1,0×) về thời gian, I/O và chi phí tính toán cho đường ống chưa tối ưu.",
            ],
            [
                "S1\n(+ Tầng 1)",
                "Tối ưu định dạng cột (Parquet Zstd/Snappy/Dictionary/RLE) + đẩy phép chiếu & lọc sớm (Projection/Predicate Pushdown)",
                "Đo tỷ lệ nén dung lượng đĩa, giảm lượng byte đọc qua MinIO S3 và cải thiện tốc độ giải nén.",
            ],
            [
                "S2\n(+ Tầng 2)",
                "Chuyển sang bảng Delta Lake (_delta_log, phân vùng ngày/loại giao dịch, OPTIMIZE gom tệp nhỏ + Z-Order)",
                "Đo tỷ lệ tệp bỏ qua (Data Skipping), tốc độ truy vấn lát cắt thời gian và xác nhận tính ACID/Time Travel.",
            ],
            [
                "S3\n(+ Tầng 3)",
                "Tích hợp động cơ vector hóa C++/SIMD DuckDB đọc trực tiếp bảng Delta Lake & trao đổi qua Apache Arrow Zero-copy",
                "Đo mức giảm chi phí CPU/JVM và loại bỏ chi phí tuần tự hóa khi chuyển dữ liệu sang Python ML.",
            ],
            [
                "S4\n(+ Tầng 4)",
                "Bật lớp Feature Store tối ưu PIT Join (Semijoin Reduction theo [min_ts, max_ts], ước lượng phân vị, tái sử dụng delta)",
                "Đo mức cắt giảm thời gian ghép chuỗi thời gian, lượng shuffle và xác minh 0% rò rỉ dữ liệu tương lai.",
            ],
            [
                "S5\n(+ Tầng 5)",
                "Kích hoạt trọn vẹn đường ống tf.data (interleave, map song song, prefetch, AUTOTUNE) + bộ nhớ đệm chia sẻ liên tác vụ",
                "Đo thông lượng nạp mẫu (samples/giây), mức tận dụng CPU/GPU và tổng thời gian 10 lượt dò siêu tham số.",
            ],
        ],
        widths_cm=[2.1, 7.6, 7.0],
        col_aligns=[WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.JUSTIFY, WD_ALIGN_PARAGRAPH.JUSTIFY],
        font_size=9.6,
        header_size=10.0,
    )

    add_p(
        doc,
        "Mỗi cấu hình chạy lặp lại tối thiểu 05 lần độc lập ở cả hai trạng thái Cold Cache (xóa bộ nhớ đệm trang OS trước mỗi lượt) và Warm Cache; thu thập tự động thời gian (time.perf_counter), I/O MinIO và CPU/RAM (psutil, tracemalloc). Số liệu được phân tích bằng Trung vị (Median), Phân vị P95, Hệ số tăng tốc (Speedup), Tỷ lệ tiết kiệm thời gian % Time Saved = (1 − 1/Speedup) × 100%, kiểm định ý nghĩa thống kê phi tham số (Mann-Whitney U / Wilcoxon, α = 0,05), đồng thời đối chiếu chất lượng mô hình phát hiện gian lận bằng PR-AUC, ROC-AUC và F1-Score.",
        size=11.8,
    )
    add_mixed_p(
        doc,
        [
            ("Lý giải lựa chọn phương pháp: ", True, False),
            (
                "Thiết kế thực nghiệm đối chứng tăng dần trên 100% công nghệ mã nguồn mở khắc phục triệt để nhược điểm so sánh khập khiễng giữa các benchmark rời rạc của 5 bài báo gốc, bảo đảm chi phí thực hiện phù hợp ngân sách đề tài sinh viên nhưng vẫn giữ trọn giá trị khoa học và khả năng tái lập cao.",
                False,
                False,
            ),
        ],
        size=11.8,
    )


def build_sections_13_to_16(doc):
    # 13. Nội dung nghiên cứu và tiến độ thực hiện
    add_section_heading(doc, "13. Nội dung nghiên cứu và tiến độ thực hiện", space_before=8)
    add_mixed_p(
        doc,
        [("13.1. Nội dung nghiên cứu ", True, False), ("(nêu rõ từng nội dung gắn với các mục tiêu cụ thể)", False, True)],
        size=12,
        space_before=2,
        space_after=4,
        keep_with_next=True,
    )
    add_bullet(
        doc,
        "Nội dung 1 (Gắn với MT1): ",
        "Hoàn thiện tổng quan tài liệu trong và ngoài nước; thiết kế chi tiết kiến trúc 5 tầng mở OpenML-LakeOpt, đặc tả giao thức truyền gợi ý ngữ nghĩa xuyên tầng (Semantic Hint Specification) và lược đồ Medallion (Bronze → Silver → Gold) trên MinIO S3.",
    )
    add_bullet(
        doc,
        "Nội dung 2 (Gắn với MT1 & MT2): ",
        "Dựng hạ tầng Docker (MinIO, Delta Lake, Spark, DuckDB, Apache Arrow); chuẩn hóa bộ dữ liệu PaySim (6,36M dòng) & TPCx-AI UC10; cài đặt và khảo sát tối ưu nén cột, phân vùng thời gian, gom tệp nhỏ (OPTIMIZE), phân cụm Z-Order và luồng đọc DuckDB → Arrow Zero-copy.",
    )
    add_bullet(
        doc,
        "Nội dung 3 (Gắn với MT2): ",
        "Xây dựng mô-đun Feature Store tối ưu Point-in-Time Join đa bảng (rút gọn Semijoin, ước lượng phân vị, tái sử dụng bảng đặc trưng delta, bộ kiểm thử tự động 0% Data Leakage) và tích hợp đường ống nạp huấn luyện tf.data (AUTOTUNE, prefetch, bộ nhớ đệm chia sẻ liên tác vụ) cho mô hình phát hiện gian lận (LightGBM, XGBoost, MLP).",
    )
    add_bullet(
        doc,
        "Nội dung 4 (Gắn với MT3): ",
        "Triển khai và chạy tự động Bộ kiểm chứng đầu-cuối 5 bước tăng dần (B0, S1–S5) ở hai chế độ Cold/Warm Cache trên PaySim và TPCx-AI UC10 (SF1–SF10); phân tích thống kê (Median, P95, kiểm định phi tham số), đối chiếu PR-AUC/F1-Score và tổng hợp các sự đánh đổi liên tầng.",
    )
    add_bullet(
        doc,
        "Nội dung 5 (Gắn với MT4): ",
        "Đóng gói kho mã nguồn mở tái lập hoàn chỉnh bằng Docker trên GitHub; hoàn thiện Báo cáo tổng kết đề tài NCKHSV, biên soạn và nộp 01 bài báo khoa học cùng lộ trình phát triển hệ thống.",
    )

    add_sub_heading(doc, "13.2. Tiến độ thực hiện", space_before=6)
    add_styled_table(
        doc,
        ["STT", "Công việc chủ yếu", "Thời gian\n(bắt đầu – kết thúc)", "Người thực hiện"],
        [
            [
                "1",
                "Hoàn thiện tổng quan trong & ngoài nước; thiết kế kiến trúc OpenML-LakeOpt và giao thức truyền gợi ý ngữ nghĩa xuyên tầng.",
                "12/2026 – 01/2027\n(Tháng 1–2)",
                "Võ Huỳnh Minh Sang (chủ trì) và cả nhóm",
            ],
            [
                "2",
                "Dựng hạ tầng Docker (MinIO, Delta Lake, Spark, DuckDB, Arrow); nạp chuẩn hóa PaySim & TPCx-AI UC10; thực nghiệm Tầng 1–2.",
                "01/2027 – 02/2027\n(Tháng 2–3)",
                "Nguyễn Đình Cường,\nVõ Huỳnh Minh Sang",
            ],
            [
                "3",
                "Tích hợp DuckDB + Arrow Zero-copy (Tầng 3); cài đặt lớp Feature Store tối ưu PIT Join (Semijoin, tái sử dụng, kiểm thử chống rò rỉ — Tầng 4).",
                "03/2027 – 04/2027\n(Tháng 4–5)",
                "Châu Quốc Bảo,\nNguyễn Hoàng Long",
            ],
            [
                "4",
                "Xây dựng đường ống nạp tf.data (AUTOTUNE, cache chia sẻ — Tầng 5); tích hợp trọn vẹn 5 tầng và huấn luyện mô hình ML phát hiện gian lận.",
                "04/2027 – 05/2027\n(Tháng 5–6)",
                "Võ Huỳnh Minh Sang,\nNguyễn Hoàng Long",
            ],
            [
                "5",
                "Chạy Bộ kiểm chứng đầu-cuối 5 bước (B0, S1–S5) chế độ Cold/Warm Cache; xử lý thống kê, vẽ biểu đồ định lượng và phân tích đánh đổi.",
                "05/2027 – 06/2027\n(Tháng 6–7)",
                "Châu Quốc Bảo (chủ trì),\nNguyễn Đình Cường,\nNguyễn Hoàng Long",
            ],
            [
                "6",
                "Đóng gói mã nguồn mở & tài liệu tái lập; hoàn thiện Báo cáo tổng kết đề tài, viết và nộp bài báo khoa học; chuẩn bị bảo vệ nghiệm thu.",
                "06/2027 – 07/2027\n(Tháng 7–8)",
                "Võ Huỳnh Minh Sang (chủ trì) và cả nhóm",
            ],
        ],
        widths_cm=[1.0, 8.2, 3.6, 3.9],
        col_aligns=[
            WD_ALIGN_PARAGRAPH.CENTER,
            WD_ALIGN_PARAGRAPH.JUSTIFY,
            WD_ALIGN_PARAGRAPH.CENTER,
            WD_ALIGN_PARAGRAPH.LEFT,
        ],
        font_size=9.8,
    )

    # 14. Sản phẩm khoa học và công nghệ
    add_section_heading(
        doc,
        "14. Sản phẩm khoa học và công nghệ của đề tài",
        "(Không kể Báo cáo tổng kết)",
        space_before=6,
    )
    add_styled_table(
        doc,
        ["STT", "Chủng loại sản phẩm", "Yêu cầu về chất lượng cần đạt của sản phẩm", "Số lượng\n(đơn vị)"],
        [
            [
                "1",
                "Bài báo khoa học",
                "Trình bày kiến trúc khung tối ưu xuyên tầng OpenML-LakeOpt và kết quả kiểm chứng thực nghiệm đầu-cuối trên bài toán phát hiện gian lận tài chính; gửi đăng Tạp chí Khoa học Trường ĐH Sài Gòn hoặc Kỷ yếu Hội thảo Khoa học Sinh viên / Hội nghị quốc gia chuyên ngành CNTT (FAIR/RIVF); đáp ứng chuẩn trích dẫn IEEE và liêm chính học thuật.",
                "01 bài",
            ],
            [
                "2",
                "Sản phẩm phần mềm / Bộ mã nguồn kiểm chứng mở",
                "Kho mã nguồn mở OpenML-LakeOpt đóng gói bằng Docker (MinIO + Delta Lake + DuckDB/Arrow + mô-đun PIT Join Feature Store + tf.data + bộ kịch bản benchmark 5 bước tự động trên PaySim & TPCx-AI UC10), kèm tài liệu hướng dẫn tái lập 100% kết quả thực nghiệm.",
                "01 bộ",
            ],
        ],
        widths_cm=[1.0, 3.5, 10.2, 2.0],
        col_aligns=[
            WD_ALIGN_PARAGRAPH.CENTER,
            WD_ALIGN_PARAGRAPH.LEFT,
            WD_ALIGN_PARAGRAPH.JUSTIFY,
            WD_ALIGN_PARAGRAPH.CENTER,
        ],
        font_size=10.0,
    )
    add_mixed_p(
        doc,
        [
            ("Cam kết của chủ nhiệm đề tài: ", True, True),
            ("kết quả thực hiện đề tài này không trùng lặp với sản phẩm, công trình khoa học khác đã công bố.", False, True),
        ],
        size=11.5,
        space_after=6,
    )

    # 15. Khả năng ứng dụng và phát triển
    add_section_heading(doc, "15. Khả năng ứng dụng và phát triển của đề tài", space_before=6)
    add_sub_heading(doc, "15.1. Khả năng ứng dụng thực tiễn")
    add_bullet(
        doc,
        "Trong đào tạo và nghiên cứu tại Trường Đại học Sài Gòn: ",
        "Bộ công cụ OpenML-LakeOpt đóng gói bằng Docker chạy trực tiếp trên máy tính phòng thực hành của Khoa CNTT, trở thành mô hình thực nghiệm chuẩn hóa phục vụ giảng dạy và đồ án các học phần Nhập môn Dữ liệu lớn, Kho dữ liệu, Học máy và Phương pháp NCKH.",
    )
    add_bullet(
        doc,
        "Trong doanh nghiệp vừa và nhỏ và lĩnh vực Tài chính – Fintech: ",
        "Kiến trúc tham chiếu 100% mã nguồn mở giúp các đội ngũ kỹ thuật dữ liệu xây dựng đường ống huấn luyện mô hình phát hiện gian lận thanh toán, chấm điểm tín dụng và quản trị đặc trưng chuỗi thời gian với chi phí tối ưu, không phụ thuộc nền tảng đám mây độc quyền (vendor lock-in).",
    )
    add_sub_heading(doc, "15.2. Hướng phát triển của đề tài trong tương lai (Lộ trình 03 giai đoạn)")
    add_bullet(
        doc,
        "Giai đoạn 1 – Tự động hóa tối ưu hóa chi phí xuyên tầng (Unified Cross-layer Cost-based Optimizer): ",
        "Nâng cấp cơ chế truyền gợi ý ngữ nghĩa bán tự động thành bộ tối ưu tự hành kết hợp ước lượng phân vị KLL sketches và mô hình học máy dự báo chi phí I/O–CPU, tự động chọn lược đồ nén, khóa Z-Order, bảng đặc trưng cần vật chất hóa và ngân sách bộ nhớ đệm chia sẻ liên tác vụ.",
    )
    add_bullet(
        doc,
        "Giai đoạn 2 – Mở rộng sang kiến trúc AI-Ready Lakehouse đa phương thức và Vector/RAG: ",
        "Mở rộng tầng bảng Delta Lake để lưu trữ nguyên bản dữ liệu phi cấu trúc (ảnh, văn bản chứng từ) kèm cột vector nhúng độ chính xác thấp (FP16, BF16, quantized vectors), tích hợp chỉ mục tìm kiếm vector gần đúng (HNSW/IVF-PQ) vào động cơ vector hóa và hỗ trợ toán tử gộp chuỗi phục vụ truy xuất tăng cường (RAG) và tinh chỉnh mô hình ngôn ngữ lớn (LLM).",
    )
    add_bullet(
        doc,
        "Giai đoạn 3 – Mở rộng cụm phân tán đám mây và phục vụ đặc trưng thời gian thực (Online Feature Serving): ",
        "Triển khai khung giải pháp trên cụm đa nút Kubernetes với Apache Arrow Flight và tf.data.service, đồng thời đồng bộ luồng đặc trưng từ Delta Lake Streaming sang kho truy xuất độ trễ mili giây (Redis/RocksDB) cho bài toán cảnh báo gian lận thanh toán thời gian thực.",
    )

    # 16. Kinh phí thực hiện đề tài NCKH của sinh viên
    add_section_heading(doc, "16. Kinh phí thực hiện đề tài NCKH của sinh viên", space_before=8)

    # Khung tóm tắt kinh phí + bảng 4 mục (khớp layout trang 3–4 biểu mẫu SGU)
    tbl_bud = doc.add_table(rows=7, cols=3)
    tbl_bud.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl_bud, val="single", sz="4", color="000000")

    # Hàng 0: Merge 3 cột ghi Tổng kinh phí & diễn giải
    c_top = tbl_bud.rows[0].cells[0].merge(tbl_bud.rows[0].cells[2])
    set_row_cant_split(tbl_bud.rows[0])
    set_cell_margins(c_top, top=70, bottom=70, left=100, right=100)
    p_top = c_top.paragraphs[0]
    p_top.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_top.paragraph_format.space_after = Pt(2)
    p_top.paragraph_format.line_spacing = 1.15
    for seg_txt, b, it in [
        ("Tổng kinh phí: ", False, False),
        ("3.000.000 đ ", True, False),
        ("(theo mức tham chiếu đề tài Loại C – điều chỉnh theo khung kinh phí hiện hành của Trường)\n", False, True),
        ("Trong đó: Ngân sách Nhà nước: ", False, False),
        ("3.000.000 đ", True, False),
        ("          Các nguồn kinh phí khác: ", False, False),
        ("0 đ\n", True, False),
        ("Dự trù kinh phí theo các mục chi ", False, False),
        ("(dự trù kinh phí cho mỗi mục nhỏ và được trình bày phù hợp với mục tiêu, nội dung và phương pháp nghiên cứu):\n", False, True),
        ("Đơn vị tính: đồng", False, True),
    ]:
        set_run(p_top.add_run(seg_txt), size=10.8, bold=b, italic=it)

    p_words = c_top.add_paragraph()
    p_words.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_words.paragraph_format.space_before = Pt(2)
    p_words.paragraph_format.space_after = Pt(0)
    set_run(p_words.add_run("Số tiền bằng chữ: Ba triệu đồng chẵn."), size=10.8, bold=False, italic=True)

    # Hàng 1: Tiêu đề cột
    set_row_cant_split(tbl_bud.rows[1])
    for j, h in enumerate(["TT", "Nội dung chi", "Kinh phí"]):
        set_cell_shading(tbl_bud.rows[1].cells[j], GRAY_HEADER)
        fill_cell(tbl_bud.rows[1].cells[j], h, size=10.8, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)

    budget_rows = [
        (
            "1",
            [
                ("Chi tiền công thực hiện đề tài: ", True, False),
                ("(ghi tổng số theo mục này)\n", False, True),
                ("- Thù lao chủ nhiệm đề tài, quản lý chung: 500.000\n", False, False),
                ("- Điều tra, khảo sát ban đầu, xây dựng đề cương, thuyết minh...: 500.000\n", False, False),
                ("- Khảo sát, nghiên cứu thực địa, tổng hợp tài liệu, viết báo cáo…: 1.000.000", False, False),
            ],
            "2.000.000",
        ),
        (
            "2",
            [
                ("Chi thuê khoán chuyên môn: ", True, False),
                ("(ghi tổng số theo mục này)\n", False, True),
                ("- Thuê nhập liệu, xử lý số liệu: 0\n", False, False),
                ("- Phân tích mẫu thí nghiệm, đo đạc, xử lý kết quả đo…: 400.000\n", False, False),
                ("- Các công việc thuê khác: 0", False, False),
            ],
            "400.000",
        ),
        (
            "3",
            [
                ("Mua nguyên vật liệu: ", True, False),
                ("(ghi tổng số theo mục này – phải có hóa đơn, xuất VAT nếu vượt quá 200.000đ)\n", False, True),
                ("- Hóa chất: 0\n", False, False),
                ("- Dụng cụ: 0\n", False, False),
                ("- Tài liệu tham khảo: 200.000\n", False, False),
                ("- Các nguyên vật liệu khác phục vụ nghiên cứu: 0", False, False),
            ],
            "200.000",
        ),
        (
            "4",
            [
                ("Chi phí khác: ", True, False),
                ("(ghi tổng số theo mục này – phải có hóa đơn, xuất VAT nếu vượt quá 200.000đ)\n", False, True),
                ("- Phí tham dự hội nghị/hội thảo: 200.000\n", False, False),
                ("- In ấn, pho to: 200.000\n", False, False),
                ("- Thuê phương tiện, địa điểm nghiên cứu, ...: 0", False, False),
            ],
            "400.000",
        ),
    ]

    for idx, (tt, segs, amount) in enumerate(budget_rows, start=2):
        row = tbl_bud.rows[idx]
        set_row_cant_split(row)
        fill_cell(row.cells[0], tt, size=10.5, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
        c_desc = row.cells[1]
        c_desc.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        set_cell_margins(c_desc, top=55, bottom=55, left=85, right=85)
        p_d = c_desc.paragraphs[0]
        p_d.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p_d.paragraph_format.space_before = Pt(1)
        p_d.paragraph_format.space_after = Pt(1)
        p_d.paragraph_format.line_spacing = 1.13
        for s_txt, b, it in segs:
            set_run(p_d.add_run(s_txt), size=10.3, bold=b, italic=it)
        fill_cell(row.cells[2], amount, size=10.5, bold=True, align=WD_ALIGN_PARAGRAPH.RIGHT)

    # Hàng cuối: Tổng số
    r_tot = tbl_bud.rows[6]
    set_row_cant_split(r_tot)
    c_tot_lbl = r_tot.cells[0].merge(r_tot.cells[1])
    fill_cell(c_tot_lbl, "Tổng số", size=11.0, bold=True, align=WD_ALIGN_PARAGRAPH.RIGHT)
    fill_cell(r_tot.cells[2], "3.000.000", size=11.0, bold=True, align=WD_ALIGN_PARAGRAPH.RIGHT)

    set_col_widths(tbl_bud, [1.5, 11.7, 3.5])


def build_signature_block(doc):
    # Bảng 4 cột chữ ký giống trang 4 mẫu SGU
    p_sp = doc.add_paragraph()
    p_sp.paragraph_format.space_before = Pt(8)
    p_sp.paragraph_format.space_after = Pt(2)

    tbl_date = doc.add_table(rows=1, cols=2)
    tbl_date.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl_date, val="none", sz="0", color="FFFFFF")
    fill_cell(tbl_date.rows[0].cells[0], "Ngày … tháng … năm 2026", size=10.8, italic=True, align=WD_ALIGN_PARAGRAPH.CENTER)
    fill_cell(tbl_date.rows[0].cells[1], "Ngày … tháng … năm 2026", size=10.8, italic=True, align=WD_ALIGN_PARAGRAPH.CENTER)
    set_col_widths(tbl_date, [8.35, 8.35])

    tbl_sig = doc.add_table(rows=1, cols=4)
    tbl_sig.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl_sig, val="none", sz="0", color="FFFFFF")
    set_row_cant_split(tbl_sig.rows[0])

    sigs = [
        [("Duyệt của Khoa", True, False)],
        [
            ("Xác nhận của Chủ tịch\nHội đồng xét duyệt\n", True, False),
            ("(chỉ dùng sau khi đã xét duyệt)", False, True),
        ],
        [("Cán bộ hướng dẫn\n", True, False), ("(Ký và ghi rõ họ tên)", False, True)],
        [("Chủ nhiệm đề tài\n", True, False), ("(Ký và ghi rõ họ tên)", False, True)],
    ]
    for j, segs in enumerate(sigs):
        cell = tbl_sig.rows[0].cells[j]
        set_cell_margins(cell, top=20, bottom=20, left=30, right=30)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.line_spacing = 1.15
        for s_txt, b, it in segs:
            set_run(p.add_run(s_txt), size=10.5, bold=b, italic=it)
    set_col_widths(tbl_sig, [3.6, 4.75, 4.15, 4.2])

    # Khối xác nhận của Trường ĐH Sài Gòn
    add_p(
        doc,
        "XÁC NHẬN CỦA TRƯỜNG ĐẠI HỌC SÀI GÒN\nTL. HIỆU TRƯỞNG\nTRƯỞNG PHÒNG QUẢN LÝ KHOA HỌC",
        size=11.5,
        bold=True,
        align=WD_ALIGN_PARAGRAPH.CENTER,
        space_before=54,
        space_after=48,
        line_spacing=1.22,
        keep_with_next=True,
    )
    add_p(
        doc,
        "TS. Nguyễn Đăng Thuấn",
        size=11.5,
        bold=True,
        align=WD_ALIGN_PARAGRAPH.CENTER,
        space_before=0,
        space_after=0,
    )


def build_document():
    doc = docx.Document()

    sec = doc.sections[0]
    sec.page_width = Cm(21.0)
    sec.page_height = Cm(29.7)
    sec.top_margin = Cm(2.0)
    sec.bottom_margin = Cm(2.0)
    sec.left_margin = Cm(2.5)
    sec.right_margin = Cm(1.8)
    add_page_number_footer(sec)

    normal = doc.styles["Normal"]
    normal.font.name = FONT_MAIN
    normal.font.size = Pt(12)
    normal.font.color.rgb = BLACK

    build_header_and_title(doc)
    build_section_1_to_7(doc)
    build_section_8(doc)
    build_sections_9_to_12(doc)
    build_sections_13_to_16(doc)
    build_signature_block(doc)

    DOCX_PATH.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(DOCX_PATH))
    print(f"[OK] Đã tạo file Word: {DOCX_PATH}")

    cmd = [
        "libreoffice",
        "--headless",
        "--convert-to",
        "pdf",
        "--outdir",
        str(PDF_PATH.parent),
        str(DOCX_PATH),
    ]
    subprocess.run(cmd, check=True)
    print(f"[OK] Đã xuất file PDF: {PDF_PATH}")


if __name__ == "__main__":
    build_document()
