# -*- coding: utf-8 -*-
import os
import re
import docx
from docx.shared import Inches, Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=60, bottom=60, left=80, right=80):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(f'<w:tcMar {nsdecls("w")}><w:top w:w="{top}" w:type="dxa"/><w:bottom w:w="{bottom}" w:type="dxa"/><w:left w:w="{left}" w:type="dxa"/><w:right w:w="{right}" w:type="dxa"/></w:tcMar>')
    tcPr.append(tcMar)

def set_clean_cell_border(cell):
    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = parse_xml(f'<w:tcBorders {nsdecls("w")}>\n'
                          f'  <w:top w:val="single" w:sz="6" w:space="0" w:color="000000"/>\n'
                          f'  <w:left w:val="single" w:sz="6" w:space="0" w:color="000000"/>\n'
                          f'  <w:bottom w:val="single" w:sz="6" w:space="0" w:color="000000"/>\n'
                          f'  <w:right w:val="single" w:sz="6" w:space="0" w:color="000000"/>\n'
                          f'</w:tcBorders>')
    tcPr.append(tcBorders)

def set_table_borders(cell):
    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = parse_xml(f'<w:tcBorders {nsdecls("w")}>'
                          f'<w:top w:val="single" w:sz="4" w:space="0" w:color="D3D3D3"/>'
                          f'<w:bottom w:val="single" w:sz="4" w:space="0" w:color="D3D3D3"/>'
                          f'<w:left w:val="none" w:sz="0" w:space="0" w:color="auto"/>'
                          f'<w:right w:val="none" w:sz="0" w:space="0" w:color="auto"/>'
                          f'</w:tcBorders>')
    tcPr.append(tcBorders)

def build_full_chapter_3(output_path):
    doc = docx.Document()

    # Định dạng trang in A4 chuẩn Luận văn tốt nghiệp (Trái 3cm, Phải 2cm, Trên 2cm, Dưới 2cm)
    for section in doc.sections:
        section.page_width = Cm(21.0)
        section.page_height = Cm(29.7)
        section.top_margin = Cm(2.0)
        section.bottom_margin = Cm(2.0)
        section.left_margin = Cm(3.0)
        section.right_margin = Cm(2.0)

    # Base Normal Style: 12pt, Times New Roman, Justified, Single Line Spacing
    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Times New Roman'
    normal_style.font.size = Pt(12)
    normal_style.font.color.rgb = RGBColor(0x11, 0x11, 0x11)
    normal_style.paragraph_format.line_spacing = 1.0
    normal_style.paragraph_format.space_before = Pt(0)
    normal_style.paragraph_format.space_after = Pt(0)
    normal_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    def add_chapter_title(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after = Pt(14)
        p.paragraph_format.line_spacing = 1.15
        run = p.add_run(text)
        run.bold = True
        run.font.name = 'Times New Roman'
        run.font.size = Pt(14)
        run.font.color.rgb = RGBColor(0x00, 0x33, 0x88)
        return p

    def add_h2(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.keep_with_next = True
        p.paragraph_format.line_spacing = 1.0
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        try:
            p.style = doc.styles['Heading 2']
        except Exception:
            pass
        run = p.add_run(text)
        run.bold = True
        run.font.name = 'Times New Roman'
        run.font.size = Pt(13)
        run.font.color.rgb = RGBColor(0x00, 0x33, 0x88)
        return p

    def add_h3(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(9)
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.keep_with_next = True
        p.paragraph_format.line_spacing = 1.0
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        try:
            p.style = doc.styles['Heading 3']
        except Exception:
            pass
        run = p.add_run(text)
        run.bold = True
        run.font.name = 'Times New Roman'
        run.font.size = Pt(12)
        run.font.color.rgb = RGBColor(0x22, 0x22, 0x22)
        return p

    def add_h4(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(7)
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.keep_with_next = True
        p.paragraph_format.line_spacing = 1.0
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        try:
            p.style = doc.styles['Heading 4']
        except Exception:
            pass
        run = p.add_run(text)
        run.bold = True
        run.italic = True
        run.font.name = 'Times New Roman'
        run.font.size = Pt(12)
        run.font.color.rgb = RGBColor(0x33, 0x33, 0x33)
        return p

    def add_h5(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(6)
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.keep_with_next = True
        p.paragraph_format.line_spacing = 1.0
        p.paragraph_format.left_indent = Cm(0.4)
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        try:
            p.style = doc.styles['Heading 5']
        except Exception:
            pass
        run = p.add_run(text)
        run.bold = True
        run.font.name = 'Times New Roman'
        run.font.size = Pt(12)
        run.font.color.rgb = RGBColor(0x00, 0x44, 0x99)
        return p

    def add_body_p(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.line_spacing = 1.0
        p.paragraph_format.first_line_indent = Cm(0.8)
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        run = p.add_run(text)
        run.font.name = 'Times New Roman'
        run.font.size = Pt(12)
        return p

    def add_bullet_p(bold_prefix, text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(1.5)
        p.paragraph_format.space_after = Pt(1.5)
        p.paragraph_format.line_spacing = 1.0
        p.paragraph_format.left_indent = Cm(0.8)
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        run_bullet = p.add_run("• ")
        run_bullet.bold = True
        run_bullet.font.name = 'Times New Roman'
        run_bullet.font.size = Pt(12)
        if bold_prefix:
            run_prefix = p.add_run(bold_prefix)
            run_prefix.bold = True
            run_prefix.font.name = 'Times New Roman'
            run_prefix.font.size = Pt(12)
        run_text = p.add_run(text)
        run_text.font.name = 'Times New Roman'
        run_text.font.size = Pt(12)
        return p

    def add_figure(img_path, caption_text, width_inch=5.9):
        if os.path.exists(img_path):
            p_img = doc.add_paragraph()
            p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_img.paragraph_format.space_before = Pt(7)
            p_img.paragraph_format.space_after = Pt(2)
            run_img = p_img.add_run()
            run_img.add_picture(img_path, width=Inches(width_inch))

            p_cap = doc.add_paragraph()
            p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_cap.paragraph_format.space_before = Pt(2)
            p_cap.paragraph_format.space_after = Pt(7)
            run_cap = p_cap.add_run(caption_text)
            run_cap.italic = True
            run_cap.bold = True
            run_cap.font.name = 'Times New Roman'
            run_cap.font.size = Pt(10.5)
            run_cap.font.color.rgb = RGBColor(0x33, 0x33, 0x33)

    def add_table_custom(headers, rows_data, col_widths, caption_text):
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_before = Pt(7)
        p_cap.paragraph_format.space_after = Pt(2)
        run_cap = p_cap.add_run(caption_text)
        run_cap.bold = True
        run_cap.font.name = 'Times New Roman'
        run_cap.font.size = Pt(11)
        run_cap.font.color.rgb = RGBColor(0x00, 0x33, 0x88)

        table = doc.add_table(rows=len(rows_data) + 1, cols=len(headers))
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        table.autofit = False

        # Header Row
        hdr_cells = table.rows[0].cells
        for i, header_text in enumerate(headers):
            hdr_cells[i].text = header_text
            hdr_cells[i].width = col_widths[i]
            set_cell_background(hdr_cells[i], "003388")
            set_cell_margins(hdr_cells[i], top=70, bottom=70, left=80, right=80)
            set_table_borders(hdr_cells[i])
            for p in hdr_cells[i].paragraphs:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p.paragraph_format.line_spacing = 1.0
                p.paragraph_format.space_before = Pt(0)
                p.paragraph_format.space_after = Pt(0)
                for run in p.runs:
                    run.font.name = 'Times New Roman'
                    run.font.size = Pt(10.5)
                    run.bold = True
                    run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)

        # Data Rows
        for r_idx, row_values in enumerate(rows_data):
            row_cells = table.rows[r_idx + 1].cells
            bg_color = "F8FAFC" if r_idx % 2 == 1 else "FFFFFF"
            for c_idx, val in enumerate(row_values):
                row_cells[c_idx].text = str(val)
                row_cells[c_idx].width = col_widths[c_idx]
                set_cell_background(row_cells[c_idx], bg_color)
                set_cell_margins(row_cells[c_idx], top=60, bottom=60, left=80, right=80)
                set_table_borders(row_cells[c_idx])
                for p in row_cells[c_idx].paragraphs:
                    p.paragraph_format.line_spacing = 1.0
                    p.paragraph_format.space_before = Pt(0)
                    p.paragraph_format.space_after = Pt(0)
                    if c_idx == 0 and len(val) <= 4:
                        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    else:
                        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                    for run in p.runs:
                        run.font.name = 'Times New Roman'
                        run.font.size = Pt(10.5)

        p_sp = doc.add_paragraph()
        p_sp.paragraph_format.space_before = Pt(0)
        p_sp.paragraph_format.space_after = Pt(4)
        p_sp.paragraph_format.line_spacing = 1.0

    # HÀM TẠO BẢNG ĐẶC TẢ USE CASE CHUẨN MẪU (4 HÀNG: Tác nhân, Mô tả, Tiền điều kiện, Luồng xử lý)
    def add_use_case_spec_table_standard(caption_text, tac_nhan_bullets, mo_ta_text, tien_dieu_kien_bullets, luong_xu_ly_steps):
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_before = Pt(7)
        p_cap.paragraph_format.space_after = Pt(3)
        p_cap.paragraph_format.keep_with_next = True
        run_cap = p_cap.add_run(caption_text)
        run_cap.bold = True
        run_cap.font.name = 'Times New Roman'
        run_cap.font.size = Pt(11.5)
        run_cap.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

        col_widths = [Cm(3.8), Cm(12.2)]
        table = doc.add_table(rows=5, cols=2)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        table.autofit = False

        # Header Row
        hdr_cells = table.rows[0].cells
        hdr_cells[0].text = "Thành phần"
        hdr_cells[1].text = "Nội dung"
        for i in range(2):
            cell = hdr_cells[i]
            cell.width = col_widths[i]
            set_clean_cell_border(cell)
            set_cell_margins(cell, top=80, bottom=80, left=100, right=100)
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.line_spacing = 1.0
            for r in p.runs:
                r.font.name = 'Times New Roman'
                r.font.size = Pt(11)
                r.bold = True
                r.font.color.rgb = RGBColor(0, 0, 0)

        # 4 Hàng dữ liệu
        rows_data = [
            ("Tác nhân", tac_nhan_bullets, 'bullet'),
            ("Mô tả", mo_ta_text, 'text'),
            ("Tiền điều kiện", tien_dieu_kien_bullets, 'bullet'),
            ("Luồng xử lý", luong_xu_ly_steps, 'numbered')
        ]

        for r_idx, (title, content, c_type) in enumerate(rows_data, start=1):
            c0 = table.rows[r_idx].cells[0]
            c1 = table.rows[r_idx].cells[1]
            c0.width = col_widths[0]
            c1.width = col_widths[1]
            set_clean_cell_border(c0)
            set_clean_cell_border(c1)
            set_cell_margins(c0, top=90, bottom=90, left=100, right=100)
            set_cell_margins(c1, top=90, bottom=90, left=120, right=120)

            c0.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            p0 = c0.paragraphs[0]
            p0.text = title
            p0.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p0.paragraph_format.space_before = Pt(2)
            p0.paragraph_format.space_after = Pt(2)
            p0.paragraph_format.line_spacing = 1.0
            for r in p0.runs:
                r.font.name = 'Times New Roman'
                r.font.size = Pt(11)
                r.bold = True
                r.font.color.rgb = RGBColor(0, 0, 0)

            c1.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.TOP
            if c_type == 'bullet':
                for b_idx, bullet in enumerate(content):
                    p = c1.paragraphs[0] if b_idx == 0 else c1.add_paragraph()
                    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                    p.paragraph_format.space_before = Pt(1.5)
                    p.paragraph_format.space_after = Pt(1.5)
                    p.paragraph_format.line_spacing = 1.0
                    r_b = p.add_run("•  ")
                    r_b.bold = True
                    r_b.font.name = 'Times New Roman'
                    r_b.font.size = Pt(11)
                    r_t = p.add_run(bullet)
                    r_t.font.name = 'Times New Roman'
                    r_t.font.size = Pt(11)
            elif c_type == 'text':
                p = c1.paragraphs[0]
                p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                p.paragraph_format.space_before = Pt(2)
                p.paragraph_format.space_after = Pt(2)
                p.paragraph_format.line_spacing = 1.0
                r_t = p.add_run(content)
                r_t.font.name = 'Times New Roman'
                r_t.font.size = Pt(11)
            elif c_type == 'numbered':
                for s_idx, step in enumerate(content):
                    p = c1.paragraphs[0] if s_idx == 0 else c1.add_paragraph()
                    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                    p.paragraph_format.space_before = Pt(1.5)
                    p.paragraph_format.space_after = Pt(1.5)
                    p.paragraph_format.line_spacing = 1.0
                    match = re.match(r'^(\d+\.\s*)(.*)', step)
                    if match:
                        prefix, body = match.group(1), match.group(2)
                    else:
                        prefix, body = f"{s_idx+1}. ", step
                    r_num = p.add_run(prefix)
                    r_num.bold = True
                    r_num.font.name = 'Times New Roman'
                    r_num.font.size = Pt(11)
                    r_b = p.add_run(body)
                    r_b.font.name = 'Times New Roman'
                    r_b.font.size = Pt(11)

        p_sp = doc.add_paragraph()
        p_sp.paragraph_format.space_before = Pt(0)
        p_sp.paragraph_format.space_after = Pt(4)
        p_sp.paragraph_format.line_spacing = 1.0

    # HÀM TẠO BẢNG ĐẶC TẢ QUY TRÌNH HOẠT ĐỘNG (ACTIVITY DIAGRAM SPEC TABLE)
    def add_activity_spec_table_standard(caption_text, swimlanes_list, tien_dieu_kien_text, luong_xu_ly_steps, hau_dieu_kien_text):
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_before = Pt(7)
        p_cap.paragraph_format.space_after = Pt(3)
        p_cap.paragraph_format.keep_with_next = True
        run_cap = p_cap.add_run(caption_text)
        run_cap.bold = True
        run_cap.font.name = 'Times New Roman'
        run_cap.font.size = Pt(11.5)
        run_cap.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

        col_widths = [Cm(3.8), Cm(12.2)]
        table = doc.add_table(rows=5, cols=2)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        table.autofit = False

        # Header Row
        hdr_cells = table.rows[0].cells
        hdr_cells[0].text = "Thành phần"
        hdr_cells[1].text = "Nội dung chi tiết"
        for i in range(2):
            cell = hdr_cells[i]
            cell.width = col_widths[i]
            set_clean_cell_border(cell)
            set_cell_margins(cell, top=80, bottom=80, left=100, right=100)
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.line_spacing = 1.0
            for r in p.runs:
                r.font.name = 'Times New Roman'
                r.font.size = Pt(11)
                r.bold = True
                r.font.color.rgb = RGBColor(0, 0, 0)

        # 4 Hàng dữ liệu
        rows_data = [
            ("Các làn phân quyền\n(Swimlanes)", swimlanes_list, 'swimlanes'),
            ("Tiền điều kiện", tien_dieu_kien_text, 'text'),
            ("Luồng xử lý chính", luong_xu_ly_steps, 'steps_with_bullets'),
            ("Hậu điều kiện", hau_dieu_kien_text, 'text')
        ]

        for r_idx, (title, content, c_type) in enumerate(rows_data, start=1):
            c0 = table.rows[r_idx].cells[0]
            c1 = table.rows[r_idx].cells[1]
            c0.width = col_widths[0]
            c1.width = col_widths[1]
            set_clean_cell_border(c0)
            set_clean_cell_border(c1)
            set_cell_margins(c0, top=90, bottom=90, left=100, right=100)
            set_cell_margins(c1, top=90, bottom=90, left=120, right=120)

            c0.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            p0 = c0.paragraphs[0]
            p0.text = title
            p0.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p0.paragraph_format.space_before = Pt(2)
            p0.paragraph_format.space_after = Pt(2)
            p0.paragraph_format.line_spacing = 1.0
            for r in p0.runs:
                r.font.name = 'Times New Roman'
                r.font.size = Pt(11)
                r.bold = True
                r.font.color.rgb = RGBColor(0, 0, 0)

            c1.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.TOP
            if c_type == 'swimlanes':
                for s_idx, lane in enumerate(content):
                    p = c1.paragraphs[0] if s_idx == 0 else c1.add_paragraph()
                    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    p.paragraph_format.space_before = Pt(1.5)
                    p.paragraph_format.space_after = Pt(1.5)
                    p.paragraph_format.line_spacing = 1.0
                    r_num = p.add_run(f"{s_idx+1}. ")
                    r_num.font.name = 'Times New Roman'
                    r_num.font.size = Pt(11)
                    r_lane = p.add_run(lane)
                    r_lane.font.name = 'Times New Roman'
                    r_lane.font.size = Pt(11)
            elif c_type == 'text':
                p = c1.paragraphs[0]
                p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                p.paragraph_format.space_before = Pt(2)
                p.paragraph_format.space_after = Pt(2)
                p.paragraph_format.line_spacing = 1.0
                r_t = p.add_run(content)
                r_t.font.name = 'Times New Roman'
                r_t.font.size = Pt(11)
            elif c_type == 'steps_with_bullets':
                for s_idx, item in enumerate(content):
                    p = c1.paragraphs[0] if s_idx == 0 else c1.add_paragraph()
                    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                    p.paragraph_format.space_before = Pt(1.5)
                    p.paragraph_format.space_after = Pt(1.5)
                    p.paragraph_format.line_spacing = 1.0
                    if item.startswith("- "):
                        p.paragraph_format.left_indent = Cm(0.6)
                        sub_text = item[2:]
                        match_colon = re.match(r'^([^:]+:)(.*)', sub_text)
                        r_dash = p.add_run("- ")
                        r_dash.font.name = 'Times New Roman'
                        r_dash.font.size = Pt(11)
                        if match_colon:
                            r_lbl = p.add_run(match_colon.group(1))
                            r_lbl.font.name = 'Times New Roman'
                            r_lbl.font.size = Pt(11)
                            r_lbl.italic = True
                            r_rest = p.add_run(match_colon.group(2))
                            r_rest.font.name = 'Times New Roman'
                            r_rest.font.size = Pt(11)
                        else:
                            r_rest = p.add_run(sub_text)
                            r_rest.font.name = 'Times New Roman'
                            r_rest.font.size = Pt(11)
                    else:
                        match_num = re.match(r'^(\d+\.\s*)([^\.:]+[\.:])(.*)', item)
                        if match_num:
                            p.paragraph_format.left_indent = Cm(0.0)
                            r_num = p.add_run(match_num.group(1))
                            r_num.font.name = 'Times New Roman'
                            r_num.font.size = Pt(11)
                            r_num.bold = True
                            r_tag = p.add_run(match_num.group(2))
                            r_tag.font.name = 'Times New Roman'
                            r_tag.font.size = Pt(11)
                            r_tag.bold = True
                            r_body = p.add_run(match_num.group(3))
                            r_body.font.name = 'Times New Roman'
                            r_body.font.size = Pt(11)
                        else:
                            r_t = p.add_run(item)
                            r_t.font.name = 'Times New Roman'
                            r_t.font.size = Pt(11)

        p_sp = doc.add_paragraph()
        p_sp.paragraph_format.space_before = Pt(0)
        p_sp.paragraph_format.space_after = Pt(4)
        p_sp.paragraph_format.line_spacing = 1.0

    # HÀM TẠO BẢNG ĐẶC TẢ TƯƠNG TÁC TUẦN TỰ (SEQUENCE DIAGRAM SPEC TABLE - CHUẨN MẪU HỌC THUẬT)
    # Gồm 5 hàng: 1. Các đối tượng tham gia (Lifelines), 2. Tiền điều kiện, 3. Trình tự thông điệp chính, 4. Xử lý rẽ nhánh (alt), 5. Hậu điều kiện
    def add_sequence_spec_table_standard(caption_text, lifelines_list, tien_dieu_kien_text, messages_steps, alt_fragment_text, hau_dieu_kien_text):
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_before = Pt(7)
        p_cap.paragraph_format.space_after = Pt(3)
        p_cap.paragraph_format.keep_with_next = True
        run_cap = p_cap.add_run(caption_text)
        run_cap.bold = True
        run_cap.font.name = 'Times New Roman'
        run_cap.font.size = Pt(11.5)
        run_cap.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

        col_widths = [Cm(3.8), Cm(12.2)]
        table = doc.add_table(rows=6, cols=2)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        table.autofit = False

        # Header Row
        hdr_cells = table.rows[0].cells
        hdr_cells[0].text = "Thành phần"
        hdr_cells[1].text = "Nội dung chi tiết"
        for i in range(2):
            cell = hdr_cells[i]
            cell.width = col_widths[i]
            set_clean_cell_border(cell)
            set_cell_margins(cell, top=80, bottom=80, left=100, right=100)
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.line_spacing = 1.0
            for r in p.runs:
                r.font.name = 'Times New Roman'
                r.font.size = Pt(11)
                r.bold = True
                r.font.color.rgb = RGBColor(0, 0, 0)

        # 5 Hàng dữ liệu
        rows_data = [
            ("Các đối tượng tham gia\n(Lifelines)", lifelines_list, 'lifelines'),
            ("Tiền điều kiện", tien_dieu_kien_text, 'text'),
            ("Trình tự thông điệp chính\n(Message Sequence)", messages_steps, 'messages'),
            ("Xử lý rẽ nhánh\n(Khối alt fragment)", alt_fragment_text, 'text'),
            ("Hậu điều kiện", hau_dieu_kien_text, 'text')
        ]

        for r_idx, (title, content, c_type) in enumerate(rows_data, start=1):
            c0 = table.rows[r_idx].cells[0]
            c1 = table.rows[r_idx].cells[1]
            c0.width = col_widths[0]
            c1.width = col_widths[1]
            set_clean_cell_border(c0)
            set_clean_cell_border(c1)
            set_cell_margins(c0, top=90, bottom=90, left=100, right=100)
            set_cell_margins(c1, top=90, bottom=90, left=120, right=120)

            c0.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            p0 = c0.paragraphs[0]
            p0.text = title
            p0.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p0.paragraph_format.space_before = Pt(2)
            p0.paragraph_format.space_after = Pt(2)
            p0.paragraph_format.line_spacing = 1.0
            for r in p0.runs:
                r.font.name = 'Times New Roman'
                r.font.size = Pt(11)
                r.bold = True
                r.font.color.rgb = RGBColor(0, 0, 0)

            c1.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.TOP
            if c_type == 'lifelines':
                for s_idx, lane in enumerate(content):
                    p = c1.paragraphs[0] if s_idx == 0 else c1.add_paragraph()
                    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    p.paragraph_format.space_before = Pt(1.5)
                    p.paragraph_format.space_after = Pt(1.5)
                    p.paragraph_format.line_spacing = 1.0
                    r_num = p.add_run(f"{s_idx+1}. ")
                    r_num.font.name = 'Times New Roman'
                    r_num.font.size = Pt(11)
                    r_lane = p.add_run(lane)
                    r_lane.font.name = 'Times New Roman'
                    r_lane.font.size = Pt(11)
            elif c_type == 'text':
                p = c1.paragraphs[0]
                p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                p.paragraph_format.space_before = Pt(2)
                p.paragraph_format.space_after = Pt(2)
                p.paragraph_format.line_spacing = 1.0
                r_t = p.add_run(content)
                r_t.font.name = 'Times New Roman'
                r_t.font.size = Pt(11)
            elif c_type == 'messages':
                for s_idx, item in enumerate(content):
                    p = c1.paragraphs[0] if s_idx == 0 else c1.add_paragraph()
                    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                    p.paragraph_format.space_before = Pt(1.5)
                    p.paragraph_format.space_after = Pt(1.5)
                    p.paragraph_format.line_spacing = 1.0
                    match_num = re.match(r'^(\(\d+\)\s*)(.*)', item)
                    if match_num:
                        r_num = p.add_run(match_num.group(1))
                        r_num.font.name = 'Times New Roman'
                        r_num.font.size = Pt(11)
                        r_num.bold = True
                        r_body = p.add_run(match_num.group(2))
                        r_body.font.name = 'Times New Roman'
                        r_body.font.size = Pt(11)
                    else:
                        r_t = p.add_run(item)
                        r_t.font.name = 'Times New Roman'
                        r_t.font.size = Pt(11)

        p_sp = doc.add_paragraph()
        p_sp.paragraph_format.space_before = Pt(0)
        p_sp.paragraph_format.space_after = Pt(4)
        p_sp.paragraph_format.line_spacing = 1.0

    # ================= MỤC LỤC CHƯƠNG 3 =================
    add_chapter_title("MỤC LỤC CHI TIẾT CHƯƠNG 3")
    
    def add_toc_line(level, title, is_bold=False):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(1)
        p.paragraph_format.space_after = Pt(1)
        p.paragraph_format.line_spacing = 1.0
        indent_cm = 0.0 if level == 1 else (0.5 if level == 2 else (1.0 if level == 3 else 1.5))
        p.paragraph_format.left_indent = Cm(indent_cm)
        run = p.add_run(title)
        run.bold = is_bold
        run.font.name = 'Times New Roman'
        run.font.size = Pt(11.5 if level <= 2 else 11)
        if level == 1:
            run.font.color.rgb = RGBColor(0x00, 0x33, 0x88)
        return p

    add_toc_line(1, "CHƯƠNG 3: PHÂN TÍCH VÀ THIẾT KẾ HỆ THỐNG", is_bold=True)
    add_toc_line(2, "3.1 Đặc tả yêu cầu hệ thống (Software Requirements Specification - SRS)", is_bold=True)
    add_toc_line(3, "3.1.1 Yêu cầu chức năng theo từng phân hệ người dùng")
    add_toc_line(3, "3.1.2 Yêu cầu phi chức năng (Non-Functional Requirements)")
    add_toc_line(2, "3.2 Mô hình hóa hệ thống bằng UML", is_bold=True)
    add_toc_line(3, "3.2.1 Biểu đồ ca sử dụng (Use Case Diagrams)", is_bold=True)
    add_toc_line(4, "3.2.1.1 Các tác nhân hệ thống (Actors)")
    add_toc_line(4, "3.2.1.2 Phân hệ Giảng viên (Teacher Portal)", is_bold=True)
    add_toc_line(4, "      3.2.1.2.1 Ca sử dụng: Quản lý lớp học và phê duyệt thành viên")
    add_toc_line(4, "      3.2.1.2.2 Ca sử dụng: Biên soạn và giao bài tập đa lớp")
    add_toc_line(4, "      3.2.1.2.3 Ca sử dụng: Tiếp nhận và bóc tách tệp nộp bài")
    add_toc_line(4, "      3.2.1.2.4 Ca sử dụng: Chấm điểm bài nộp và AI Semantic Grading")
    add_toc_line(4, "      3.2.1.2.5 Ca sử dụng: Thống kê phổ điểm và xuất bảng điểm tổng kết")
    add_toc_line(4, "3.2.1.3 Phân hệ Sinh viên (Student Portal)", is_bold=True)
    add_toc_line(4, "      3.2.1.3.1 Ca sử dụng: Tham gia lớp học và Dashboard cảnh báo học tập")
    add_toc_line(4, "      3.2.1.3.2 Ca sử dụng: Nộp bài tập trực tuyến đa định dạng")
    add_toc_line(4, "      3.2.1.3.3 Ca sử dụng: Tra cứu kết quả điểm số và phân tích lỗi sai")
    add_toc_line(4, "      3.2.1.3.4 Ca sử dụng: Trợ lý Gia sư ảo AI Tutor 24/7")
    add_toc_line(4, "3.2.1.4 Phân hệ Quản trị hệ thống và Xác thực chung", is_bold=True)
    add_toc_line(4, "      3.2.1.4.1 Ca sử dụng: Đăng ký, đăng nhập và xác thực hệ thống")
    add_toc_line(4, "      3.2.1.4.2 Ca sử dụng: Quản trị người dùng và giám sát hạn mức Gemini Token")
    add_toc_line(3, "3.2.2 Biểu đồ hoạt động các luồng nghiệp vụ chính (Activity Diagrams)", is_bold=True)
    add_toc_line(4, "      3.2.2.1 Luồng nghiệp vụ: Giao bài tập đa lớp của Giảng viên")
    add_toc_line(4, "      3.2.2.2 Luồng nghiệp vụ: Nộp bài trực tuyến và bóc tách tệp của Sinh viên")
    add_toc_line(4, "      3.2.2.3 Luồng nghiệp vụ: Chấm điểm bán tự động AI Semantic Grading")
    add_toc_line(4, "      3.2.2.4 Luồng nghiệp vụ: Tương tác hỏi đáp với Trợ lý Gia sư ảo AI Tutor 24/7")
    add_toc_line(3, "3.2.3 Biểu đồ tuần tự các chức năng phức tạp (Sequence Diagrams)", is_bold=True)
    add_toc_line(4, "      3.2.3.1 Biểu đồ tuần tự: Xác thực đăng nhập qua JWT và Phân quyền RBAC")
    add_toc_line(4, "      3.2.3.2 Biểu đồ tuần tự: Quy trình Chấm điểm bán tự động AI Semantic Grading")
    add_toc_line(4, "      3.2.3.3 Biểu đồ tuần tự: Tương tác hỏi đáp với Trợ lý Gia sư ảo AI Tutor 24/7")
    add_toc_line(2, "3.3 Thiết kế cơ sở dữ liệu (Database Design)", is_bold=True)
    add_toc_line(3, "3.3.1 Lược đồ thực thể liên kết (ERD)")
    add_toc_line(3, "3.3.2 Mô tả chi tiết các bảng dữ liệu (Data Dictionary)")
    add_toc_line(4, "      3.3.2.1 Bảng dữ liệu người dùng (nguoi_dung)")
    add_toc_line(4, "      3.3.2.2 Bảng dữ liệu lớp học (lop_hoc)")
    add_toc_line(4, "      3.3.2.3 Bảng dữ liệu thành viên lớp (thanh_vien_lop)")
    add_toc_line(4, "      3.3.2.4 Bảng dữ liệu sinh viên - giảng viên (sinh_vien_giao_vien)")
    add_toc_line(4, "      3.3.2.5 Bảng dữ liệu bài tập (bai_tap)")
    add_toc_line(4, "      3.3.2.6 Bảng dữ liệu bài nộp (bai_nop)")
    add_toc_line(4, "      3.3.2.7 Bảng dữ liệu chấm điểm (cham_diem)")
    add_toc_line(4, "      3.3.2.8 Bảng dữ liệu tiến độ học tập (tien_do)")
    add_toc_line(4, "      3.3.2.9 Bảng dữ liệu thông báo hệ thống (thong_bao)")
    add_toc_line(4, "      3.3.2.10 Bảng dữ liệu lịch sử tương tác AI (lich_su_ai)")
    add_toc_line(4, "      3.3.2.1 Bảng dữ liệu người dùng (nguoi_dung)")
    add_toc_line(4, "      3.3.2.2 Bảng dữ liệu lớp học (lop_hoc)")
    add_toc_line(4, "      3.3.2.3 Bảng dữ liệu thành viên lớp (thanh_vien_lop)")
    add_toc_line(4, "      3.3.2.4 Bảng dữ liệu sinh viên - giảng viên (sinh_vien_giao_vien)")
    add_toc_line(4, "      3.3.2.5 Bảng dữ liệu bài tập (bai_tap)")
    add_toc_line(4, "      3.3.2.6 Bảng dữ liệu bài nộp (bai_nop)")
    add_toc_line(4, "      3.3.2.7 Bảng dữ liệu chấm điểm (cham_diem)")
    add_toc_line(4, "      3.3.2.8 Bảng dữ liệu tiến độ học tập (tien_do)")
    add_toc_line(4, "      3.3.2.9 Bảng dữ liệu thông báo hệ thống (thong_bao)")
    add_toc_line(4, "      3.3.2.10 Bảng dữ liệu lịch sử tương tác AI (lich_su_ai)")
    add_toc_line(2, "3.4 Thiết kế giao diện và trải nghiệm người dùng (UI/UX Design)", is_bold=True)
    add_toc_line(3, "3.4.1 Bảng màu quy chuẩn và hệ thống Design System")
    add_toc_line(3, "3.4.2 Nguyên tắc thiết kế trải nghiệm người dùng (UX)")
    
    doc.add_page_break()

    # ================= BẮT ĐẦU NỘI DUNG CHÍNH CHƯƠNG 3 =================
    add_chapter_title("CHƯƠNG 3: PHÂN TÍCH VÀ THIẾT KẾ HỆ THỐNG")
    add_body_p("Phân tích và thiết kế hệ thống là giai đoạn mang tính bản lề trong toàn bộ quy trình phát triển phần mềm, đóng vai trò chuyển hóa các yêu cầu nghiệp vụ thực tế thành các mô hình kỹ thuật chuẩn xác trước khi triển khai lập trình. Nội dung chương này tập trung trình bày chi tiết bản đặc tả yêu cầu phần mềm (SRS), mô hình hóa hệ thống bằng ngôn ngữ UML chuẩn quốc tế, thiết kế lược đồ cơ sở dữ liệu quan hệ đạt chuẩn 3NF và xây dựng hệ thống ngôn ngữ thiết kế giao diện (UI/UX Design System) phục vụ nền tảng Quản lý học tập thông minh Smart LMS.")

    # ================= 3.1 ĐẶC TẢ YÊU CẦU HỆ THỐNG =================
    add_h2("3.1 Đặc tả yêu cầu hệ thống (Software Requirements Specification - SRS)")
    add_body_p("Để đảm bảo hệ thống đáp ứng trọn vẹn mục tiêu nâng cao chất lượng dạy và học trực tuyến, bản đặc tả yêu cầu phần mềm được chia tách cụ thể thành hai nhóm chính: Yêu cầu chức năng (Functional Requirements) phản ánh các nghiệp vụ người dùng thao tác hàng ngày, và Yêu cầu phi chức năng (Non-Functional Requirements) đảm bảo chất lượng vận hành kỹ thuật, an toàn thông tin và tính sẵn sàng của hệ thống.")

    # 3.1.1 YÊU CẦU CHỨC NĂNG
    add_h3("3.1.1 Yêu cầu chức năng theo từng phân hệ người dùng")
    add_body_p("Hệ thống Smart LMS được phân quyền chặt chẽ theo mô hình RBAC với 3 nhóm người dùng có vai trò được định danh rõ ràng, phản ánh đúng mô hình quản lý đào tạo tại các trường đại học: Giảng viên, Sinh viên và Quản trị viên hệ thống.")

    add_body_p("a) Phân hệ Giảng viên: Là trung tâm của hoạt động giảng dạy, cho phép giảng viên quản lý không gian lớp học, điều phối sinh viên, soạn thảo bài tập bằng Markdown, tiếp nhận bài nộp và sử dụng công nghệ AI Semantic Grading để tối ưu hóa quy trình chấm điểm bài tập lập trình.")
    # Bảng 3.1
    headers_3_1 = ["Mã YC", "Tên chức năng", "Mô tả chi tiết yêu cầu nghiệp vụ", "Mức ưu tiên"]
    widths_3_1 = [Cm(2.2), Cm(3.8), Cm(8.2), Cm(1.8)]
    rows_3_1 = [
        ["FR-GV-01", "Quản lý Lớp học", "Khởi tạo lớp học mới, cấu hình thông tin môn học, tạo và cấp mã mời (Class Code 6 ký tự), quản lý ảnh bìa lớp học.", "Bắt buộc"],
        ["FR-GV-02", "Phê duyệt Sinh viên", "Xem danh sách sinh viên xin tham gia lớp học qua mã mời, phê duyệt hàng loạt hoặc từ chối sinh viên ngoài danh sách đào tạo.", "Bắt buộc"],
        ["FR-GV-03", "Giao bài tập Đa lớp", "Biên soạn nội dung bài tập bằng trình soạn thảo Markdown, thiết lập thang điểm Rubric, hạn nộp, và chọn giao cho nhiều lớp cùng lúc.", "Bắt buộc"],
        ["FR-GV-04", "Bóc tách tệp nộp bài", "Tiếp nhận bài nộp của sinh viên dưới dạng tệp nén (.zip, .rar), tự động giải nén và render cấu trúc cây thư mục mã nguồn trực tiếp.", "Bắt buộc"],
        ["FR-GV-05", "AI Semantic Grading", "Gửi đề bài, rubric và mã nguồn bài nộp sang Google Gemini AI để nhận phân tích lỗi logic, nhận xét sư phạm và điểm số gợi ý.", "Quan trọng"],
        ["FR-GV-06", "Quản lý Điểm & Thống kê", "Duyệt hoặc chỉnh sửa điểm chính thức, công bố điểm đến sinh viên, xem biểu đồ phổ điểm lớp học và xuất bảng điểm ra Excel.", "Quan trọng"]
    ]
    add_table_custom(headers_3_1, rows_3_1, widths_3_1, "Bảng 3.1: Đặc tả yêu cầu chức năng phân hệ Giảng viên")

    add_body_p("b) Phân hệ Sinh viên: Cung cấp môi trường học tập tương tác trực quan, giúp người học theo dõi tiến độ cá nhân, nhận cảnh báo sớm nguy cơ học tập, nộp bài trực tuyến và tương tác 24/7 với Trợ lý Gia sư ảo AI Tutor.")
    # Bảng 3.2
    headers_3_2 = ["Mã YC", "Tên chức năng", "Mô tả chi tiết yêu cầu nghiệp vụ", "Mức ưu tiên"]
    widths_3_2 = [Cm(2.2), Cm(3.8), Cm(8.2), Cm(1.8)]
    rows_3_2 = [
        ["FR-SV-01", "Gia nhập Lớp học", "Nhập mã mời lớp học (Class Code) do giảng viên cung cấp để gửi yêu cầu tham gia và theo dõi trạng thái phê duyệt.", "Bắt buộc"],
        ["FR-SV-02", "Dashboard & Cảnh báo", "Theo dõi trực quan tiến độ làm bài, danh sách deadline cần hoàn thành, nhận huy hiệu cảnh báo đỏ nguy cơ trượt môn khi điểm trung bình < 6.0.", "Quan trọng"],
        ["FR-SV-03", "Nộp bài trực tuyến", "Tải lên tệp bài làm đa định dạng (.zip, .docx, code), kéo thả tệp, kiểm tra dung lượng tối đa (<=50MB) và theo dõi lịch sử các lần nộp bài.", "Bắt buộc"],
        ["FR-SV-04", "Xem Kết quả & Lỗi sai", "Xem điểm số chính thức sau khi giảng viên công bố, đọc nhận xét của giảng viên và bảng phân tích lỗi sai logic chi tiết từ AI.", "Bắt buộc"],
        ["FR-SV-05", "Trợ lý ảo AI Tutor 24/7", "Trò chuyện tương tác với Gia sư ảo Google Gemini để giải đáp thắc mắc lý thuyết, giải thích lỗi code theo phương pháp gợi mở sư phạm.", "Quan trọng"]
    ]
    add_table_custom(headers_3_2, rows_3_2, widths_3_2, "Bảng 3.2: Đặc tả yêu cầu chức năng phân hệ Sinh viên")

    add_body_p("c) Phân hệ Quản trị viên: Đảm bảo nền tảng hoạt động ổn định, phân quyền chính xác người dùng, hỗ trợ khôi phục tài khoản và giám sát tài nguyên API của trí tuệ nhân tạo để tối ưu hóa ngân sách vận hành.")
    # Bảng 3.3
    headers_3_3 = ["Mã YC", "Tên chức năng", "Mô tả chi tiết yêu cầu nghiệp vụ", "Mức ưu tiên"]
    widths_3_3 = [Cm(2.2), Cm(3.8), Cm(8.2), Cm(1.8)]
    rows_3_3 = [
        ["FR-AD-01", "Quản lý Người dùng", "Quản lý danh sách tài khoản toàn hệ thống, cấp phát vai trò RBAC (Admin, Giảng viên, Sinh viên), khóa hoặc kích hoạt tài khoản.", "Bắt buộc"],
        ["FR-AD-02", "Bảo mật & Reset mật khẩu", "Thực hiện cấp lại mật khẩu an toàn cho người dùng khi có yêu cầu, giám sát các lượt đăng nhập bất thường vào hệ thống.", "Bắt buộc"],
        ["FR-AD-03", "Giám sát Token Gemini", "Theo dõi số lượng token Gemini API đã tiêu thụ theo ngày/tháng, cấu hình hạn mức và kích hoạt cảnh báo khi đạt ngưỡng ngân sách.", "Quan trọng"],
        ["FR-AD-04", "Nhật ký hệ thống (Audit)", "Ghi lại nhật ký các thao tác quản trị quan trọng (xóa lớp, đổi quyền, can thiệp dữ liệu) phục vụ kiểm toán an toàn thông tin.", "Trung bình"]
    ]
    add_table_custom(headers_3_3, rows_3_3, widths_3_3, "Bảng 3.3: Đặc tả yêu cầu chức năng phân hệ Quản trị viên")

    # 3.1.2 YÊU CẦU PHI CHỨC NĂNG
    add_h3("3.1.2 Yêu cầu phi chức năng (Non-Functional Requirements)")
    add_body_p("Yêu cầu phi chức năng thiết lập các tiêu chuẩn định lượng khắt khe về hiệu năng, bảo mật và tính khả dụng mà giải pháp kỹ thuật bắt buộc phải thỏa mãn:")
    # Bảng 3.4
    headers_3_4 = ["Nhóm thuộc tính", "Chỉ số tiêu chuẩn kỹ thuật", "Giải pháp triển khai kỹ thuật"]
    widths_3_4 = [Cm(3.2), Cm(6.5), Cm(6.5)]
    rows_3_4 = [
        ["Hiệu năng (Performance)", "Thời gian phản hồi API trung bình < 500ms đối với các tác vụ CRUD thông thường; phản hồi AI Semantic Grading < 10 giây.", "Sử dụng Spring Data JPA tối ưu hóa câu truy vấn, đánh chỉ mục (Index) trên các khóa ngoại và mã lớp, nén gzip nội dung HTTP."],
        ["Khả năng mở rộng (Scalability)", "Hệ thống đáp ứng đồng thời tối thiểu 500 người dùng truy cập và làm bài tập cùng lúc mà không xảy ra hiện tượng treo tải.", "Kiến trúc Stateless Backend kết hợp Spring Boot, sẵn sàng container hóa bằng Docker và mở rộng theo chiều ngang (Horizontal Scaling)."],
        ["An toàn & Bảo mật (Security)", "Bảo vệ thông tin cá nhân và đề thi, phòng chống các lỗ hổng OWASP Top 10 như SQL Injection, XSS, CSRF, giả mạo danh tính.", "Xác thực bằng Stateless JWT (HMAC-SHA256), mã hóa mật khẩu một chiều bằng thuật toán BCrypt với Salt ngẫu nhiên, phân quyền nghiêm ngặt."],
        ["Tính khả dụng (Usability)", "Giao diện thân thiện, hiện đại, hỗ trợ Responsive hoàn hảo trên máy tính cá nhân, máy tính bảng và điện thoại thông minh.", "Xây dựng trên React.js kết hợp Tailwind CSS và Lucide Icons, tuân thủ nguyên tắc thiết kế Mobile-First và kiểm soát tương phản màu sắc WCAG."],
        ["Độ tin cậy (Reliability)", "Thời gian hoạt động liên tục (Uptime) đạt tối thiểu 99.5%, cơ chế sao lưu dữ liệu tự động định kỳ.", "Triển khai cơ chế Logging tập trung, cấu hình Cron Job sao lưu cơ sở dữ liệu MySQL tự động hàng ngày."]
    ]
    add_table_custom(headers_3_4, rows_3_4, widths_3_4, "Bảng 3.4: Bảng đặc tả yêu cầu phi chức năng hệ thống Smart LMS")

    # ================= 3.2 MÔ HÌNH HÓA HỆ THỐNG BẰNG UML =================
    add_h2("3.2 Mô hình hóa hệ thống bằng UML")
    add_body_p("Ngôn ngữ mô hình hóa thống nhất (Unified Modeling Language - UML) được sử dụng để trực quan hóa cấu trúc tĩnh và hành vi động của hệ thống phần mềm. Các biểu đồ dưới đây mô tả chi tiết từ góc nhìn tổng quan ca sử dụng của các tác nhân, luồng hoạt động nghiệp vụ cho đến tương tác tuần tự giữa các thành phần phần mềm.")

    # 3.2.1 BIỂU ĐỒ CA SỬ DỤNG
    add_h3("3.2.1 Biểu đồ ca sử dụng (Use Case Diagrams)")
    add_body_p("Biểu đồ ca sử dụng (Use Case Diagram) đóng vai trò then chốt trong việc phác thảo ranh giới của hệ thống, định vị rõ ràng các tác nhân (Actors) tham gia tương tác và danh mục toàn bộ các chức năng mà hệ thống Smart LMS cung cấp. Để đảm bảo tính chính xác tuyệt đối với đặc thù của một nền tảng quản lý học tập nội bộ (Closed LMS), hệ thống loại bỏ hoàn toàn các đối tượng vãng lai không xác thực và chỉ tập trung vào 3 nhóm người dùng có vai trò được định danh rõ ràng: Sinh viên, Giảng viên và Quản trị viên, cùng với dịch vụ hỗ trợ trí tuệ nhân tạo bên ngoài là Google Gemini AI.")

    add_figure("bieu_do_use_case_chuan_luan_van.png", "Hình 3.1: Biểu đồ ca sử dụng (Use Case) tổng quan toàn hệ thống Smart LMS", width_inch=6.2)

    # 3.2.1.1 CÁC TÁC NHÂN HỆ THỐNG
    add_h4("3.2.1.1 Các tác nhân hệ thống (Actors)")
    add_body_p("Tác nhân (Actor) là những thực thể bên ngoài tương tác trực tiếp với hệ thống để thực hiện các mục tiêu nghiệp vụ. Trong hệ thống Smart LMS, các tác nhân được phân loại thành Tác nhân chính (Primary Actors) và Tác nhân ngoài (External Actors):")
    add_bullet_p("Sinh viên (ROLE_SINH_VIEN - Primary Actor): ", "Là người học trong hệ thống, thực hiện các hành động: tham gia lớp học thông qua mã mời (Class Code), theo dõi Dashboard học tập và nhận cảnh báo sớm nguy cơ trượt môn (< 6.0 điểm), nộp bài tập trực tuyến đa định dạng (.zip, .docx, code), xem kết quả điểm số và nhận xét từ giảng viên, tương tác trực tiếp 24/7 với Trợ lý Gia sư ảo AI Tutor.")
    add_bullet_p("Giảng viên (ROLE_GIAO_VIEN - Primary Actor): ", "Là người quản lý chuyên môn và tổ chức lớp học, thực hiện các chức năng: khởi tạo và cấu hình lớp học, kiểm duyệt sinh viên xin vào lớp, biên soạn và giao bài tập đa lớp bằng Markdown, tiếp nhận và bóc tách tệp nộp bài tự động, chấm điểm thủ công hoặc sử dụng tính năng mở rộng AI Semantic Grading để gợi ý điểm số và phân tích lỗi sai, theo dõi thống kê phổ điểm lớp học.")
    add_bullet_p("Quản trị viên (ROLE_ADMIN - Primary Actor): ", "Là người chịu trách nhiệm vận hành kỹ thuật toàn hệ thống, thực hiện các quyền hạn: quản lý danh sách tài khoản người dùng và phân quyền RBAC, hỗ trợ đặt lại mật khẩu an toàn, giám sát nhật ký hoạt động (Audit Logs) và kiểm soát hạn mức tiêu thụ token của Google Gemini AI để tối ưu hóa chi phí vận hành, xem báo cáo thống kê tổng quan.")
    add_bullet_p("Google Gemini AI (gemini-2.5-flash - External Supporting Actor): ", "Là hệ thống trí tuệ nhân tạo bên ngoài đóng vai trò hỗ trợ xử lý ngữ nghĩa phức tạp thông qua các giao thức API an toàn: đọc hiểu mã nguồn và rubric để đề xuất điểm cho Giảng viên (AI Semantic Grading), đồng thời đóng vai trò Gia sư sư phạm giải đáp thắc mắc và hướng dẫn tư duy cho Sinh viên (AI Tutor 24/7).")
    add_bullet_p("Dịch vụ Tệp tin (File Storage Service - External Actor): ", "Hệ thống lưu trữ tệp vật lý trên máy chủ đảm nhiệm việc lưu trữ, bóc tách và giải nén các tệp nộp bài và tệp đính kèm tài liệu học tập.")

    # Bảng 3.5: Bảng tổng hợp các tác nhân
    headers_3_5 = ["STT", "Tác nhân (Actor)", "Loại tác nhân", "Vai trò & Quyền hạn chính trong hệ thống"]
    widths_3_5 = [Cm(1.2), Cm(3.8), Cm(3.2), Cm(8.0)]
    rows_3_5 = [
        ["1", "Sinh viên (ROLE_SINH_VIEN)", "Primary Actor", "Vào lớp, theo dõi Dashboard cảnh báo <6.0, nộp bài tập, xem điểm, hỏi đáp AI Tutor 24/7."],
        ["2", "Giảng viên (ROLE_GIAO_VIEN)", "Primary Actor", "Tạo lớp, duyệt SV, giao bài đa lớp, bóc tách bài nộp, chấm điểm AI Semantic Grading, xuất điểm Excel."],
        ["3", "Quản trị viên (ROLE_ADMIN)", "Primary Actor", "Quản lý người dùng, phân quyền RBAC, hỗ trợ reset mật khẩu, giám sát hạn mức Token Gemini API."],
        ["4", "Google Gemini AI", "External Actor", "Phân tích ngữ nghĩa mã nguồn bài nộp, sinh gợi ý chấm điểm, giải đáp thắc mắc sư phạm cho sinh viên."],
        ["5", "Dịch vụ Tệp tin (File Storage)", "External Actor", "Lưu trữ tệp bài nộp, tài liệu học tập; thực hiện giải nén tệp zip và trích xuất mã nguồn tự động."]
    ]
    add_table_custom(headers_3_5, rows_3_5, widths_3_5, "Bảng 3.5: Bảng tổng hợp các tác nhân (Actors) trong hệ thống Smart LMS")

    # ================= 3.2.1.2 PHÂN HỆ GIẢNG VIÊN =================
    add_h4("3.2.1.2 Phân hệ Giảng viên (Teacher Portal)")
    add_body_p("Phân hệ Giảng viên đóng vai trò hạt nhân trong việc tổ chức và quản lý quá trình đào tạo trực tuyến. Hình 3.2 biểu diễn toàn bộ không gian ca sử dụng của Giảng viên, bao gồm các nhóm nghiệp vụ Quản lý lớp học, Phê duyệt thành viên, Biên soạn bài tập Markdown, Bóc tách tệp nộp bài, Chấm điểm kết hợp AI Semantic Grading và Báo cáo thống kê.")
    add_figure("bieu_do_use_case_chi_tiet_giang_vien.png", "Hình 3.2: Biểu đồ Use Case tổng quan phân hệ Giảng viên", width_inch=6.2)

    # Bảng 3.6: Bảng tổng hợp ca sử dụng Giảng viên
    headers_3_6 = ["Mã UC", "Tên ca sử dụng", "Mô tả mục tiêu ca sử dụng", "Quan hệ UML"]
    widths_3_6 = [Cm(2.2), Cm(4.2), Cm(7.6), Cm(2.0)]
    rows_3_6 = [
        ["UC-GV-01", "Quản lý Lớp học & Mã mời", "Khởi tạo lớp học mới, cấu hình thông tin, sinh mã mời 6 ký tự để cấp cho sinh viên.", "Cốt lõi"],
        ["UC-GV-02", "Phê duyệt Sinh viên", "Xem danh sách SV nhập mã mời, duyệt từng sinh viên hoặc duyệt toàn bộ vào lớp.", "Cốt lõi"],
        ["UC-GV-03", "Giao bài tập Markdown", "Soạn nội dung bài tập bằng Markdown, đính kèm tệp đề bài và chọn áp dụng đa lớp.", "Cốt lõi"],
        ["UC-GV-04", "Bóc tách tệp nộp bài", "Tiếp nhận bài nộp, tự động giải nén .zip và hiển thị cây thư mục mã nguồn trực tiếp.", "include"],
        ["UC-GV-05", "Chấm điểm & AI Semantic Grading", "Chấm điểm thủ công hoặc gọi Gemini AI phân tích lỗi logic, sinh điểm và nhận xét gợi ý.", "extend (AI)"],
        ["UC-GV-06", "Thống kê & Xuất điểm Excel", "Xem biểu đồ phổ điểm phân bố của lớp, xuất bảng điểm học phần đầy đủ ra tệp Excel.", "Bổ trợ"]
    ]
    add_table_custom(headers_3_6, rows_3_6, widths_3_6, "Bảng 3.6: Bảng tổng hợp các ca sử dụng phân hệ Giảng viên")

    add_body_p("Dưới đây là chi tiết từng ca sử dụng trọng tâm thuộc phân hệ Giảng viên, mỗi ca sử dụng được minh họa trực quan bằng một sơ đồ ca sử dụng phân rã và đi kèm một bảng đặc tả nghiệp vụ chuẩn xác:")

    # 3.2.1.2.1 UC GV 01
    add_h5("3.2.1.2.1 Ca sử dụng: Quản lý lớp học và phê duyệt thành viên (UC-GV-01)")
    add_body_p("Sơ đồ Hình 3.3 mô tả chi tiết các tương tác của Giảng viên trong việc khởi tạo không gian lớp học, thiết lập mã mời Class Code và xét duyệt sinh viên. Bảng 3.7 trình bày bản đặc tả chức năng chi tiết:")
    add_figure("hinh_uc_gv_01_quan_ly_lop.png", "Hình 3.3: Sơ đồ ca sử dụng Quản lý lớp học và phê duyệt thành viên", width_inch=5.9)
    add_use_case_spec_table_standard(
        "Bảng 3.7 Mô tả sơ đồ use case Quản lý lớp học và phê duyệt thành viên.",
        ["Giảng viên (ROLE_GIAO_VIEN)"],
        "Hệ thống cho phép Giảng viên khởi tạo không gian lớp học mới, tự động sinh mã mời duy nhất (Class Code 6 ký tự ngẫu nhiên), cấu hình ảnh bìa và thông tin học phần; đồng thời kiểm duyệt danh sách sinh viên nhập mã xin vào lớp, hỗ trợ phê duyệt hàng loạt hoặc loại bỏ thành viên vi phạm khỏi lớp học.",
        [
            "Giảng viên đã đăng nhập thành công vào hệ thống với tài khoản hợp lệ",
            "Được phân quyền vai trò ROLE_GIAO_VIEN trên hệ thống"
        ],
        [
            "1. Giảng viên truy cập giao diện 'Quản lý lớp học' và chọn chức năng 'Tạo lớp học mới'.",
            "2. Nhập đầy đủ các trường thông tin: Tên môn học, Mã học phần, Học kỳ, Mô tả yêu cầu và chọn ảnh nền đại diện.",
            "3. Hệ thống kiểm tra tính hợp lệ, tự động sinh mã mời duy nhất gồm 6 ký tự (chữ hoa và chữ số), sau đó lưu bản ghi vào bảng `lop_hoc`.",
            "4. Giảng viên gửi mã mời cho sinh viên. Khi sinh viên nhập mã xin vào lớp, hệ thống hiển thị danh sách tại tab 'Duyệt thành viên'.",
            "5. Giảng viên xem thông tin sinh viên và chọn 'Phê duyệt' hoặc 'Từ chối'; hệ thống cập nhật trạng thái trong bảng `thanh_vien_lop_hoc`."
        ]
    )

    # 3.2.1.2.2 UC GV 02
    add_h5("3.2.1.2.2 Ca sử dụng: Biên soạn và giao bài tập đa lớp (UC-GV-02)")
    add_body_p("Sơ đồ Hình 3.4 mô tả tương tác biên soạn đề bài Markdown, cấu hình rubric và cơ chế giao bài đồng thời cho nhiều lớp học. Bảng 3.8 đặc tả chi tiết nghiệp vụ:")
    add_figure("hinh_uc_gv_02_giao_bai_tap.png", "Hình 3.4: Sơ đồ ca sử dụng Biên soạn và giao bài tập đa lớp", width_inch=5.9)
    add_use_case_spec_table_standard(
        "Bảng 3.8 Mô tả sơ đồ use case Biên soạn và giao bài tập đa lớp.",
        [
            "Giảng viên (ROLE_GIAO_VIEN)",
            "Dịch vụ ngoại vi: Dịch vụ Lưu trữ Tệp tin (File Storage Service)"
        ],
        "Cho phép Giảng viên biên soạn yêu cầu bài tập bằng trình soạn thảo Markdown chuyên nghiệp, thiết lập tiêu chí chấm điểm (Rubric), ấn định thời hạn nộp bài (Deadline) và lựa chọn giao đồng thời cho nhiều lớp học cùng giảng dạy chỉ trong một lần thao tác duy nhất; hỗ trợ tải lên tệp tài liệu hướng dẫn và mã nguồn mẫu.",
        [
            "Giảng viên đã đăng nhập hệ thống với vai trò ROLE_GIAO_VIEN",
            "Giảng viên đang phụ trách quản lý ít nhất một không gian lớp học đang hoạt động"
        ],
        [
            "1. Giảng viên chọn lớp học và nhấn nút 'Tạo bài tập mới' trong tab Bài tập.",
            "2. Nhập tiêu đề bài tập và soạn thảo nội dung yêu cầu chi tiết bằng cú pháp Markdown (hỗ trợ định dạng bảng, công thức, khối lệnh code).",
            "3. Thiết lập thang điểm tối đa (thang 10), ngày giờ bắt đầu và hạn chót nộp bài (Deadline).",
            "4. Giảng viên tải lên tệp đề bài đính kèm; hệ thống lưu trữ vật lý tệp thông qua Dịch vụ Tệp tin.",
            "5. Tại mục 'Áp dụng cho lớp học', Giảng viên tích chọn đồng thời nhiều lớp học cùng môn để giao chung một đề.",
            "6. Giảng viên nhấn 'Giao bài'. Hệ thống tạo các bản ghi tương ứng trong bảng `bai_tap`, đồng thời tự động khởi tạo bản ghi tiến độ rỗng trong bảng `tien_do` cho toàn thể sinh viên thuộc các lớp được chọn."
        ]
    )

    # 3.2.1.2.3 UC GV 03
    add_h5("3.2.1.2.3 Ca sử dụng: Tiếp nhận và bóc tách tệp nộp bài (UC-GV-03)")
    add_body_p("Sơ đồ Hình 3.5 thể hiện luồng bóc tách tự động tệp nén mã nguồn .zip của sinh viên và hiển thị cây thư mục mã nguồn. Bảng 3.9 đặc tả chi tiết nghiệp vụ:")
    add_figure("hinh_uc_gv_03_boc_tach_tep.png", "Hình 3.5: Sơ đồ ca sử dụng Tiếp nhận và bóc tách tệp nộp bài", width_inch=5.9)
    add_use_case_spec_table_standard(
        "Bảng 3.9 Mô tả sơ đồ use case Tiếp nhận và bóc tách tệp nộp bài.",
        [
            "Giảng viên (ROLE_GIAO_VIEN)",
            "Dịch vụ ngoại vi: Dịch vụ Lưu trữ Tệp tin (File Storage Service)"
        ],
        "Hệ thống tự động tiếp nhận toàn bộ bài nộp của sinh viên theo từng lớp học, hiển thị trực quan trạng thái nộp bài (Đúng hạn, Nộp muộn, Chưa nộp); tự động giải nén các tệp nén mã nguồn (.zip, .rar) và hiển thị trực tiếp cấu trúc cây thư mục (File Tree) cùng trình xem mã nguồn tích hợp (Code Viewer) với tính năng tô màu cú pháp (Syntax Highlighting).",
        [
            "Bài tập đã được công bố và có sinh viên hoàn thành thao tác nộp bài",
            "Tệp nộp bài của sinh viên lưu trữ hợp lệ trên máy chủ"
        ],
        [
            "1. Giảng viên mở bài tập cụ thể và nhấp chọn tab 'Danh sách bài nộp'.",
            "2. Hệ thống truy vấn CSDL và hiển thị danh sách sinh viên kèm thời gian nộp, tên tệp và trạng thái (Đúng hạn / Nộp muộn).",
            "3. Giảng viên chọn một sinh viên để vào màn hình chi tiết bài nộp.",
            "4. Hệ thống Backend kích hoạt mô-đun bóc tách tệp: tự động giải nén tệp .zip mà không ghi đè, duyệt cấu trúc thư mục và trả về cây tệp JSON.",
            "5. Giao diện Frontend hiển thị ngăn bên trái là cây thư mục (File Tree), ngăn bên phải là vùng Code Viewer.",
            "6. Giảng viên nhấp chọn từng tệp mã nguồn (.java, .py, .js, .html, .css...) để đọc trực tiếp nội dung được tô màu cú pháp mà không cần tải tệp về máy cá nhân."
        ]
    )

    # 3.2.1.2.4 UC GV 04
    add_h5("3.2.1.2.4 Ca sử dụng: Chấm điểm bài nộp và AI Semantic Grading (UC-GV-04)")
    add_body_p("Sơ đồ Hình 3.6 mô tả quy trình chấm điểm bán tự động kết hợp Google Gemini AI (gemini-2.5-flash) để phân tích lỗi logic và gợi ý điểm số. Bảng 3.10 đặc tả chi tiết nghiệp vụ:")
    add_figure("hinh_uc_gv_04_cham_diem_ai.png", "Hình 3.6: Sơ đồ ca sử dụng Chấm điểm bài nộp và AI Semantic Grading", width_inch=5.9)
    add_use_case_spec_table_standard(
        "Bảng 3.10 Mô tả sơ đồ use case Chấm điểm bài nộp và AI Semantic Grading.",
        [
            "Giảng viên (ROLE_GIAO_VIEN)",
            "Dịch vụ ngoại vi: Google Gemini AI (gemini-2.5-flash)"
        ],
        "Hệ thống cung cấp cơ chế chấm điểm bán tự động: Giảng viên có thể tự chấm thủ công hoặc kích hoạt mô hình AI Gemini để phân tích ngữ nghĩa mã nguồn và nội dung bài nộp; đối chiếu với yêu cầu đề bài và rubric để đề xuất điểm số, nhận xét sư phạm và chỉ rõ các lỗi sai logic tiềm ẩn. Giảng viên giữ quyền kiểm soát tối cao, có thể hiệu chỉnh điểm số trước khi lưu và công bố chính thức.",
        [
            "Bài nộp của sinh viên ở trạng thái CHO_CHAM",
            "Khóa API Google Gemini hợp lệ và hệ thống còn hạn mức token"
        ],
        [
            "1. Giảng viên mở giao diện chi tiết bài nộp của sinh viên.",
            "2. Cách 1 - Chấm thủ công: Giảng viên tự đọc code/tài liệu, nhập trực tiếp điểm số và lời nhận xét vào form.",
            "3. Cách 2 - Kích hoạt AI Semantic Grading: Giảng viên nhấn nút 'AI Gợi ý chấm điểm'.",
            "4. Hệ thống Backend đóng gói nội dung đề bài, rubric tiêu chí và toàn bộ mã nguồn bài nộp của sinh viên gửi sang Google Gemini API.",
            "5. AI Gemini phân tích cú pháp, luồng điều khiển và trả về cấu trúc JSON gồm: diemGoiY, nhanXet, danhGiaChiTiet và doanMaLoi.",
            "6. Giao diện tự động điền các giá trị do AI đề xuất vào form chấm điểm để Giảng viên xem xét.",
            "7. Giảng viên kiểm tra, điều chỉnh lại điểm số hoặc nhận xét theo ý định sư phạm.",
            "8. Giảng viên nhấn 'Lưu & Công bố điểm'. Hệ thống lưu bản ghi vào bảng `cham_diem`, chuyển trạng thái `bai_nop` thành DA_CHAM và gửi thông báo cho sinh viên."
        ]
    )

    # 3.2.1.2.5 UC GV 05
    add_h5("3.2.1.2.5 Ca sử dụng: Thống kê phổ điểm và xuất bảng điểm tổng kết (UC-GV-05)")
    add_body_p("Sơ đồ Hình 3.7 thể hiện chức năng trực quan hóa phổ điểm môn học và trích xuất bảng điểm định dạng Excel chuẩn đào tạo. Bảng 3.11 đặc tả chi tiết nghiệp vụ:")
    add_figure("hinh_uc_gv_05_thong_ke_diem.png", "Hình 3.7: Sơ đồ ca sử dụng Thống kê phổ điểm và xuất bảng điểm tổng kết", width_inch=5.9)
    add_use_case_spec_table_standard(
        "Bảng 3.11 Mô tả sơ đồ use case Thống kê phổ điểm và xuất bảng điểm tổng kết.",
        ["Giảng viên (ROLE_GIAO_VIEN)"],
        "Cung cấp biểu đồ trực quan hóa phổ điểm phân bố của từng bài tập và điểm trung bình tích lũy toàn lớp học; phân loại sinh viên theo các nhóm học lực (Giỏi, Khá, Trung bình, Yếu/Cảnh báo trượt); đồng thời hỗ trợ xuất dữ liệu bảng điểm đầy đủ ra định dạng tệp Excel (.xlsx) chuẩn phục vụ công tác đào tạo của nhà trường.",
        [
            "Lớp học đã có ít nhất một cột điểm bài tập được công bố chính thức",
            "Giảng viên đang truy cập đúng lớp học thuộc thẩm quyền giảng dạy"
        ],
        [
            "1. Giảng viên chọn tab 'Thống kê & Bảng điểm' trên menu điều hướng của lớp học.",
            "2. Hệ thống tổng hợp dữ liệu từ bảng `cham_diem` và `bai_nop`, tự động tính toán các chỉ số: Điểm trung bình môn, Điểm cao nhất, Điểm thấp nhất và Tỷ lệ hoàn thành bài tập.",
            "3. Màn hình render biểu đồ cột trực quan biểu diễn phổ điểm (dưới 5.0, từ 5.0-6.4, từ 6.5-7.9, từ 8.0-10.0) và danh sách sinh viên có nguy cơ trượt môn (< 6.0 điểm).",
            "4. Giảng viên nhấn nút 'Xuất bảng điểm Excel'.",
            "5. Hệ thống Backend đóng gói dữ liệu thành tệp .xlsx theo cấu trúc chuẩn đào tạo (STT, MSSV, Họ và tên, Điểm các bài tập, Điểm trung bình tích lũy) và trả về đường link tải xuống cho Giảng viên."
        ]
    )

    # ================= 3.2.1.3 PHÂN HỆ SINH VIÊN =================
    add_h4("3.2.1.3 Phân hệ Sinh viên (Student Portal)")
    add_body_p("Phân hệ Sinh viên cung cấp môi trường học tập trực quan, cá nhân hóa cao. Hình 3.8 biểu diễn toàn cảnh các ca sử dụng của Sinh viên bao gồm: Tham gia lớp học, Theo dõi Dashboard cảnh báo sớm nguy cơ trượt (< 6.0 điểm), Nộp bài tập đa định dạng, Tra cứu kết quả điểm số và Tương tác 24/7 với Trợ lý Gia sư ảo AI Tutor.")
    add_figure("bieu_do_use_case_chi_tiet_sinh_vien.png", "Hình 3.8: Biểu đồ Use Case tổng quan phân hệ Sinh viên", width_inch=6.2)

    # Bảng 3.12: Bảng tổng hợp ca sử dụng Sinh viên
    headers_3_12 = ["Mã UC", "Tên ca sử dụng", "Mô tả mục tiêu ca sử dụng", "Quan hệ UML"]
    widths_3_12 = [Cm(2.2), Cm(4.2), Cm(7.6), Cm(2.0)]
    rows_3_12 = [
        ["UC-SV-01", "Gia nhập Lớp học", "Nhập mã mời Class Code, gửi yêu cầu tham gia và nhận danh sách lớp đã tham gia.", "Cốt lõi"],
        ["UC-SV-02", "Dashboard & Cảnh báo", "Theo dõi tiến độ học tập, danh sách Deadline và nhận huy hiệu cảnh báo đỏ khi điểm TB < 6.0.", "Cốt lõi"],
        ["UC-SV-03", "Nộp bài trực tuyến", "Kéo thả tải tệp bài làm đa định dạng (.zip, code), kiểm tra dung lượng và xem lịch sử nộp.", "Cốt lõi"],
        ["UC-SV-04", "Xem Điểm & Phân tích lỗi", "Tra cứu điểm số chính thức, đọc nhận xét của giảng viên và bảng phân tích lỗi sai chi tiết.", "Cốt lõi"],
        ["UC-SV-05", "Trợ lý Gia sư ảo AI Tutor", "Hỏi đáp kiến thức môn học, nhờ giải thích lỗi biên dịch code 24/7 theo phương pháp gợi mở.", "extend (AI)"]
    ]
    add_table_custom(headers_3_12, rows_3_12, widths_3_12, "Bảng 3.12: Bảng tổng hợp các ca sử dụng phân hệ Sinh viên")

    add_body_p("Dưới đây là chi tiết từng ca sử dụng trọng tâm thuộc phân hệ Sinh viên, mỗi ca sử dụng được minh họa trực quan bằng sơ đồ ca sử dụng riêng và bảng đặc tả nghiệp vụ tương ứng:")

    # 3.2.1.3.1 UC SV 01
    add_h5("3.2.1.3.1 Ca sử dụng: Tham gia lớp học và Dashboard cảnh báo học tập (UC-SV-01)")
    add_body_p("Sơ đồ Hình 3.9 mô tả luồng sinh viên nhập mã Class Code và theo dõi chỉ số học tập trên Dashboard cá nhân kèm cảnh báo nguy cơ trượt môn. Bảng 3.13 trình bày bản đặc tả chức năng chi tiết:")
    add_figure("hinh_uc_sv_01_tham_gia_lop.png", "Hình 3.9: Sơ đồ ca sử dụng Tham gia lớp học và Dashboard cảnh báo học tập", width_inch=5.9)
    add_use_case_spec_table_standard(
        "Bảng 3.13 Mô tả sơ đồ use case Tham gia lớp học và Dashboard cảnh báo học tập.",
        ["Sinh viên (ROLE_SINH_VIEN)"],
        "Cho phép Sinh viên đăng ký tham gia lớp học bằng mã mời (Class Code 6 ký tự) do giảng viên cung cấp; truy cập Dashboard học tập cá nhân để theo dõi tiến độ tổng thể các môn học, lịch trình deadline sắp tới và nhận cảnh báo trực quan bằng huy hiệu đỏ khi điểm trung bình tích lũy dưới ngưỡng an toàn (< 6.0 điểm).",
        [
            "Sinh viên đã đăng nhập thành công vào hệ thống với vai trò ROLE_SINH_VIEN",
            "Sinh viên sở hữu mã mời lớp học hợp lệ từ Giảng viên"
        ],
        [
            "1. Sinh viên nhấn nút 'Tham gia lớp học' tại trang chủ và nhập mã mời gồm 6 ký tự.",
            "2. Hệ thống kiểm tra mã mời trong bảng `lop_hoc`: Nếu hợp lệ, hệ thống tạo bản ghi trong bảng `thanh_vien_lop_hoc` hoặc `yeu_cau_tham_gia` tùy cấu hình lớp.",
            "3. Sinh viên truy cập Dashboard học tập: Hệ thống tính toán điểm trung bình tích lũy hiện tại dựa trên các bài tập đã có điểm chính thức.",
            "4. Nếu điểm trung bình < 6.0: Hệ thống hiển thị huy hiệu cảnh báo màu đỏ 'Cảnh báo nguy cơ trượt môn' cùng khuyến nghị danh sách bài tập cần cải thiện.",
            "5. Màn hình hiển thị danh sách các bài tập cần hoàn thành theo thứ tự ưu tiên của thời hạn nộp bài (Deadline Tracker)."
        ]
    )

    # 3.2.1.3.2 UC SV 02
    add_h5("3.2.1.3.2 Ca sử dụng: Nộp bài tập trực tuyến đa định dạng (UC-SV-02)")
    add_body_p("Sơ đồ Hình 3.10 thể hiện quy trình sinh viên kéo thả tải tệp bài làm đa định dạng và lưu trữ vật lý lên máy chủ. Bảng 3.14 đặc tả chi tiết nghiệp vụ:")
    add_figure("hinh_uc_sv_02_nop_bai_tap.png", "Hình 3.10: Sơ đồ ca sử dụng Nộp bài tập trực tuyến đa định dạng", width_inch=5.9)
    add_use_case_spec_table_standard(
        "Bảng 3.14 Mô tả sơ đồ use case Nộp bài tập trực tuyến đa định dạng.",
        [
            "Sinh viên (ROLE_SINH_VIEN)",
            "Dịch vụ ngoại vi: Dịch vụ Lưu trữ Tệp tin (File Storage Service)"
        ],
        "Cho phép Sinh viên tải lên tệp bài làm trực tuyến với nhiều định dạng tệp khác nhau (.zip, .rar, .docx, .pdf, các tệp mã nguồn lẻ); hỗ trợ kéo thả tệp nhanh chóng vào vùng Dropzone, kiểm tra dung lượng tối đa (<= 50MB), ghi chú nội dung và ghi nhận chính xác mốc thời gian nộp bài so với hạn chót của đề bài.",
        [
            "Sinh viên là thành viên chính thức của lớp học",
            "Bài tập đang trong trạng thái mở nhận bài (chưa hết hạn hoặc đang trong khoảng thời gian cho phép nộp muộn)"
        ],
        [
            "1. Sinh viên mở chi tiết bài tập từ danh sách bài tập của lớp.",
            "2. Đọc kỹ nội dung yêu cầu, tải tệp tài liệu đề bài đính kèm và xem thang tiêu chí đánh giá (Rubric).",
            "3. Sinh viên kéo thả tệp bài làm (.zip hoặc tệp code) vào khu vực nộp bài hoặc nhấn 'Chọn tệp'.",
            "4. Hệ thống kiểm tra phần mở rộng tệp và kích thước tệp (dung lượng tối đa cho phép là 50MB).",
            "5. Sinh viên nhập ghi chú (nếu có) và nhấn nút 'Xác nhận nộp bài'.",
            "6. Hệ thống Backend lưu trữ tệp vật lý qua Dịch vụ Tệp tin, ghi nhận bản ghi vào bảng `bai_nop` với trạng thái CHO_CHAM, đồng thời đối soát thời gian để gán nhãn Nộp đúng hạn hoặc Nộp muộn.",
            "7. Giao diện cập nhật trạng thái 'Đã nộp bài' và hiển thị tên tệp cùng thời điểm nộp bài chính xác."
        ]
    )

    # 3.2.1.3.3 UC SV 03
    add_h5("3.2.1.3.3 Ca sử dụng: Tra cứu kết quả điểm số và phân tích lỗi sai (UC-SV-03)")
    add_body_p("Sơ đồ Hình 3.11 mô tả luồng sinh viên tiếp nhận điểm số chính thức và đọc bảng phân tích lỗi sai logic từ AI. Bảng 3.15 đặc tả chi tiết nghiệp vụ:")
    add_figure("hinh_uc_sv_03_tra_cuu_diem.png", "Hình 3.11: Sơ đồ ca sử dụng Tra cứu kết quả điểm số và phân tích lỗi sai", width_inch=5.9)
    add_use_case_spec_table_standard(
        "Bảng 3.15 Mô tả sơ đồ use case Tra cứu kết quả điểm số và phân tích lỗi sai.",
        ["Sinh viên (ROLE_SINH_VIEN)"],
        "Sinh viên xem chi tiết điểm số bài làm sau khi Giảng viên công bố; đọc các nhận xét sư phạm của giảng viên kèm bảng phân tích lỗi sai chi tiết, giải thích nguyên nhân gây lỗi thuật toán và các đề xuất tối ưu hóa cấu trúc mã nguồn được hệ thống hỗ trợ tổng hợp.",
        [
            "Bài nộp của sinh viên đã được Giảng viên chấm điểm và chuyển sang trạng thái DA_CHAM",
            "Kết quả điểm đã được Giảng viên công bố chính thức"
        ],
        [
            "1. Sinh viên nhận thông báo điểm số mới trên chuông thông báo hoặc truy cập trực tiếp vào bài tập đã nộp.",
            "2. Màn hình hiển thị điểm số chính thức trên thang điểm 10.0 cùng huy hiệu xếp loại bài làm.",
            "3. Sinh viên nhấp mở rộng mục 'Nhận xét & Đánh giá chi tiết' để đọc lời nhận xét từ Giảng viên.",
            "4. Đối với bài tập lập trình, hệ thống hiển thị chi tiết các dòng code phát sinh lỗi logic, kèm giải thích nguyên nhân và khuyến nghị cách khắc phục.",
            "5. Điểm số mới được tự động tính vào tiến độ học tập và cập nhật lại điểm trung bình môn trên Dashboard của sinh viên."
        ]
    )

    # 3.2.1.3.4 UC SV 04
    add_h5("3.2.1.3.4 Ca sử dụng: Trợ lý Gia sư ảo AI Tutor 24/7 (UC-SV-04)")
    add_body_p("Sơ đồ Hình 3.12 thể hiện tương tác giữa Sinh viên và mô hình Google Gemini AI theo phương pháp gợi mở sư phạm. Bảng 3.16 đặc tả chi tiết nghiệp vụ:")
    add_figure("hinh_uc_sv_04_ai_tutor.png", "Hình 3.12: Sơ đồ ca sử dụng Trợ lý Gia sư ảo AI Tutor 24/7", width_inch=5.9)
    add_use_case_spec_table_standard(
        "Bảng 3.16 Mô tả sơ đồ use case Trợ lý Gia sư ảo AI Tutor 24/7.",
        [
            "Sinh viên (ROLE_SINH_VIEN)",
            "Dịch vụ ngoại vi: Google Gemini AI (gemini-2.5-flash)"
        ],
        "Cung cấp cho Sinh viên một Trợ lý học tập thông minh hoạt động 24/7 ứng dụng mô hình ngôn ngữ lớn Google Gemini. AI Tutor đóng vai trò người hướng dẫn sư phạm: giải thích các khái niệm học thuật trừu tượng, phân tích nguyên nhân phát sinh lỗi biên dịch và gợi mở hướng tư duy giải quyết vấn đề (tuyệt đối không viết hộ mã nguồn hoàn chỉnh), lưu vết lịch sử trò chuyện theo từng phiên học tập.",
        [
            "Sinh viên đã đăng nhập và đang học tập trong một lớp học cụ thể",
            "Kết nối mạng Internet ổn định và hệ thống còn hạn mức Token AI khả dụng"
        ],
        [
            "1. Sinh viên mở widget 'AI Tutor' xuất hiện nổi tại góc dưới giao diện học tập.",
            "2. Sinh viên nhập câu hỏi thắc mắc lý thuyết hoặc dán đoạn mã nguồn gặp lỗi kèm thông báo lỗi của trình biên dịch.",
            "3. Hệ thống Backend tiếp nhận, kết hợp ngữ cảnh bài học và nạp System Prompt quy chuẩn sư phạm (định hướng phương pháp Socratic, không làm bài tập hộ) rồi gửi sang Gemini API.",
            "4. AI Gemini phân tích bản chất vấn đề và sinh phản hồi định dạng Markdown kèm ví dụ minh họa và câu hỏi định hướng tư duy.",
            "5. Giao diện render câu trả lời trực quan; toàn bộ hội thoại được tự động lưu vào bảng `lich_su_ai` để sinh viên có thể xem lại khi cần."
        ]
    )

    # ================= 3.2.1.4 PHÂN HỆ QUẢN TRỊ VIÊN & XÁC THỰC CHUNG =================
    add_h4("3.2.1.4 Phân hệ Quản trị hệ thống và Xác thực chung")
    add_body_p("Phân hệ Quản trị hệ thống và Xác thực chung chịu trách nhiệm duy trì tính toàn vẹn, bảo mật và an toàn vận hành tài nguyên công nghệ:")

    # 3.2.1.4.1 UC CHUNG 01
    add_h5("3.2.1.4.1 Ca sử dụng: Đăng ký, đăng nhập và xác thực hệ thống (UC-ALL-01)")
    add_body_p("Sơ đồ Hình 3.13 mô tả quy trình xác thực người dùng dựa trên Stateless JWT và phân quyền RBAC. Bảng 3.17 trình bày bản đặc tả chức năng chi tiết:")
    add_figure("hinh_uc_chung_01_xac_thuc.png", "Hình 3.13: Sơ đồ ca sử dụng Đăng ký, đăng nhập và xác thực hệ thống", width_inch=5.9)
    add_use_case_spec_table_standard(
        "Bảng 3.17 Mô tả sơ đồ use case Đăng ký, đăng nhập và xác thực hệ thống.",
        [
            "Sinh viên (ROLE_SINH_VIEN)",
            "Giảng viên (ROLE_GIAO_VIEN)",
            "Quản trị viên (ROLE_ADMIN)"
        ],
        "Hệ thống cho phép người dùng đăng ký tài khoản mới bằng email học tập, đăng nhập xác thực danh tính qua cơ chế JSON Web Token (JWT) và tự động phân quyền truy cập theo mô hình Phân quyền dựa trên vai trò (Role-Based Access Control - RBAC). Hệ thống hỗ trợ làm mới phiên làm việc an toàn với Refresh Token và mã hóa mật khẩu một chiều BCrypt.",
        [
            "Người dùng sở hữu tài khoản hợp lệ hoặc cung cấp email chưa tồn tại trong hệ thống khi đăng ký",
            "Thiết bị có kết nối mạng Internet và truy cập đúng tên miền hệ thống"
        ],
        [
            "1. Người dùng nhập thông tin Email và Mật khẩu tại màn hình Đăng nhập.",
            "2. Hệ thống kiểm tra tính hợp lệ của dữ liệu đầu vào (format email, độ dài mật khẩu >= 6 ký tự).",
            "3. Backend tiến hành băm mật khẩu và đối soát với bản ghi trong bảng `nguoi_dung` qua thuật toán BCrypt.",
            "4. Nếu thông tin khớp: Backend sinh Access Token (hạn 24 giờ) và Refresh Token (hạn 7 ngày), đính kèm quyền hạn (ROLE) vào payload và phản hồi về client.",
            "5. Frontend lưu JWT vào LocalStorage / HttpOnly Cookie và tự động điều hướng người dùng về trang Dashboard tương ứng với vai trò (Sinh viên, Giảng viên hoặc Quản trị viên)."
        ]
    )

    # 3.2.1.4.2 UC ADMIN 01
    add_h5("3.2.1.4.2 Ca sử dụng: Quản trị người dùng và giám sát hạn mức Gemini Token (UC-AD-01)")
    add_body_p("Sơ đồ Hình 3.14 biểu diễn quyền hạn của Quản trị viên trong việc kiểm soát danh mục tài khoản, nhật ký Audit và giám sát hạn mức tiêu thụ Token AI. Bảng 3.18 đặc tả chi tiết nghiệp vụ:")
    add_figure("hinh_uc_admin_01_quan_tri.png", "Hình 3.14: Sơ đồ ca sử dụng Quản trị người dùng và giám sát hạn mức Gemini Token", width_inch=5.9)
    add_use_case_spec_table_standard(
        "Bảng 3.18 Mô tả sơ đồ use case Quản trị người dùng và giám sát hạn mức Gemini Token.",
        [
            "Quản trị viên (ROLE_ADMIN)",
            "Dịch vụ ngoại vi: Google Gemini AI"
        ],
        "Hệ thống cung cấp giao diện quản trị toàn diện cho phép Quản trị viên quản lý danh mục tài khoản (khóa, mở khóa, cấp lại quyền hạn, hỗ trợ đặt lại mật khẩu); xem nhật ký hoạt động hệ thống (Audit Logs); đồng thời theo dõi thời gian thực số lượng token AI đã tiêu thụ, tỷ lệ cuộc gọi API thành công/thất bại và thiết lập hạn mức cảnh báo chi phí vận hành dịch vụ AI.",
        ["Đăng nhập với tài khoản Quản trị viên tối cao (ROLE_ADMIN)"],
        [
            "1. Quản trị viên đăng nhập vào phân hệ Quản trị hệ thống (Admin Portal).",
            "2. Quản lý tài khoản: Tìm kiếm người dùng theo tên hoặc email, kích hoạt/khóa tài khoản hoặc điều chỉnh vai trò (ROLE_GIAO_VIEN / ROLE_SINH_VIEN).",
            "3. Giám sát Token AI: Truy cập tab 'Giám sát Dịch vụ AI' để xem biểu đồ thống kê số lượng Token đầu vào (Prompt Tokens), Token đầu ra (Response Tokens) và chi phí ước tính theo ngày/tuần.",
            "4. Thiết lập hạn mức (Quota Alert): Quản trị viên cấu hình ngưỡng cảnh báo khi mức tiêu thụ token đạt 80% hoặc 90% giới hạn cho phép trong tháng.",
            "5. Xem Audit Logs: Kiểm tra lịch sử các hành động nhạy cảm trong hệ thống để phục vụ công tác bảo mật và kiểm toán dữ liệu."
        ]
    )

    # ================= 3.2.2 BIỂU ĐỒ HOẠT ĐỘNG (ACTIVITY DIAGRAMS) =================
    add_h3("3.2.2 Biểu đồ hoạt động các luồng nghiệp vụ chính (Activity Diagrams)")
    add_body_p("Biểu đồ hoạt động (Activity Diagram) mô tả chi tiết trình tự các bước thực hiện của các luồng nghiệp vụ quan trọng trong hệ thống, chỉ rõ sự phân công trách nhiệm giữa các làn phân quyền (Swimlanes): Làn Người dùng (Client Web/Mobile), Làn Hệ thống Backend (Spring Boot & CSDL) và Làn Dịch vụ ngoại vi (Google Gemini AI Cloud / Dịch vụ Tệp tin). Mỗi sơ đồ đều được kèm theo một bảng đặc tả quy trình hoạt động chi tiết phản ánh chính xác 100% logic điều khiển và cơ chế xử lý lỗi/fallback của hệ thống.")

    # 3.2.2.1 LUỒNG GIAO BÀI TẬP ĐA LỚP
    add_h4("3.2.2.1 Luồng nghiệp vụ: Giao bài tập đa lớp của Giảng viên")
    add_body_p("Biểu đồ Hình 3.15 mô tả quy trình Giảng viên biên soạn bài tập bằng Markdown, thiết lập tiêu chí Rubric và giao đồng thời cho nhiều lớp học. Chi tiết quy trình được trình bày tại Bảng 3.19:")
    add_figure("hinh_3_15_activity_giao_bai_tap.png", "Hình 3.15: Biểu đồ hoạt động luồng Giao bài tập đa lớp của Giảng viên", width_inch=6.2)
    add_activity_spec_table_standard(
        "Bảng 3.19 Đặc tả quy trình hoạt động luồng Giao bài tập đa lớp của Giảng viên.",
        [
            "Giảng viên (Client Web)",
            "Hệ thống Backend (Spring Boot & MySQL)",
            "Dịch vụ Lưu trữ Tệp tin (File Storage)"
        ],
        "Giảng viên đã đăng nhập thành công vào hệ thống với vai trò ROLE_GIAO_VIEN và đang phụ trách các lớp học hợp lệ.",
        [
            "1. Người dùng: Giảng viên truy cập giao diện Lớp học và chọn tính năng \"Tạo bài tập mới\".",
            "2. Soạn thảo: Soạn thảo đề bài bằng Markdown, cấu hình tiêu chí chấm điểm (Rubric), thang điểm tối đa và hạn chót nộp bài (Deadline).",
            "3. Lựa chọn phạm vi: Tích chọn danh sách các lớp học áp dụng, đính kèm tệp tài liệu hướng dẫn (nếu có) và nhấn nút \"Giao bài tập\".",
            "4. Xử lý tại Backend: Backend tiếp nhận DTO yêu cầu giao bài, kiểm tra tính hợp lệ của dữ liệu (Tiêu đề, hạn nộp, danh sách mã lớp):",
            "- Có tệp đính kèm: Chuyển tiếp luồng byte sang File Storage để lưu trữ vật lý và nhận lại URL tệp.",
            "- Không có tệp: Bỏ qua bước lưu trữ tệp và tiếp tục xử lý nghiệp vụ.",
            "5. Hợp lưu & Lưu CSDL: Backend khởi tạo đồng thời các bản ghi trong bảng `bai_tap` cho tất cả các lớp học được chọn, đồng thời tự động tạo các bản ghi tiến độ trong bảng `tien_do` cho toàn thể sinh viên thuộc các lớp đó.",
            "6. Phản hồi kết quả: Backend trả về phản hồi HTTP 200 OK kèm DTO bài tập đã tạo. Client hiển thị thông báo \"Giao bài thành công\" và điều hướng về trang danh sách bài tập của lớp."
        ],
        "Bản ghi bài tập được lưu thành công vào CSDL MySQL; sinh viên thuộc các lớp được chọn nhìn thấy bài tập mới trên Dashboard học tập."
    )

    # 3.2.2.2 LUỒNG NỘP BÀI TRỰC TUYẾN & BÓC TÁCH TỆP TIN
    add_h4("3.2.2.2 Luồng nghiệp vụ: Nộp bài trực tuyến và bóc tách tệp của Sinh viên")
    add_body_p("Biểu đồ Hình 3.16 biểu diễn luồng Sinh viên nộp bài tập trực tuyến, cơ chế kiểm tra tính hợp lệ và quy trình tự động giải nén bóc tách mã nguồn tại máy chủ. Bảng 3.20 đặc tả chi tiết quy trình:")
    add_figure("hinh_3_16_activity_nop_bai.png", "Hình 3.16: Biểu đồ hoạt động luồng Nộp bài trực tuyến và Bóc tách tệp tin của Sinh viên", width_inch=6.2)
    add_activity_spec_table_standard(
        "Bảng 3.20 Đặc tả quy trình hoạt động luồng Nộp bài trực tuyến và Bóc tách tệp tin.",
        [
            "Sinh viên (Client Web)",
            "Hệ thống Backend (Spring Boot & MySQL)",
            "Dịch vụ Tệp tin & Trích xuất (File Storage)"
        ],
        "Sinh viên đã đăng nhập với vai trò ROLE_SINH_VIEN và bài tập đang trong trạng thái mở nhận bài.",
        [
            "1. Thao tác người dùng: Sinh viên chọn bài tập cần nộp, kéo thả tệp bài làm (.zip, code, <= 50MB) vào vùng Dropzone và nhấn \"Xác nhận nộp bài\".",
            "2. Kiểm tra tính hợp lệ tại Backend: Backend Service tiếp nhận MultipartFile Request, kiểm tra dung lượng và phần mở rộng của tệp:",
            "- Không hợp lệ / >50MB: Trả mã lỗi 400 về Client kèm thông báo yêu cầu chọn lại tệp hợp lệ.",
            "- Hợp lệ: Chuyển tiếp luồng byte dữ liệu sang Dịch vụ Lưu trữ Tệp tin (File Storage).",
            "3. Lưu trữ và Phân loại tại File Storage: Hệ thống lưu tệp vật lý với tên mã hóa UUID ngẫu nhiên để chống ghi đè:",
            "- Là tệp nén (.zip / .rar): Tự động giải nén ngầm vào thư mục tạm, quét cấu trúc tệp và render cây thư mục mã nguồn.",
            "- Là tệp đơn: Lưu trữ tệp trực tiếp và trả về đường dẫn tải xuống.",
            "4. Hợp lưu & Cập nhật CSDL: Hai luồng xử lý tệp hội tụ tại Merge Node. Backend tạo mới bản ghi trong bảng `bai_nop` với trạng thái CHO_CHAM, đối soát mốc nộp bài so với deadline để gán nhãn Đúng hạn hoặc Nộp muộn, đồng thời cập nhật số lượng bài nộp trong bảng `tien_do`.",
            "5. Phản hồi kết quả: Backend chuyển đổi DTO trả về máy khách. Client cập nhật trạng thái \"Đã nộp bài\" và hiển thị trực quan cây thư mục mã nguồn vừa tải lên."
        ],
        "Bản ghi `bai_nop` được tạo trong CSDL MySQL, tệp bài làm được lưu trữ an toàn và sẵn sàng cho giảng viên chấm điểm."
    )

    # 3.2.2.3 LUỒNG CHẤM ĐIỂM BÁN TỰ ĐỘNG AI SEMANTIC GRADING (CHUẨN HÌNH MẪU 100%)
    add_h4("3.2.2.3 Luồng nghiệp vụ: Chấm điểm bán tự động AI Semantic Grading")
    add_body_p("Biểu đồ Hình 3.17 mô tả chi tiết quy trình chấm điểm bán tự động kết hợp Google Gemini AI Cloud, cơ chế ngắt mạch bảo vệ (Circuit Breaker) và phân nhánh dự phòng (Heuristic Fallback). Bảng 3.21 trình bày bản đặc tả quy trình hoạt động chi tiết:")
    add_figure("hinh_3_17_activity_cham_diem_ai.png", "Hình 3.17: Biểu đồ hoạt động luồng Chấm điểm thông minh AI Semantic Grading", width_inch=6.2)
    add_activity_spec_table_standard(
        "Bảng 3.21 Đặc tả quy trình hoạt động luồng Chấm điểm thông minh AI Semantic Grading.",
        [
            "Người dùng (Giảng viên Web)",
            "Hệ thống Backend (Spring Boot & CSDL)",
            "Google Gemini AI Cloud (gemini-2.5-flash)"
        ],
        "Giảng viên đã mở chi tiết một bài nộp của sinh viên ở trạng thái CHO_CHAM; khóa API Gemini hợp lệ.",
        [
            "1. Người dùng: Giảng viên mở chi tiết bài nộp của sinh viên và nhấn nút \"AI Gợi ý chấm điểm\" (AI Semantic Grading).",
            "2. Đóng gói dữ liệu tại Backend: Backend Service tiếp nhận yêu cầu, trích xuất mã nguồn bài làm đã bóc tách, nội dung đề bài và bảng tiêu chí Rubric, đóng gói thành cấu trúc Prompt tuân thủ JSON Schema định sẵn.",
            "3. Kiểm tra trạng thái mạch (Circuit Breaker):",
            "- Trạng thái Closed (Bình thường): Gửi yêu cầu qua REST API tới Google Gemini AI Cloud (mô hình gemini-2.5-flash).",
            "- Trạng thái Open (Ngắt mạch bảo vệ): Chuyển trực tiếp sang nhánh dự phòng nội bộ (Heuristic Fallback).",
            "4. Xử lý tại AI Cloud: Mô hình Gemini 2.5 Flash phân tích cú pháp logic code, đối chiếu từng tiêu chí trong Rubric để suy luận điểm số và phát hiện lỗi sai thuật toán:",
            "- Nếu thành công: Trả về chuỗi JSON cấu trúc chuẩn hóa gồm: diemGoiY, nhanXet, danhGiaChiTiet, doanMaLoi.",
            "- Nếu lỗi / Timeout: Bắt ngoại lệ và kích hoạt thuật toán Chấm điểm dự phòng nội bộ (Heuristic Fallback) dựa trên số lượng testcase cơ bản.",
            "5. Hợp lưu & Đổ dữ liệu: Hai luồng kết quả (từ AI Cloud hoặc Fallback) hội tụ tại Merge Node M1. Backend phân rã dữ liệu và trả DTO gợi ý về Client.",
            "6. Tinh chỉnh và Phê duyệt (Human-in-the-loop): Giao diện tự động điền gợi ý điểm và nhận xét vào form. Giảng viên xem xét, hiệu chỉnh điểm số theo ý định sư phạm và nhấn nút \"Lưu & Công bố điểm\".",
            "7. Cập nhật CSDL: Backend lưu bản ghi điểm vào bảng `cham_diem`, chuyển trạng thái `bai_nop` thành DA_CHAM, tính lại điểm trung bình môn trong bảng `tien_do` và phát thông báo kết quả điểm cho sinh viên."
        ],
        "Điểm số chính thức được lưu vào CSDL, bảng điểm của lớp được cập nhật và sinh viên nhận được thông báo kết quả."
    )

    # 3.2.2.4 LUỒNG TRỢ LÝ GIA SƯ ẢO AI TUTOR 24/7
    add_h4("3.2.2.4 Luồng nghiệp vụ: Tương tác hỏi đáp với Trợ lý Gia sư ảo AI Tutor 24/7")
    add_body_p("Biểu đồ Hình 3.18 mô tả quy trình hỏi đáp kiến thức bài học và giải thích lỗi mã nguồn giữa Sinh viên và Trợ lý AI Tutor theo phương pháp gợi mở sư phạm. Chi tiết quy trình được đặc tả tại Bảng 3.22:")
    add_figure("hinh_3_18_activity_ai_tutor.png", "Hình 3.18: Biểu đồ hoạt động luồng Trợ lý Gia sư ảo AI Tutor 24/7", width_inch=6.2)
    add_activity_spec_table_standard(
        "Bảng 3.22 Đặc tả quy trình hoạt động luồng Trợ lý Gia sư ảo AI Tutor 24/7.",
        [
            "Sinh viên (Client Web)",
            "Hệ thống Backend (Spring Boot & CSDL)",
            "Google Gemini AI Cloud (gemini-2.5-flash)"
        ],
        "Sinh viên đã đăng nhập và đang học tập trong một lớp học cụ thể trên hệ thống.",
        [
            "1. Thao tác người dùng: Sinh viên mở widget AI Tutor tại góc dưới màn hình học tập, nhập câu hỏi lý thuyết hoặc dán đoạn mã nguồn phát sinh lỗi biên dịch và bấm \"Gửi câu hỏi\".",
            "2. Kiểm tra hạn mức tại Backend: Backend tiếp nhận yêu cầu, kiểm tra hạn mức sử dụng Token (Quota Check) của tài khoản trong ngày:",
            "- Vượt hạn mức: Trả về thông báo cảnh báo \"Hệ thống AI đạt hạn mức, vui lòng thử lại sau\".",
            "- Khả dụng: Tiếp tục xử lý truy vấn.",
            "3. Đóng gói ngữ cảnh sư phạm: Backend nạp System Prompt quy định phương pháp gợi mở Socratic (tuyệt đối không giải hộ bài tập hoàn chỉnh), kết hợp ngữ cảnh bài học hiện tại và lịch sử trao đổi gần nhất từ bảng `lich_su_ai`.",
            "4. Xử lý tại AI Cloud: Backend gửi REST API sang Google Gemini 2.5 Flash. Mô hình AI suy luận bản chất lỗi sai, sinh phản hồi định dạng Markdown kèm code snippet minh họa và câu hỏi định hướng tư duy.",
            "5. Lưu nhật ký & Cập nhật hạn mức: Backend tiếp nhận phản hồi, ghi lại cặp câu hỏi - câu trả lời vào bảng `lich_su_ai`, đồng thời ghi nhận số lượng prompt_tokens và response_tokens vào bảng `token_usage`.",
            "6. Trả kết quả: Backend gửi DTO tin nhắn về Client. Giao diện widget render Markdown trực quan, cho phép sinh viên sao chép mã code và tiếp tục đặt câu hỏi đào sâu kiến thức."
        ],
        "Phiên hội thoại được lưu vết trong CSDL, sinh viên nhận được lời giải đáp định hướng sư phạm tức thời."
    )

    # ================= 3.2.3 BIỂU ĐỒ TUẦN TỰ (SEQUENCE DIAGRAMS) =================
    add_h3("3.2.3 Biểu đồ tuần tự các chức năng phức tạp (Sequence Diagrams)")
    add_body_p("Biểu đồ tuần tự (Sequence Diagram) tập trung mô hình hóa sự tương tác động theo trục thời gian giữa các đối tượng phần mềm: Người dùng (Actor), Giao diện (Client React), Máy chủ điều khiển (Spring Boot Controllers & Services), Cổng kết nối AI (Google Gemini API) và Tầng cơ sở dữ liệu (MySQL). Các biểu đồ dưới đây được thiết kế chau chuốt, chính xác 100% với kiến trúc mã nguồn dự án, sử dụng đầy đủ các khối rẽ nhánh điều kiện Alternate Fragment (alt), thanh kích hoạt thời gian thực (Activation Bars) và thông điệp đánh số thứ tự tuần tự.")

    # 3.2.3.1 SEQUENCE XÁC THỰC JWT
    add_h4("3.2.3.1 Biểu đồ tuần tự: Xác thực đăng nhập qua JWT và Phân quyền RBAC")
    add_body_p("Biểu đồ Hình 3.19 chi tiết hóa luồng thông điệp khi người dùng gửi thông tin đăng nhập, quá trình đối soát mật khẩu băm BCrypt trong CSDL, xử lý rẽ nhánh thất bại/thành công trong khối alt và quy trình phát hành bộ đôi Access Token & Refresh Token. Chi tiết thông điệp được trình bày tại Bảng 3.23:")
    add_figure("hinh_3_19_sequence_xac_thuc_jwt.png", "Hình 3.19: Biểu đồ tuần tự luồng Xác thực đăng nhập qua JWT và Phân quyền RBAC", width_inch=6.2)
    add_sequence_spec_table_standard(
        "Bảng 3.23 Đặc tả tương tác tuần tự luồng Xác thực đăng nhập qua JWT và Phân quyền RBAC.",
        [
            "Người dùng (Sinh viên / Giảng viên / Quản trị viên)",
            "Giao diện (Web / App React)",
            "Máy chủ hệ thống (Spring Boot Backend)",
            "Cơ sở dữ liệu (MySQL)"
        ],
        "Người dùng truy cập trang Đăng nhập của hệ thống trên trình duyệt Web hoặc ứng dụng.",
        [
            "(1) Người dùng nhập thông tin đăng nhập gồm Email và Mật khẩu vào form giao diện.",
            "(2) Giao diện gửi yêu cầu đăng nhập bằng HTTP POST tới endpoint `/api/auth/login` trên Máy chủ.",
            "(3) Máy chủ tiếp nhận request, gọi truy vấn tìm kiếm bản ghi người dùng theo email trong bảng `nguoi_dung`.",
            "(4) CSDL trả về bản ghi người dùng chứa mật khẩu đã băm bằng thuật toán BCrypt, vai trò và trạng thái tài khoản.",
            "(5) Máy chủ thực hiện đối soát mã băm mật khẩu qua BCryptPasswordEncoder và kiểm tra trạng thái hoạt động.",
            "(6) Nếu sai thông tin hoặc tài khoản bị khóa: Máy chủ trả về mã lỗi HTTP 401 Unauthorized kèm thông báo lỗi.",
            "(7) Giao diện nhận mã lỗi, dừng xử lý và hiển thị thông báo yêu cầu kiểm tra lại email/mật khẩu cho người dùng.",
            "(8) Nếu thông tin hợp lệ: Máy chủ tự động khởi tạo cặp mã JWT Token (Access Token hạn 24h và Refresh Token hạn 7 ngày ký HMAC-SHA256).",
            "(9) Máy chủ gọi lệnh cập nhật mốc thời gian đăng nhập cuối (last_login) vào CSDL.",
            "(10) CSDL phản hồi xác nhận cập nhật thành công.",
            "(11) Máy chủ trả về HTTP 200 OK kèm payload chứa JWT Token, thông tin họ tên, email và quyền hạn (ROLE).",
            "(12) Giao diện lưu token vào LocalStorage/Cookie an toàn và tự động chuyển hướng người dùng về trang Dashboard tương ứng."
        ],
        "Khối điều kiện rẽ nhánh alt chia làm 2 kịch bản:\n- Nhánh [Sai thông tin đăng nhập hoặc tài khoản bị khóa]: Hệ thống ngắt luồng, trả mã lỗi 401 Unauthorized và hiển thị cảnh báo đỏ trên màn hình đăng nhập.\n- Nhánh [Xác thực thông tin hợp lệ]: Hệ thống sinh chữ ký số JWT, cập nhật nhật ký đăng nhập và chuyển hướng người dùng vào phiên làm việc chính thức.",
        "Người dùng đăng nhập thành công, phiên làm việc được duy trì an toàn qua JWT Token và giao diện hiển thị Dashboard đúng thẩm quyền."
    )

    # 3.2.3.2 SEQUENCE CHẤM ĐIỂM AI SEMANTIC GRADING
    add_h4("3.2.3.2 Biểu đồ tuần tự: Quy trình Chấm điểm bán tự động AI Semantic Grading")
    add_body_p("Biểu đồ Hình 3.20 mô hình hóa toàn diện quy trình Giảng viên yêu cầu trí tuệ nhân tạo chấm bài, quá trình kết nối an toàn sang Google Gemini API, xử lý rẽ nhánh chịu lỗi qua Circuit Breaker / Heuristic Fallback và cơ chế Human-in-the-loop phê duyệt điểm số. Chi tiết tương tác được đặc tả tại Bảng 3.24:")
    add_figure("hinh_3_20_sequence_cham_diem_ai.png", "Hình 3.20: Biểu đồ tuần tự quy trình Chấm điểm bán tự động AI Semantic Grading", width_inch=6.2)
    add_sequence_spec_table_standard(
        "Bảng 3.24 Đặc tả tương tác tuần tự quy trình Chấm điểm bán tự động AI Semantic Grading.",
        [
            "Giảng viên (Teacher)",
            "Giao diện (Teacher UI)",
            "Máy chủ (Spring Boot Backend)",
            "Google Gemini AI API (gemini-2.5-flash)",
            "Cơ sở dữ liệu (MySQL)"
        ],
        "Giảng viên mở giao diện chi tiết một bài nộp ở trạng thái CHO_CHAM; khóa API Gemini hợp lệ.",
        [
            "(1) Giảng viên nhấn nút \"AI Gợi ý chấm điểm\" trên giao diện chi tiết bài nộp của sinh viên.",
            "(2) Giao diện gửi HTTP POST request tới endpoint `/api/giang-vien/ai-cham-diem/{baiNopId}`.",
            "(3) Máy chủ truy vấn CSDL để lấy Đề bài, Tiêu chí Rubric và nội dung các file mã nguồn đã bóc tách từ tệp zip.",
            "(4) CSDL trả về toàn bộ văn bản đề bài, tiêu chí thang điểm và các đoạn code nguồn của sinh viên.",
            "(5) Máy chủ đóng gói System Prompt quy định định dạng JSON Schema và gửi REST API tới Google Gemini 2.5 Flash.",
            "(6) Nếu gặp lỗi mạng / Timeout hoặc hết token: Máy chủ kích hoạt phương thức dự phòng Heuristic Fallback nội bộ.",
            "(7) Nhánh Fallback: Trả về DTO điểm số dự phòng tính theo tỷ lệ hoàn thành testcase mặc định.",
            "(8) Nếu Gemini phân tích thành công: AI Cloud trả về chuỗi JSON gồm: diemGoiY, nhanXet, danhGiaChiTiet, doanMaLoi.",
            "(9) Máy chủ ghi nhận số lượng token đầu vào/đầu ra vào bảng `token_usage` để quản lý ngân sách vận hành.",
            "(10) CSDL xác nhận ghi log token thành công.",
            "(11) Máy chủ đóng gói DTO phản hồi chứa điểm gợi ý và phân tích lỗi sai gửi về Giao diện.",
            "(12) Giao diện tự động điền các giá trị do AI đề xuất vào các ô nhập liệu điểm số và nhận xét.",
            "(13) Giảng viên xem xét (Human-in-the-loop), tinh chỉnh điểm số theo ý định sư phạm và bấm \"Lưu & Công bố điểm\".",
            "(14) Giao diện gửi request công bố điểm chính thức (POST `/api/giang-vien/luu-diem`) lên Máy chủ.",
            "(15) Máy chủ thực hiện Transaction: Lưu bản ghi vào bảng `cham_diem`, chuyển trạng thái `bai_nop` thành DA_CHAM, tính lại điểm trung bình trong bảng `tien_do` và tạo thông báo mới trong bảng `thong_bao`.",
            "(16) CSDL xác nhận commit giao dịch thành công.",
            "(17) Máy chủ gửi phản hồi thành công; Giao diện hiển thị thông báo \"Đã công bố điểm chính thức thành công\"."
        ],
        "Khối điều kiện rẽ nhánh alt bao quát cơ chế chịu lỗi của hệ sinh thái AI:\n- Nhánh [Lỗi mạng / Timeout / Hết hạn mức Token]: Hệ thống bắt ngoại lệ thông minh, kích hoạt thuật toán Chấm điểm dự phòng nội bộ (Heuristic Fallback), đảm bảo quy trình chấm thi không bao giờ bị đình trệ.\n- Nhánh [Gemini phân tích thành công]: Nhận chuỗi JSON có cấu trúc chặt chẽ, ghi nhật ký tiêu thụ tài nguyên và tự động điền dữ liệu lên form cho Giảng viên phê duyệt.",
        "Điểm số chính thức cùng lời nhận xét sư phạm được lưu trữ vĩnh viễn trong CSDL; học bạ điện tử của sinh viên được cập nhật tức thời."
    )

    # 3.2.3.3 SEQUENCE AI TUTOR 24/7
    add_h4("3.2.3.3 Biểu đồ tuần tự: Tương tác hỏi đáp với Trợ lý Gia sư ảo AI Tutor 24/7")
    add_body_p("Biểu đồ Hình 3.21 mô tả luồng tương tác thời gian thực giữa Sinh viên và Trợ lý AI Tutor, quá trình kiểm tra hạn mức Token (Quota Check) theo ngày, nạp ngữ cảnh bài học và sinh phản hồi gợi mở Socratic. Chi tiết tương tác được đặc tả tại Bảng 3.25:")
    add_figure("hinh_3_21_sequence_ai_tutor.png", "Hình 3.21: Biểu đồ tuần tự luồng Trợ lý Gia sư ảo AI Tutor 24/7", width_inch=6.2)
    add_sequence_spec_table_standard(
        "Bảng 3.25 Đặc tả tương tác tuần tự luồng Trợ lý Gia sư ảo AI Tutor 24/7.",
        [
            "Sinh viên (Student)",
            "Giao diện (AI Tutor Widget)",
            "Máy chủ (Spring Boot Backend)",
            "Google Gemini AI API (gemini-2.5-flash)",
            "Cơ sở dữ liệu (MySQL)"
        ],
        "Sinh viên đã đăng nhập và đang truy cập vào một lớp học trực tuyến trên hệ thống.",
        [
            "(1) Sinh viên nhập thắc mắc lý thuyết hoặc dán đoạn mã nguồn phát sinh lỗi biên dịch vào khung chat.",
            "(2) Widget gửi yêu cầu hỏi đáp bằng HTTP POST tới endpoint `/api/sinh-vien/ai-tutor/chat`.",
            "(3) Máy chủ truy vấn bảng `token_usage` để kiểm tra tổng số token mà sinh viên đã sử dụng trong ngày hôm nay.",
            "(4) CSDL trả về số lượng token khả dụng của sinh viên theo hạn mức được cấu hình.",
            "(5) Nếu vượt quá hạn mức token: Máy chủ trả về mã HTTP 429 Too Many Requests kèm thông báo giới hạn.",
            "(6) Widget hiển thị cảnh báo màu vàng yêu cầu sinh viên quay trở lại vào ngày hôm sau hoặc nhờ giảng viên trợ giúp.",
            "(7) Nếu hạn mức khả dụng: Máy chủ truy vấn 5 tin nhắn trao đổi gần nhất từ bảng `lich_su_ai` và thông tin bài học hiện tại.",
            "(8) CSDL trả về lịch sử hội thoại và tóm tắt kiến thức của bài học.",
            "(9) Máy chủ nạp System Prompt quy định phương pháp gợi mở Socratic (không làm bài tập hộ) và gửi REST API tới Gemini 2.5 Flash.",
            "(10) Mô hình AI phân tích bản chất lỗi, sinh phản hồi định hướng tư duy và tạo code snippet minh họa dạng Markdown.",
            "(11) Máy chủ lưu cặp tin nhắn (USER và MODEL) vào bảng `lich_su_ai`, đồng thời ghi nhận số lượng token tiêu thụ vào `token_usage`.",
            "(12) CSDL xác nhận lưu thành công.",
            "(13) Máy chủ trả về DTO câu trả lời cho Client.",
            "(14) Widget render câu trả lời Markdown trực quan, hỗ trợ tính năng sao chép code một chạm và cho phép sinh viên tiếp tục đặt câu hỏi."
        ],
        "Khối điều kiện rẽ nhánh alt kiểm soát hạn ngạch điện toán đám mây:\n- Nhánh [Vượt quá hạn mức Token cho phép trong ngày]: Bảo vệ chi phí API của nhà trường bằng cách chặn các yêu cầu spam, thông báo lịch sự đến sinh viên.\n- Nhánh [Hạn mức Token khả dụng]: Ghép lịch sử hội thoại để duy trì ngữ cảnh trao đổi liên tục (Context-aware Chatbot), kích hoạt AI suy luận sư phạm và cập nhật học bạ tương tác.",
        "Nội dung trao đổi được lưu vết trọn vẹn trong CSDL; sinh viên tháo gỡ được bế tắc tư duy và nắm vững kiến thức lập trình."
    )

    def set_cell_black_borders(cell):
        tcPr = cell._tc.get_or_add_tcPr()
        tcBorders = parse_xml(f'<w:tcBorders {nsdecls("w")}>'
                              f'<w:top w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
                              f'<w:bottom w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
                              f'<w:left w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
                              f'<w:right w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
                              f'</w:tcBorders>')
        tcPr.append(tcBorders)

    def add_db_table_standard(rows_data, caption_text):
        """
        Tạo bảng đặc tả cấu trúc dữ liệu theo đúng chuẩn format mẫu (media_1795360413764_1fcea0a2.png):
        4 cột: Tên trường | Kiểu dữ liệu | Mô tả | Khóa
        Tiêu đề bảng căn giữa phía trên.
        """
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_before = Pt(8)
        p_cap.paragraph_format.space_after = Pt(3)
        run_cap = p_cap.add_run(caption_text)
        run_cap.bold = True
        run_cap.font.name = 'Times New Roman'
        run_cap.font.size = Pt(11)
        run_cap.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

        headers = ["Tên trường", "Kiểu dữ liệu", "Mô tả", "Khóa"]
        col_widths = [Cm(3.2), Cm(3.3), Cm(7.8), Cm(1.7)]

        table = doc.add_table(rows=len(rows_data) + 1, cols=4)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        table.autofit = False

        # Header Row
        hdr_cells = table.rows[0].cells
        for i, header_text in enumerate(headers):
            hdr_cells[i].text = header_text
            hdr_cells[i].width = col_widths[i]
            set_cell_background(hdr_cells[i], "F2F2F2")
            set_cell_margins(hdr_cells[i], top=65, bottom=65, left=75, right=75)
            set_cell_black_borders(hdr_cells[i])
            for p in hdr_cells[i].paragraphs:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p.paragraph_format.line_spacing = 1.0
                p.paragraph_format.space_before = Pt(0)
                p.paragraph_format.space_after = Pt(0)
                for run in p.runs:
                    run.font.name = 'Times New Roman'
                    run.font.size = Pt(11)
                    run.bold = True
                    run.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

        # Data Rows
        for r_idx, row_values in enumerate(rows_data):
            row_cells = table.rows[r_idx + 1].cells
            for c_idx in range(4):
                val = row_values[c_idx]
                row_cells[c_idx].text = val
                row_cells[c_idx].width = col_widths[c_idx]
                set_cell_margins(row_cells[c_idx], top=55, bottom=55, left=75, right=75)
                set_cell_black_borders(row_cells[c_idx])
                for p in row_cells[c_idx].paragraphs:
                    p.paragraph_format.line_spacing = 1.05
                    p.paragraph_format.space_before = Pt(0)
                    p.paragraph_format.space_after = Pt(0)
                    if c_idx == 0:
                        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                        for run in p.runs:
                            run.font.name = 'Times New Roman'
                            run.font.size = Pt(10.5)
                            run.bold = True
                            run.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
                    elif c_idx == 1:
                        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                        for run in p.runs:
                            run.font.name = 'Times New Roman'
                            run.font.size = Pt(10)
                            run.font.color.rgb = RGBColor(0x11, 0x18, 0x27)
                    elif c_idx == 2:
                        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                        for run in p.runs:
                            run.font.name = 'Times New Roman'
                            run.font.size = Pt(10)
                            run.font.color.rgb = RGBColor(0x11, 0x18, 0x27)
                    elif c_idx == 3:
                        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                        for run in p.runs:
                            run.font.name = 'Times New Roman'
                            run.font.size = Pt(10.5)
                            run.bold = True
                            run.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

        p_spacer = doc.add_paragraph()
        p_spacer.paragraph_format.space_before = Pt(0)
        p_spacer.paragraph_format.space_after = Pt(5)

    # ================= 3.3 THIẾT KẾ CƠ SỞ DỮ LIỆU =================
    add_h2("3.3 Thiết kế cơ sở dữ liệu (Database Design)")
    add_body_p("Cơ sở dữ liệu của hệ thống Quản lý học tập thông minh Smart LMS được xây dựng trên hệ quản trị cơ sở dữ liệu quan hệ MySQL 8.0, tuân thủ nghiêm ngặt các nguyên tắc chuẩn hóa dữ liệu mức 3 (Third Normal Form - 3NF). Thiết kế loại bỏ hoàn toàn các dị thường dư thừa dữ liệu (Redundancy Anomalies), ngăn ngừa các lỗi bất nhất khi chèn, sửa hoặc xóa dữ liệu, đồng thời đảm bảo tính toàn vẹn tham chiếu thông qua hệ thống khóa chính (PK) và khóa ngoại (FK) chặt chẽ. Hệ thống bảng được tối ưu hóa chỉ mục (Indexes) trên các trường thường xuyên tra cứu như email, mã lớp, mã bài nộp nhằm đáp ứng tải truy cập đồng thời lớn và phục vụ các bài toán truy vấn phân tích học tập.")

    # 3.3.1 LƯỢC ĐỒ THỰC THỂ LIÊN KẾT (ERD)
    add_h3("3.3.1 Lược đồ thực thể liên kết (ERD)")
    add_body_p("Lược đồ thực thể liên kết (Entity Relationship Diagram - ERD) của hệ thống bao gồm chính xác 10 bảng thực thể cốt lõi, phản ánh toàn diện các luồng nghiệp vụ giảng dạy, học tập và tương tác AI:")
    add_bullet_p("Quan hệ 1 - N giữa `nguoi_dung` (Giảng viên) và `lop_hoc`: ", "Một tài khoản người dùng có vai trò GIAO_VIEN có thể khởi tạo và quản trị nhiều lớp học trong từng học kỳ thông qua khóa ngoại `giao_vien_id`.")
    add_bullet_p("Quan hệ N - N giữa `nguoi_dung` (Sinh viên) và `lop_hoc`: ", "Được phân rã qua bảng trung gian `thanh_vien_lop` với hai khóa ngoại `sinh_vien_id` và `lop_hoc_id`, phản ánh một sinh viên có thể tham gia nhiều lớp học và mỗi lớp học tập hợp nhiều sinh viên.")
    add_bullet_p("Quan hệ N - N quản lý chuyên môn giữa `nguoi_dung` (Giảng viên) và `nguoi_dung` (Sinh viên): ", "Được thiết lập thông qua bảng `sinh_vien_giao_vien` với hai khóa ngoại `giao_vien_id` và `sinh_vien_id`, phục vụ việc giảng viên theo dõi, ghi chú chuyên môn cá nhân hóa cho từng sinh viên.")
    add_bullet_p("Quan hệ 1 - N giữa `lop_hoc` và `bai_tap`: ", "Trong một không gian lớp học, giảng viên có thể công bố nhiều bài tập theo tiến trình tuần học qua khóa ngoại `lop_hoc_id`.")
    add_bullet_p("Quan hệ 1 - N giữa `bai_tap` và `bai_nop`: ", "Mỗi đề bài tập được giao sẽ nhận về nhiều bài làm nộp lên từ các sinh viên thuộc lớp thông qua khóa ngoại `bai_tap_id`.")
    add_bullet_p("Quan hệ 1 - N giữa `nguoi_dung` (Sinh viên) và `bai_nop`: ", "Một sinh viên có thể thực hiện nộp nhiều bài tập khác nhau trong suốt khóa học thông qua khóa ngoại `sinh_vien_id`.")
    add_bullet_p("Quan hệ 1 - 1 giữa `bai_nop` và `cham_diem`: ", "Mỗi bài nộp của sinh viên có duy nhất một kết quả chấm điểm chính thức do giảng viên phê duyệt. Mối quan hệ được ràng buộc chặt chẽ qua khóa ngoại `bai_nop_id` kết hợp ràng buộc UNIQUE.")
    add_bullet_p("Quan hệ 1 - N giữa `nguoi_dung` (Giảng viên) và `cham_diem`: ", "Một giảng viên có thể thực hiện chấm điểm và công bố nhận xét cho nhiều bài làm của sinh viên qua khóa ngoại `giao_vien_id`.")
    add_bullet_p("Quan hệ liên kết tổng hợp giữa (`sinh_vien_id`, `lop_hoc_id`) và `tien_do`: ", "Mỗi sinh viên trong một lớp học cụ thể sở hữu một bản ghi theo dõi tiến độ duy nhất qua bảng `tien_do`, tự động cập nhật tổng bài tập, bài đã nộp, bài đã chấm, điểm trung bình và tỷ lệ hoàn thành.")
    add_bullet_p("Quan hệ 1 - N giữa `nguoi_dung` và `thong_bao`: ", "Một người dùng nhận về nhiều thông báo trong hòm thư cá nhân liên quan đến bài tập mới, kết quả điểm số hoặc nhắc nhở qua khóa ngoại `nguoi_nhan_id`.")
    add_bullet_p("Quan hệ 1 - N giữa `nguoi_dung` và `lich_su_ai`: ", "Mỗi người dùng lưu vết toàn bộ các phiên tương tác, hội thoại hỏi đáp và phản hồi phân tích từ trợ lý trí tuệ nhân tạo Gemini AI qua khóa ngoại `nguoi_dung_id`.")

    add_figure("hinh_3_22_erd_co_so_du_lieu.png", "Hình 3.22: Lược đồ thực thể liên kết (ERD) cơ sở dữ liệu Smart LMS", width_inch=6.3)

    # 3.3.2 MÔ TẢ CHI TIẾT CÁC BẢNG DỮ LIỆU
    add_h3("3.3.2 Mô tả chi tiết các bảng dữ liệu (Data Dictionary)")
    add_body_p("Phần này trình bày từ điển dữ liệu (Data Dictionary) chi tiết của toàn bộ 10 bảng thực thể trong hệ thống, bao gồm tên trường, kiểu dữ liệu, ngữ nghĩa nghiệp vụ và các ràng buộc khóa (PK: Khóa chính, FK: Khóa ngoại, UK: Khóa duy nhất).")

    # 3.3.2.1 Bảng nguoi_dung
    add_h4("3.3.2.1 Bảng dữ liệu người dùng (nguoi_dung)")
    add_body_p("Bảng `nguoi_dung` lưu trữ thông tin tài khoản, danh tính cá nhân và quyền hạn truy cập của toàn bộ các đối tượng người dùng tham gia vào hệ thống (Quản trị viên, Giảng viên, Sinh viên).")
    rows_nguoi_dung = [
        ["id", "BIGINT", "Khóa chính tài khoản người dùng, tự động tăng", "PK"],
        ["email", "VARCHAR(150)", "Địa chỉ email duy nhất dùng để đăng nhập và nhận thông báo hệ thống", "UK"],
        ["mat_khau", "VARCHAR(255)", "Mật khẩu tài khoản đã được mã hóa an toàn bằng thuật toán BCrypt", ""],
        ["ho_ten", "VARCHAR(100)", "Họ và tên đầy đủ của người dùng (Sinh viên, Giảng viên, Quản trị viên)", ""],
        ["so_dien_thoai", "VARCHAR(20)", "Số điện thoại liên hệ cá nhân của người dùng", ""],
        ["vai_tro", "ENUM(...)", "Vai trò phân quyền hệ thống: 'ADMIN', 'GIAO_VIEN', 'SINH_VIEN'", ""],
        ["anh_dai_dien", "VARCHAR(255)", "Đường dẫn URL ảnh đại diện cá nhân lưu trữ trên hệ thống", ""],
        ["ngay_tao", "DATETIME", "Thời điểm tạo tài khoản người dùng trên hệ thống", ""],
        ["ngay_cap_nhat", "DATETIME", "Thời điểm cập nhật thông tin tài khoản gần nhất", ""],
        ["gioi_tinh", "VARCHAR(20)", "Giới tính người dùng: 'NAM', 'NU', 'KHAC'", ""]
    ]
    add_db_table_standard(rows_nguoi_dung, "Bảng 3.26 Mô tả dữ liệu bảng nguoi_dung")

    # 3.3.2.2 Bảng lop_hoc
    add_h4("3.3.2.2 Bảng dữ liệu lớp học (lop_hoc)")
    add_body_p("Bảng `lop_hoc` quản lý thông tin các không gian học tập trực tuyến do giảng viên phụ trách, bao gồm mã mời tham gia, ảnh bìa và cấu hình tự do tham gia.")
    rows_lop_hoc = [
        ["id", "BIGINT", "Khóa chính lớp học, tự động tăng", "PK"],
        ["ten_lop", "VARCHAR(200)", "Tên lớp học hoặc học phần đào tạo do giảng viên thiết lập", ""],
        ["mo_ta", "TEXT", "Mô tả chi tiết mục tiêu môn học, đề cương và yêu cầu giảng dạy", ""],
        ["ma_lop", "VARCHAR(50)", "Mã tham gia lớp học duy nhất gồm chuỗi ký tự ngẫu nhiên", "UK"],
        ["anh_bia", "VARCHAR(255)", "Đường dẫn ảnh bìa đại diện trang trí không gian lớp học", ""],
        ["giao_vien_id", "BIGINT", "Khóa ngoại tham chiếu đến giảng viên quản lý (nguoi_dung.id)", "FK"],
        ["ngay_tao", "DATETIME", "Thời điểm khởi tạo lớp học", ""],
        ["ngay_cap_nhat", "DATETIME", "Thời điểm cập nhật thông tin lớp học gần nhất", ""],
        ["cho_phep_ma_lop", "BIT(1)", "Trạng thái cho phép sinh viên tự tham gia qua mã lớp (1: Bật, 0: Khóa)", ""]
    ]
    add_db_table_standard(rows_lop_hoc, "Bảng 3.27 Mô tả dữ liệu bảng lop_hoc")

    # 3.3.2.3 Bảng thanh_vien_lop
    add_h4("3.3.2.3 Bảng dữ liệu thành viên lớp (thanh_vien_lop)")
    add_body_p("Bảng `thanh_vien_lop` đóng vai trò thực thể liên kết phân rã quan hệ N - N giữa sinh viên và lớp học, lưu trữ danh sách và thời điểm sinh viên tham gia lớp.")
    rows_thanh_vien_lop = [
        ["id", "BIGINT", "Khóa chính bản ghi thành viên lớp học, tự động tăng", "PK"],
        ["lop_hoc_id", "BIGINT", "Khóa ngoại tham chiếu đến lớp học tham gia (lop_hoc.id)", "FK"],
        ["sinh_vien_id", "BIGINT", "Khóa ngoại tham chiếu đến tài khoản sinh viên (nguoi_dung.id)", "FK"],
        ["ngay_tham_gia", "DATETIME", "Thời điểm sinh viên chính thức gia nhập vào danh sách lớp", ""]
    ]
    add_db_table_standard(rows_thanh_vien_lop, "Bảng 3.28 Mô tả dữ liệu bảng thanh_vien_lop")

    # 3.3.2.4 Bảng sinh_vien_giao_vien
    add_h4("3.3.2.4 Bảng dữ liệu quan hệ sinh viên - giảng viên (sinh_vien_giao_vien)")
    add_body_p("Bảng `sinh_vien_giao_vien` lưu trữ mối quan hệ sư phạm trực tiếp giữa giảng viên và từng sinh viên cụ thể, phục vụ việc giảng viên ghi chú, theo dõi riêng tiến độ học tập và năng lực cá nhân.")
    rows_sinh_vien_giao_vien = [
        ["id", "BIGINT", "Khóa chính bản ghi liên kết sinh viên - giảng viên, tự động tăng", "PK"],
        ["ghi_chu", "VARCHAR(255)", "Ghi chú chuyên môn của giảng viên về tình hình học tập của sinh viên", ""],
        ["ngay_tao", "DATETIME(6)", "Thời điểm ghi nhận mối liên kết sư phạm giữa giảng viên và sinh viên", ""],
        ["giao_vien_id", "BIGINT", "Khóa ngoại tham chiếu đến tài khoản giảng viên phụ trách (nguoi_dung.id)", "FK"],
        ["sinh_vien_id", "BIGINT", "Khóa ngoại tham chiếu đến tài khoản sinh viên được theo dõi (nguoi_dung.id)", "FK"]
    ]
    add_db_table_standard(rows_sinh_vien_giao_vien, "Bảng 3.29 Mô tả dữ liệu bảng sinh_vien_giao_vien")

    # 3.3.2.5 Bảng bai_tap
    add_h4("3.3.2.5 Bảng dữ liệu bài tập (bai_tap)")
    add_body_p("Bảng `bai_tap` quản lý các đề bài tập, nhiệm vụ học tập do giảng viên tạo ra trong từng lớp học, bao gồm nội dung đề bài, hạn chót nộp bài, thang điểm tối đa và tài liệu đính kèm.")
    rows_bai_tap = [
        ["id", "BIGINT", "Khóa chính bài tập, tự động tăng", "PK"],
        ["lop_hoc_id", "BIGINT", "Khóa ngoại tham chiếu đến lớp học được giao bài tập (lop_hoc.id)", "FK"],
        ["tieu_de", "VARCHAR(255)", "Tiêu đề nhiệm vụ hoặc bài tập cần thực hiện", ""],
        ["noi_dung", "LONGTEXT", "Nội dung yêu cầu bài tập chi tiết, cấu trúc đề bài và rubric đánh giá", ""],
        ["han_nop", "DATETIME", "Thời hạn chót tiếp nhận bài nộp của sinh viên", ""],
        ["diem_toi_da", "DOUBLE", "Thang điểm tối đa của bài tập (mặc định chuẩn 10.0 điểm)", ""],
        ["tep_dinh_kem", "VARCHAR(255)", "Đường dẫn tệp tài liệu, đề bài hoặc tập tin hướng dẫn đính kèm", ""],
        ["ngay_tao", "DATETIME", "Thời điểm giảng viên đăng tải bài tập lên hệ thống", ""],
        ["ngay_cap_nhat", "DATETIME", "Thời điểm cập nhật nội dung bài tập gần nhất", ""]
    ]
    add_db_table_standard(rows_bai_tap, "Bảng 3.30 Mô tả dữ liệu bảng bai_tap")

    # 3.3.2.6 Bảng bai_nop
    add_h4("3.3.2.6 Bảng dữ liệu bài nộp (bai_nop)")
    add_body_p("Bảng `bai_nop` lưu trữ thông tin các bài làm nộp về từ sinh viên cho từng bài tập, ghi nhận nội dung văn bản, tệp đính kèm nộp bài, thời điểm nộp và trạng thái nộp bài.")
    rows_bai_nop = [
        ["id", "BIGINT", "Khóa chính bản ghi nộp bài, tự động tăng", "PK"],
        ["bai_tap_id", "BIGINT", "Khóa ngoại tham chiếu đến bài tập tương ứng (bai_tap.id)", "FK"],
        ["sinh_vien_id", "BIGINT", "Khóa ngoại tham chiếu đến tài khoản sinh viên nộp bài (nguoi_dung.id)", "FK"],
        ["noi_dung", "LONGTEXT", "Nội dung bài làm trực tiếp bằng văn bản hoặc mã nguồn của sinh viên", ""],
        ["tep_nop", "VARCHAR(255)", "Đường dẫn tệp bài tập sinh viên tải lên hệ thống (PDF, ZIP, DOCX...)", ""],
        ["trang_thai", "ENUM(...)", "Trạng thái bài nộp: 'DA_NOP', 'NOP_MUON', 'DA_CHAM'", ""],
        ["ngay_nop", "DATETIME", "Thời điểm sinh viên xác nhận nộp bài vào hệ thống", ""]
    ]
    add_db_table_standard(rows_bai_nop, "Bảng 3.31 Mô tả dữ liệu bảng bai_nop")

    # 3.3.2.7 Bảng cham_diem
    add_h4("3.3.2.7 Bảng dữ liệu chấm điểm (cham_diem)")
    add_body_p("Bảng `cham_diem` lưu trữ kết quả đánh giá chính thức của bài nộp sau khi giảng viên xem xét, bao gồm điểm số, nhận xét sư phạm, chi tiết tiêu chí Rubric, phân tích năng lực và kế hoạch học tập cá nhân hóa do AI gợi ý.")
    rows_cham_diem = [
        ["id", "BIGINT", "Khóa chính bản ghi kết quả chấm điểm, tự động tăng", "PK"],
        ["bai_nop_id", "BIGINT", "Khóa ngoại tham chiếu duy nhất đến bài nộp tương ứng (bai_nop.id)", "FK, UK"],
        ["giao_vien_id", "BIGINT", "Khóa ngoại tham chiếu đến giảng viên thực hiện chấm điểm (nguoi_dung.id)", "FK"],
        ["diem_so", "DOUBLE", "Điểm số chính thức sau khi giảng viên ký duyệt (thang điểm 10.0)", ""],
        ["nhan_xet", "TEXT", "Lời nhận xét sư phạm tổng thể của giảng viên dành cho bài làm", ""],
        ["ngay_cham", "DATETIME", "Thời điểm hoàn tất và công bố kết quả chấm điểm cho sinh viên", ""],
        ["chi_tiet_tieu_chi", "TEXT", "Chi tiết phân rã điểm số và nhận xét theo từng tiêu chí trong Rubric", ""],
        ["danh_gia_nang_luc", "TEXT", "Phân tích thế mạnh và lỗ hổng kiến thức do AI hỗ trợ tổng hợp", ""],
        ["ke_hoach_hoc_tap", "LONGTEXT", "Lộ trình ôn tập và bài tập bổ trợ cá nhân hóa do AI khuyến nghị", ""]
    ]
    add_db_table_standard(rows_cham_diem, "Bảng 3.32 Mô tả dữ liệu bảng cham_diem")

    # 3.3.2.8 Bảng tien_do
    add_h4("3.3.2.8 Bảng dữ liệu tiến độ học tập (tien_do)")
    add_body_p("Bảng `tien_do` lưu trữ các chỉ số tổng hợp theo thời gian thực về quá trình học tập của từng sinh viên trong mỗi lớp học, hỗ trợ giảng viên phát hiện kịp thời sinh viên có nguy cơ học lực yếu.")
    rows_tien_do = [
        ["id", "BIGINT", "Khóa chính bản ghi tiến độ học tập, tự động tăng", "PK"],
        ["sinh_vien_id", "BIGINT", "Khóa ngoại tham chiếu đến tài khoản sinh viên (nguoi_dung.id)", "FK"],
        ["lop_hoc_id", "BIGINT", "Khóa ngoại tham chiếu đến lớp học được theo dõi (lop_hoc.id)", "FK"],
        ["tong_bai_tap", "INT", "Tổng số lượng bài tập hiện có được giao trong lớp học", ""],
        ["so_bai_da_nop", "INT", "Số lượng bài tập mà sinh viên đã nộp lên hệ thống", ""],
        ["so_bai_da_cham", "INT", "Số lượng bài tập của sinh viên đã được chấm điểm hoàn tất", ""],
        ["diem_trung_binh", "DOUBLE", "Điểm trung bình tích lũy hiện tại của sinh viên trong môn học", ""],
        ["phan_tram_hoan_thanh", "DOUBLE", "Tỷ lệ hoàn thành khối lượng bài tập của sinh viên (%)", ""],
        ["ngay_cap_nhat", "DATETIME", "Thời điểm hệ thống tự động tính toán lại chỉ số tiến độ gần nhất", ""]
    ]
    add_db_table_standard(rows_tien_do, "Bảng 3.33 Mô tả dữ liệu bảng tien_do")

    # 3.3.2.9 Bảng thong_bao
    add_h4("3.3.2.9 Bảng dữ liệu thông báo hệ thống (thong_bao)")
    add_body_p("Bảng `thong_bao` lưu trữ toàn bộ các thông báo sự kiện tự động gửi đến người dùng (bài tập mới được giao, bài tập có điểm, thông báo nhắc nhở hạn nộp hoặc thông báo từ quản trị viên).")
    rows_thong_bao = [
        ["id", "BIGINT", "Khóa chính bản ghi thông báo, tự động tăng", "PK"],
        ["nguoi_nhan_id", "BIGINT", "Khóa ngoại tham chiếu đến người dùng nhận thông báo (nguoi_dung.id)", "FK"],
        ["tieu_de", "VARCHAR(255)", "Tiêu đề ngắn gọn của thông báo gửi tới người dùng", ""],
        ["noi_dung", "TEXT", "Nội dung chi tiết thông báo về sự kiện bài tập, điểm số hoặc lịch học", ""],
        ["loai_thong_bao", "VARCHAR(50)", "Phân loại thông báo: 'BAI_TAP_MOI', 'DIEM_SO', 'NHAC_NHO', 'HE_THONG'", ""],
        ["lien_ket", "VARCHAR(255)", "Đường dẫn URL nội bộ điều hướng trực tiếp khi nhấn vào thông báo", ""],
        ["da_doc", "TINYINT(1)", "Trạng thái đã xem của thông báo (0: Chưa đọc, 1: Đã đọc)", ""],
        ["ngay_tao", "DATETIME", "Thời điểm hệ thống khởi tạo và phát hành thông báo", ""]
    ]
    add_db_table_standard(rows_thong_bao, "Bảng 3.34 Mô tả dữ liệu bảng thong_bao")

    # 3.3.2.10 Bảng lich_su_ai
    add_h4("3.3.2.10 Bảng dữ liệu lịch sử tương tác AI (lich_su_ai)")
    add_body_p("Bảng `lich_su_ai` lưu vết toàn bộ các phiên hội thoại và tương tác giữa người dùng với các dịch vụ AI thông minh (AI Tutor giải đáp thắc mắc, AI Semantic Grading gợi ý chấm điểm, AI Study Plan tạo kế hoạch học tập cá nhân hóa).")
    rows_lich_su_ai = [
        ["id", "BIGINT", "Khóa chính bản ghi nhật ký tương tác AI, tự động tăng", "PK"],
        ["nguoi_dung_id", "BIGINT", "Khóa ngoại tham chiếu đến người dùng tương tác với AI (nguoi_dung.id)", "FK"],
        ["cau_hoi", "LONGTEXT", "Nội dung câu hỏi hoặc yêu cầu (Prompt) gửi tới mô hình AI", ""],
        ["cau_tra_loi", "LONGTEXT", "Phản hồi hoàn chỉnh nhận được từ mô hình trí tuệ nhân tạo (AI Response)", ""],
        ["ngay_tao", "DATETIME", "Thời điểm bản ghi nhật ký tương tác AI được lưu trữ", ""],
        ["cau_hoi_dau_vao", "TEXT", "Ngữ cảnh hoặc dữ liệu đầu vào gốc trước khi đóng gói prompt hoàn chỉnh", ""],
        ["chuc_nang", "VARCHAR(50)", "Tính năng AI: 'AI_TUTOR', 'AI_GRADING', 'AI_STUDY_PLAN', 'AI_ANALYTICS'", ""],
        ["ket_qua_ai", "TEXT", "Kết quả phân tích trích xuất dạng JSON hoặc siêu dữ liệu xử lý phụ", ""]
    ]
    add_db_table_standard(rows_lich_su_ai, "Bảng 3.35 Mô tả dữ liệu bảng lich_su_ai")

    # ================= 3.4 THIẾT KẾ GIAO DIỆN VÀ TRẢI NGHIỆM NGƯỜI DÙNG =================
    add_h2("3.4 Thiết kế giao diện và trải nghiệm người dùng (UI/UX Design)")
    add_body_p("Giao diện người dùng của hệ thống Smart LMS được thiết kế theo trường phái hiện đại (Modern Clean & Functional UI), hướng tới đối tượng người dùng chính là Giảng viên và Sinh viên. Thiết kế chú trọng tối đa vào tính tập trung trong học tập, giảm thiểu sự xao nhãng thị giác và tối ưu hóa tốc độ tương tác trên nền tảng Web.")

    # 3.4.1 HỆ THỐNG DESIGN SYSTEM
    add_h3("3.4.1 Bảng màu quy chuẩn và hệ thống Design System")
    add_body_p("Hệ thống áp dụng bảng màu quy chuẩn nhất quán lấy cảm hứng từ các nền tảng giáo dục hàng đầu, phối hợp hài hòa giữa gam màu xanh công nghệ (Royal Blue) và màu vàng thông minh của AI:")
    add_figure("hinh_3_10_design_system_colors.png", "Hình 3.23: Bảng quy chuẩn màu sắc và hệ thống thành phần UI Design System", width_inch=6.2)

    # Bảng 3.36: Bảng mã màu UI
    headers_3_36 = ["Tên màu quy chuẩn", "Mã HEX", "Giá trị RGB", "Mục đích sử dụng chính trong giao diện"]
    widths_3_36 = [Cm(3.5), Cm(2.8), Cm(3.2), Cm(6.7)]
    rows_3_36 = [
        ["Brand Primary", "#2563eb", "rgb(37, 99, 235)", "Màu thương hiệu chính, nút hành động chính, viền active"],
        ["Brand Light", "#eff6ff", "rgb(239, 246, 255)", "Nền thẻ lớp học, hover menu điều hướng, badge thông tin"],
        ["Success Emerald", "#16a34a", "rgb(22, 163, 74)", "Badge 'Đã nộp', 'Đã duyệt', điểm số đạt yêu cầu (>=6.0)"],
        ["AI Feature Amber", "#f59e0b", "rgb(245, 158, 11)", "Nút kích hoạt AI Semantic Grading, Trợ lý ảo AI Tutor"],
        ["Danger Rose", "#e11d48", "rgb(225, 29, 72)", "Badge 'Quá hạn', Cảnh báo nguy cơ trượt môn (<6.0 điểm)"],
        ["Neutral Background", "#f8fafc", "rgb(248, 250, 252)", "Màu nền ứng dụng (Slate 50), giúp giảm mỏi mắt khi học lâu"],
        ["Text Heading", "#0f172a", "rgb(15, 23, 42)", "Màu chữ tiêu đề chính (Slate 900), độ tương phản cao"],
        ["Text Muted", "#64748b", "rgb(100, 116, 139)", "Màu chữ ngày tháng, số lượng sinh viên, mô tả phụ trợ"]
    ]
    add_table_custom(headers_3_36, rows_3_36, widths_3_36, "Bảng 3.36: Bảng thông số mã màu UI Design System hệ thống Smart LMS")

    # 3.4.2 NGUYÊN TẮC THIẾT KẾ TRẢI NGHIỆM NGƯỜI DÙNG (UX)
    add_h3("3.4.2 Nguyên tắc thiết kế trải nghiệm người dùng (UX) và tính tương thích đa nền tảng")
    add_body_p("Trải nghiệm người dùng (UX) là yếu tố sống còn quyết định mức độ đón nhận của Giảng viên và Sinh viên khi ứng dụng phần mềm vào môi trường giảng dạy thực tế. Hệ thống tuân thủ 4 nguyên tắc thiết kế then chốt:")
    add_bullet_p("Tối ưu hóa luồng thao tác (Rule of Least Clicks): ", "Mọi tác vụ nghiệp vụ quan trọng đều được tối giản hóa số lần nhấp chuột. Giảng viên có thể giao bài tập cho 3 lớp học cùng lúc chỉ trong một màn hình form thay vì phải lặp lại 3 lần. Sinh viên chỉ cần kéo thả tệp vào vùng Dropzone là hệ thống tự động tải lên và hiển thị trạng thái hoàn thành ngay lập tức.")
    add_bullet_p("Nguyên tắc minh bạch và quyền làm chủ trong AI (Human-in-the-loop): ", "Giao diện hiển thị kết quả từ AI Semantic Grading được thiết kế minh bạch tuyệt đối. Điểm số và nhận xét do Gemini đề xuất được hiển thị dưới dạng 'bản nháp gợi ý' (Suggested Draft), các ô điểm số và nhận xét vẫn ở chế độ có thể chỉnh sửa tự do. Giảng viên luôn là người kiểm soát tối cao và ký duyệt kết quả điểm số trước khi hệ thống chính thức ghi nhận vào học bạ điện tử.")
    add_bullet_p("Thiết kế đáp ứng đa nền tảng (Responsive Web Design): ", "Giao diện hệ thống được xây dựng theo triết lý Mobile-First, tự động thích ứng mượt mà trên 3 dải độ phân giải tiêu chuẩn: Máy tính để bàn (Desktop >= 1024px) với layout đa cột hiển thị toàn diện các bảng phân tích dữ liệu; Máy tính bảng (Tablet 768px - 1023px) với menu điều hướng thu gọn; và Điện thoại thông minh (Mobile < 768px) với ngăn kéo Sidebar dạng Drawer vuốt chạm linh hoạt, giúp sinh viên có thể kiểm tra bài tập và hỏi đáp AI Tutor tiện lợi mọi lúc mọi nơi.")
    add_bullet_p("Phản hồi trạng thái tức thời (Instant Feedback & Micro-interactions): ", "Khi người dùng thực hiện các thao tác gửi yêu cầu mạng, hệ thống cung cấp các hiệu ứng Skeleton Loading và thanh tiến trình trực quan, loại bỏ cảm giác chờ đợi mơ hồ. Các thông báo thành công hoặc cảnh báo lỗi được truyền tải qua các thông báo Toast góc phải màn hình với thời gian tự đóng thông minh sau 3 giây.")

    add_body_p("Tổng kết Chương 3: Toàn bộ quá trình phân tích và thiết kế từ đặc tả yêu cầu SRS, mô hình hóa UML, thiết kế CSDL quan hệ 3NF cho đến hệ thống Design System đã tạo nên một bản thiết kế hoàn chỉnh, đồng bộ và có độ chính xác 100% so với mã nguồn thực tế của dự án. Đây là tiền đề kỹ thuật vững chắc để bước vào Chương 4: Hiện thực hóa và kiểm thử hệ thống.")

    try:
        doc.save(output_path)
        print("Successfully built completely detailed Chapter 3 document at:", output_path)
    except PermissionError:
        alt_path = output_path.replace(".docx", "_BAN_MOI.docx")
        doc.save(alt_path)
        print("File is currently open/locked in Word. Successfully saved to alternate path:", alt_path)

if __name__ == "__main__":
    out_file = r"C:\Users\DELL\OneDrive\Máy tính\DATN\quanlyhoctap\CHUONG_3_PHAN_TICH_VA_THIET_KE_HE_THONG.docx"
    build_full_chapter_3(out_file)
