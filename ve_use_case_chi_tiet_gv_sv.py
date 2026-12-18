# -*- coding: utf-8 -*-
import os
import math
from PIL import Image, ImageDraw, ImageFont

f_times = r"C:\Windows\Fonts\times.ttf"
f_times_bd = r"C:\Windows\Fonts\timesbd.ttf"
f_times_it = r"C:\Windows\Fonts\timesi.ttf"

font_sys_title = ImageFont.truetype(f_times_bd, 16)
font_actor_name = ImageFont.truetype(f_times_bd, 14)
font_actor_tag = ImageFont.truetype(f_times_it, 11)
font_uc = ImageFont.truetype(f_times, 12)
font_uc_bd = ImageFont.truetype(f_times_bd, 12)
font_ext_tag = ImageFont.truetype(f_times_it, 11)
font_ext_name = ImageFont.truetype(f_times_bd, 13)
font_rel = ImageFont.truetype(f_times_it, 11)
font_group_hdr = ImageFont.truetype(f_times_bd, 13)

def draw_centered_text(draw, xy, text, font, fill=(0, 0, 0), line_spacing=3):
    cx, cy = xy
    lines = str(text).split('\n')
    line_heights = []
    line_widths = []
    for line in lines:
        bbox = draw.textbbox((0, 0), line, font=font)
        line_widths.append(bbox[2] - bbox[0])
        line_heights.append(bbox[3] - bbox[1])
    total_h = sum(line_heights) + line_spacing * (len(lines) - 1)
    curr_y = cy - total_h / 2
    for i, line in enumerate(lines):
        draw.text((cx - line_widths[i] / 2, curr_y), line, fill=fill, font=font)
        curr_y += line_heights[i] + line_spacing

def draw_stick_man(draw, cx, cy, name, role):
    r = 18
    draw.ellipse((cx - r, cy - 45 - r, cx + r, cy - 45 + r), outline=(0, 0, 0), width=2, fill=(255, 255, 255))
    draw.line([(cx, cy - 27), (cx, cy + 22)], fill=(0, 0, 0), width=2)
    draw.line([(cx - 26, cy - 8), (cx + 26, cy - 8)], fill=(0, 0, 0), width=2)
    draw.line([(cx, cy + 22), (cx - 20, cy + 58)], fill=(0, 0, 0), width=2)
    draw.line([(cx, cy + 22), (cx + 20, cy + 58)], fill=(0, 0, 0), width=2)
    draw_centered_text(draw, (cx, cy + 78), name, font=font_actor_name, fill=(0, 0, 0))
    draw_centered_text(draw, (cx, cy + 96), f"«{role}»", font=font_actor_tag, fill=(60, 60, 60))

def draw_external_actor(draw, cx, cy, name, role="external actor"):
    w, h = 180, 52
    draw.rectangle((cx - w//2, cy - h//2, cx + w//2, cy + h//2), outline=(0, 0, 0), width=2, fill=(255, 255, 255))
    draw_centered_text(draw, (cx, cy - 10), f"«{role}»", font=font_ext_tag, fill=(60, 60, 60))
    draw_centered_text(draw, (cx, cy + 10), name, font=font_ext_name, fill=(0, 0, 0))
    return (cx - w//2, cy)

def draw_uc_ellipse(draw, cx, cy, text, rx=115, ry=22, bold=False):
    draw.ellipse((cx - rx, cy - ry, cx + rx, cy + ry), outline=(0, 0, 0), width=1, fill=(255, 255, 255))
    draw_centered_text(draw, (cx, cy), text, font=font_uc_bd if bold else font_uc, fill=(0, 0, 0))
    return {
        'cx': cx, 'cy': cy, 'rx': rx, 'ry': ry,
        'left': (cx - rx, cy), 'right': (cx + rx, cy),
        'top': (cx, cy - ry), 'bottom': (cx, cy + ry)
    }

def draw_arrow(draw, start, end, color=(0, 0, 0), width=1, arrow_size=8):
    x0, y0 = start
    x1, y1 = end
    draw.line([(x0, y0), (x1, y1)], fill=color, width=width)
    angle = math.atan2(y1 - y0, x1 - x0)
    p1 = (x1 - arrow_size * math.cos(angle - math.pi / 7), y1 - arrow_size * math.sin(angle - math.pi / 7))
    p2 = (x1 - arrow_size * math.cos(angle + math.pi / 7), y1 - arrow_size * math.sin(angle + math.pi / 7))
    draw.line([(x1, y1), p1], fill=color, width=width)
    draw.line([(x1, y1), p2], fill=color, width=width)

def draw_dashed_arrow(draw, start, end, label=None, color=(0, 0, 0), width=1, arrow_size=8):
    x0, y0 = start
    x1, y1 = end
    dist = math.hypot(x1 - x0, y1 - y0)
    if dist < 1:
        return
    dots = max(2, int(dist / 6))
    for i in range(dots):
        if i % 2 == 0:
            s = (x0 + (x1 - x0) * (i / dots), y0 + (y1 - y0) * (i / dots))
            e = (x0 + (x1 - x0) * ((i + 1) / dots), y0 + (y1 - y0) * ((i + 1) / dots))
            draw.line([s, e], fill=color, width=width)
    
    angle = math.atan2(y1 - y0, x1 - x0)
    p1 = (x1 - arrow_size * math.cos(angle - math.pi / 7), y1 - arrow_size * math.sin(angle - math.pi / 7))
    p2 = (x1 - arrow_size * math.cos(angle + math.pi / 7), y1 - arrow_size * math.sin(angle + math.pi / 7))
    draw.line([(x1, y1), p1], fill=color, width=width)
    draw.line([(x1, y1), p2], fill=color, width=width)

    if label:
        mid_x = (x0 + x1) / 2
        mid_y = (y0 + y1) / 2 - 9
        bbox = draw.textbbox((0, 0), label, font=font_rel)
        bw = bbox[2] - bbox[0] + 6
        bh = bbox[3] - bbox[1] + 2
        draw.rectangle((mid_x - bw/2, mid_y - bh/2, mid_x + bw/2, mid_y + bh/2), fill=(255, 255, 255))
        draw_centered_text(draw, (mid_x, mid_y), label, font=font_rel, fill=color)

# 1. BIỂU ĐỒ CHI TIẾT PHÂN HỆ GIẢNG VIÊN (TEACHER PORTAL)
def build_teacher_detailed_use_case(out_path):
    W, H = 1680, 1050
    img = Image.new("RGB", (W, H), (255, 255, 255))
    draw = ImageDraw.Draw(img)

    box_x1, box_y1 = 230, 40
    box_x2, box_y2 = 1380, 1010

    # System boundary box
    draw.rectangle((box_x1, box_y1, box_x2, box_y2), outline=(0, 0, 0), width=2, fill=(255, 255, 255))

    # Header Tab
    tab_w, tab_h = 440, 36
    draw.rectangle((box_x1, box_y1, box_x1 + tab_w, box_y1 + tab_h), outline=(0, 0, 0), width=2, fill=(222, 230, 242))
    draw.text((box_x1 + 16, box_y1 + 9), "Phân hệ Giảng dạy (Teacher Portal)", font=font_sys_title, fill=(0, 0, 0))

    # Actor: Giảng viên (Center Left)
    actor_x = 110
    draw_stick_man(draw, actor_x, 500, "Giảng viên", "ROLE_GIAO_VIEN")
    a_gv = (actor_x + 30, 500)

    # External Actors
    ext_x = 1530
    ext_gemini = draw_external_actor(draw, ext_x, 710, "Google Gemini AI", "external actor")
    ext_storage = draw_external_actor(draw, ext_x, 520, "Dịch vụ Tệp (File Storage)", "external actor")

    col1_x = 450
    col2_x = 810
    col3_x = 1160

    # Group 1: Quản lý lớp học & Thành viên
    uc_taolop = draw_uc_ellipse(draw, col1_x, 110, "Tạo lớp học & Cấp mã mời", rx=120, ry=22)
    uc_sualop = draw_uc_ellipse(draw, col2_x, 110, "Chỉnh sửa thông tin & ảnh bìa", rx=125, ry=22)
    
    uc_duyetsv = draw_uc_ellipse(draw, col1_x, 185, "Phê duyệt sinh viên vào lớp", rx=120, ry=22)
    uc_xoasv = draw_uc_ellipse(draw, col2_x, 185, "Quản lý / Xóa SV khỏi lớp", rx=120, ry=22)

    draw_arrow(draw, a_gv, uc_taolop['left'])
    draw_arrow(draw, a_gv, uc_duyetsv['left'])
    draw_dashed_arrow(draw, uc_taolop['right'], uc_sualop['left'], label="«extend»")
    draw_dashed_arrow(draw, uc_duyetsv['right'], uc_xoasv['left'], label="«extend»")

    # Group 2: Quản lý & Giao bài tập
    uc_giaobai = draw_uc_ellipse(draw, col1_x, 280, "Giao bài tập Markdown", rx=120, ry=22)
    uc_tep_giao = draw_uc_ellipse(draw, col2_x, 280, "Đính kèm tệp đề bài / rubric", rx=120, ry=22)
    uc_multi_class = draw_uc_ellipse(draw, col3_x, 280, "Chọn áp dụng nhiều lớp", rx=120, ry=22)

    uc_deadline = draw_uc_ellipse(draw, col1_x, 360, "Cấu hình Hạn nộp & Thang điểm", rx=130, ry=22)
    uc_suabai = draw_uc_ellipse(draw, col2_x, 360, "Chỉnh sửa / Xóa bài tập đã giao", rx=125, ry=22)

    draw_arrow(draw, a_gv, uc_giaobai['left'])
    draw_arrow(draw, a_gv, uc_deadline['left'])
    draw_dashed_arrow(draw, uc_giaobai['right'], uc_tep_giao['left'], label="«include»")
    draw_dashed_arrow(draw, uc_tep_giao['right'], uc_multi_class['left'], label="«include»")
    draw_dashed_arrow(draw, uc_deadline['right'], uc_suabai['left'], label="«extend»")
    draw_arrow(draw, uc_tep_giao['right'], (ext_storage[0], 280))

    # Group 3: Quản lý bài nộp & Bóc tách tệp
    uc_xem_nop = draw_uc_ellipse(draw, col1_x, 460, "Xem danh sách bài nộp của lớp", rx=130, ry=22)
    uc_boctach = draw_uc_ellipse(draw, col2_x, 460, "Bóc tách tệp nộp (.zip, code)", rx=125, ry=22)
    uc_tree_code = draw_uc_ellipse(draw, col3_x, 460, "Hiển thị cây thư mục mã nguồn", rx=125, ry=22)

    draw_arrow(draw, a_gv, uc_xem_nop['left'])
    draw_dashed_arrow(draw, uc_xem_nop['right'], uc_boctach['left'], label="«include»")
    draw_dashed_arrow(draw, uc_boctach['right'], uc_tree_code['left'], label="«include»")
    draw_arrow(draw, uc_boctach['right'], ext_storage)

    # Group 4: Chấm điểm & AI Semantic Grading
    uc_chamdiem = draw_uc_ellipse(draw, col1_x, 570, "Chấm điểm bài nộp thủ công", rx=125, ry=22)
    uc_aigrading = draw_uc_ellipse(draw, col2_x, 570, "AI Semantic Grading (Gợi ý điểm)", rx=135, ry=24)
    uc_loi_code = draw_uc_ellipse(draw, col3_x, 570, "Phân tích lỗi sai & lỗ hổng code", rx=130, ry=22)

    uc_congbo = draw_uc_ellipse(draw, col1_x, 670, "Công bố điểm số chính thức", rx=125, ry=22)
    uc_thongbao_sv = draw_uc_ellipse(draw, col2_x, 670, "Gửi thông báo kết quả cho SV", rx=125, ry=22)

    draw_arrow(draw, a_gv, uc_chamdiem['left'])
    draw_arrow(draw, a_gv, uc_congbo['left'])
    draw_dashed_arrow(draw, uc_aigrading['left'], uc_chamdiem['right'], label="«extend»")
    draw_dashed_arrow(draw, uc_aigrading['right'], uc_loi_code['left'], label="«include»")
    draw_dashed_arrow(draw, uc_congbo['right'], uc_thongbao_sv['left'], label="«include»")
    draw_arrow(draw, uc_aigrading['right'], (ext_gemini[0], 570))

    # Group 5: Thống kê & Báo cáo
    uc_thongke = draw_uc_ellipse(draw, col1_x, 770, "Xem biểu đồ phổ điểm lớp học", rx=125, ry=22)
    uc_export = draw_uc_ellipse(draw, col2_x, 770, "Xuất bảng điểm tổng kết (Excel)", rx=125, ry=22)

    draw_arrow(draw, a_gv, uc_thongke['left'])
    draw_dashed_arrow(draw, uc_thongke['right'], uc_export['left'], label="«extend»")

    img.save(out_path, quality=95)
    print("Built detailed Teacher diagram at:", out_path)

# 2. BIỂU ĐỒ CHI TIẾT PHÂN HỆ SINH VIÊN (STUDENT PORTAL)
def build_student_detailed_use_case(out_path):
    W, H = 1680, 1050
    img = Image.new("RGB", (W, H), (255, 255, 255))
    draw = ImageDraw.Draw(img)

    box_x1, box_y1 = 230, 40
    box_x2, box_y2 = 1380, 1010

    # System boundary box
    draw.rectangle((box_x1, box_y1, box_x2, box_y2), outline=(0, 0, 0), width=2, fill=(255, 255, 255))

    # Header Tab
    tab_w, tab_h = 440, 36
    draw.rectangle((box_x1, box_y1, box_x1 + tab_w, box_y1 + tab_h), outline=(0, 0, 0), width=2, fill=(222, 230, 242))
    draw.text((box_x1 + 16, box_y1 + 9), "Phân hệ Học tập (Student Portal)", font=font_sys_title, fill=(0, 0, 0))

    # Actor: Sinh viên (Center Left)
    actor_x = 110
    draw_stick_man(draw, actor_x, 500, "Sinh viên", "ROLE_SINH_VIEN")
    a_sv = (actor_x + 30, 500)

    # External Actors
    ext_x = 1530
    ext_gemini = draw_external_actor(draw, ext_x, 780, "Google Gemini AI", "external actor")
    ext_storage = draw_external_actor(draw, ext_x, 480, "Dịch vụ Tệp (File Storage)", "external actor")

    col1_x = 450
    col2_x = 810
    col3_x = 1160

    # Group 1: Tham gia & Quản lý lớp học
    uc_vaolop = draw_uc_ellipse(draw, col1_x, 110, "Tham gia lớp học bằng mã mời", rx=125, ry=22)
    uc_dslop = draw_uc_ellipse(draw, col2_x, 110, "Xem danh sách lớp học cá nhân", rx=125, ry=22)
    uc_roilop = draw_uc_ellipse(draw, col3_x, 110, "Rời khỏi lớp học", rx=95, ry=22)

    draw_arrow(draw, a_sv, uc_vaolop['left'])
    draw_dashed_arrow(draw, uc_vaolop['right'], uc_dslop['left'], label="«include»")
    draw_dashed_arrow(draw, uc_dslop['right'], uc_roilop['left'], label="«extend»")

    # Group 2: Dashboard Lộ trình & Cảnh báo nguy cơ
    uc_dash = draw_uc_ellipse(draw, col1_x, 220, "Xem Dashboard lộ trình học tập", rx=130, ry=22)
    uc_tracker = draw_uc_ellipse(draw, col2_x, 220, "Theo dõi Deadline & Nhiệm vụ", rx=125, ry=22)
    uc_canhbao = draw_uc_ellipse(draw, col3_x, 220, "Cảnh báo nguy cơ trượt (< 6.0)", rx=130, ry=24)

    draw_arrow(draw, a_sv, uc_dash['left'])
    draw_dashed_arrow(draw, uc_dash['right'], uc_tracker['left'], label="«include»")
    draw_dashed_arrow(draw, uc_tracker['right'], uc_canhbao['left'], label="«extend»")

    # Group 3: Xem bài tập & Nộp bài trực tuyến
    uc_xem_bt = draw_uc_ellipse(draw, col1_x, 340, "Xem yêu cầu bài tập & tải tệp đề", rx=130, ry=22)
    uc_nopbai = draw_uc_ellipse(draw, col1_x, 430, "Nộp bài tập trực tuyến", rx=115, ry=22)
    uc_upload = draw_uc_ellipse(draw, col2_x, 430, "Kéo thả tải tệp (.zip, code)", rx=120, ry=22)
    uc_ls_nop = draw_uc_ellipse(draw, col3_x, 430, "Xem lịch sử nộp & trạng thái", rx=125, ry=22)

    draw_arrow(draw, a_sv, uc_xem_bt['left'])
    draw_arrow(draw, a_sv, uc_nopbai['left'])
    draw_dashed_arrow(draw, uc_nopbai['right'], uc_upload['left'], label="«include»")
    draw_dashed_arrow(draw, uc_upload['right'], uc_ls_nop['left'], label="«extend»")
    draw_arrow(draw, uc_upload['right'], ext_storage)

    # Group 4: Xem kết quả chấm điểm & Phản hồi AI
    uc_xemdiem = draw_uc_ellipse(draw, col1_x, 560, "Xem điểm số chính thức & nhận xét", rx=135, ry=22)
    uc_xemloi = draw_uc_ellipse(draw, col2_x, 560, "Xem phân tích lỗi sai từ AI", rx=125, ry=22)
    uc_kehoach = draw_uc_ellipse(draw, col3_x, 560, "Xem lộ trình cải thiện cá nhân", rx=125, ry=22)

    draw_arrow(draw, a_sv, uc_xemdiem['left'])
    draw_dashed_arrow(draw, uc_xemdiem['right'], uc_xemloi['left'], label="«include»")
    draw_dashed_arrow(draw, uc_xemloi['right'], uc_kehoach['left'], label="«extend»")

    # Group 5: Trợ lý Gia sư ảo AI Tutor 24/7
    uc_aitutor = draw_uc_ellipse(draw, col1_x, 720, "Trợ lý Gia sư ảo AI Tutor 24/7", rx=135, ry=24)
    uc_hoidap = draw_uc_ellipse(draw, col2_x, 700, "Hỏi đáp khái niệm & bài giảng", rx=125, ry=22)
    uc_review = draw_uc_ellipse(draw, col2_x, 770, "Review & Giải thích lỗi code", rx=125, ry=22)
    uc_ls_chat = draw_uc_ellipse(draw, col3_x, 735, "Lưu trữ lịch sử trao đổi AI", rx=120, ry=22)

    draw_arrow(draw, a_sv, uc_aitutor['left'])
    draw_dashed_arrow(draw, uc_aitutor['right'], uc_hoidap['left'], label="«include»")
    draw_dashed_arrow(draw, uc_aitutor['right'], uc_review['left'], label="«include»")
    draw_dashed_arrow(draw, uc_hoidap['right'], uc_ls_chat['left'], label="«include»")
    draw_arrow(draw, uc_hoidap['right'], (ext_gemini[0], 760))
    draw_arrow(draw, uc_review['right'], (ext_gemini[0], 780))

    img.save(out_path, quality=95)
    print("Built detailed Student diagram at:", out_path)

# 3. BIỂU ĐỒ HỢP NHẤT CHI TIẾT CẢ GIẢNG VIÊN VÀ SINH VIÊN (HÌNH 3.2 TRONG WORD)
def build_combined_detailed_use_case(out_path):
    W, H = 1680, 1260
    img = Image.new("RGB", (W, H), (255, 255, 255))
    draw = ImageDraw.Draw(img)

    box_x1, box_y1 = 230, 40
    box_x2, box_y2 = 1380, 1220

    draw.rectangle((box_x1, box_y1, box_x2, box_y2), outline=(0, 0, 0), width=2, fill=(255, 255, 255))

    tab_w, tab_h = 480, 36
    draw.rectangle((box_x1, box_y1, box_x1 + tab_w, box_y1 + tab_h), outline=(0, 0, 0), width=2, fill=(222, 230, 242))
    draw.text((box_x1 + 16, box_y1 + 9), "Phân hệ Giảng dạy & Học tập (Giảng viên & Sinh viên)", font=font_sys_title, fill=(0, 0, 0))

    # Actors
    actor_x = 110
    draw_stick_man(draw, actor_x, 320, "Giảng viên", "ROLE_GIAO_VIEN")
    a_gv = (actor_x + 30, 320)

    draw_stick_man(draw, actor_x, 880, "Sinh viên", "ROLE_SINH_VIEN")
    a_sv = (actor_x + 30, 880)

    # External Actors
    ext_x = 1530
    ext_gemini = draw_external_actor(draw, ext_x, 560, "Google Gemini AI", "external actor")
    ext_storage = draw_external_actor(draw, ext_x, 820, "Dịch vụ Tệp (File Storage)", "external actor")

    col1_x = 440
    col2_x = 800
    col3_x = 1160

    # Divider line between Teacher and Student
    draw.line([(box_x1 + 20, 620), (box_x2 - 20, 620)], fill=(200, 200, 200), width=1)
    draw.text((box_x1 + 30, 625), "[Phân hệ Học tập của Sinh viên]", font=font_group_hdr, fill=(100, 100, 100))
    draw.text((box_x1 + 30, 50), "[Phân hệ Giảng dạy của Giảng viên]", font=font_group_hdr, fill=(100, 100, 100))

    # ================= TEACHER SECTION (TOP HALF) =================
    uc_gv_lop = draw_uc_ellipse(draw, col1_x, 110, "Quản lý Lớp học & Cấp mã mời", rx=125, ry=22)
    uc_gv_duyet = draw_uc_ellipse(draw, col1_x, 180, "Phê duyệt sinh viên vào lớp", rx=120, ry=22)
    
    uc_gv_giao = draw_uc_ellipse(draw, col1_x, 260, "Giao bài tập Markdown", rx=120, ry=22)
    uc_gv_tep = draw_uc_ellipse(draw, col2_x, 260, "Đính kèm tệp đề bài", rx=110, ry=22)
    uc_gv_multi = draw_uc_ellipse(draw, col3_x, 260, "Áp dụng nhiều lớp", rx=105, ry=22)

    uc_gv_nop = draw_uc_ellipse(draw, col1_x, 350, "Tiếp nhận bài nộp của lớp", rx=120, ry=22)
    uc_gv_boc = draw_uc_ellipse(draw, col2_x, 350, "Giải nén .zip & Đọc code", rx=120, ry=22)

    uc_gv_cham = draw_uc_ellipse(draw, col1_x, 440, "Chấm điểm bài nộp thủ công", rx=125, ry=22)
    uc_gv_ai = draw_uc_ellipse(draw, col2_x, 440, "AI Semantic Grading", rx=125, ry=24)
    uc_gv_loi = draw_uc_ellipse(draw, col3_x, 440, "Phân tích lỗi sai chi tiết", rx=120, ry=22)

    uc_gv_tk = draw_uc_ellipse(draw, col1_x, 530, "Xem thống kê phổ điểm lớp", rx=125, ry=22)
    uc_gv_exp = draw_uc_ellipse(draw, col2_x, 530, "Xuất bảng điểm (Excel)", rx=115, ry=22)

    # Teacher connections
    draw_arrow(draw, a_gv, uc_gv_lop['left'])
    draw_arrow(draw, a_gv, uc_gv_duyet['left'])
    draw_arrow(draw, a_gv, uc_gv_giao['left'])
    draw_arrow(draw, a_gv, uc_gv_nop['left'])
    draw_arrow(draw, a_gv, uc_gv_cham['left'])
    draw_arrow(draw, a_gv, uc_gv_tk['left'])

    draw_dashed_arrow(draw, uc_gv_giao['right'], uc_gv_tep['left'], label="«include»")
    draw_dashed_arrow(draw, uc_gv_tep['right'], uc_gv_multi['left'], label="«include»")
    draw_dashed_arrow(draw, uc_gv_nop['right'], uc_gv_boc['left'], label="«include»")
    draw_dashed_arrow(draw, uc_gv_ai['left'], uc_gv_cham['right'], label="«extend»")
    draw_dashed_arrow(draw, uc_gv_ai['right'], uc_gv_loi['left'], label="«include»")
    draw_dashed_arrow(draw, uc_gv_tk['right'], uc_gv_exp['left'], label="«extend»")

    draw_arrow(draw, uc_gv_tep['right'], (ext_storage[0], 260))
    draw_arrow(draw, uc_gv_boc['right'], (ext_storage[0], 350))
    draw_arrow(draw, uc_gv_ai['right'], (ext_gemini[0], 440))

    # ================= STUDENT SECTION (BOTTOM HALF) =================
    uc_sv_vao = draw_uc_ellipse(draw, col1_x, 690, "Tham gia lớp bằng mã mời", rx=120, ry=22)
    uc_sv_dslop = draw_uc_ellipse(draw, col2_x, 690, "Xem danh sách lớp cá nhân", rx=120, ry=22)

    uc_sv_dash = draw_uc_ellipse(draw, col1_x, 770, "Xem Dashboard lộ trình học tập", rx=130, ry=22)
    uc_sv_canhbao = draw_uc_ellipse(draw, col2_x, 770, "Cảnh báo nguy cơ trượt (< 6.0)", rx=130, ry=24)

    uc_sv_nop = draw_uc_ellipse(draw, col1_x, 860, "Nộp bài tập trực tuyến", rx=115, ry=22)
    uc_sv_up = draw_uc_ellipse(draw, col2_x, 860, "Tải tệp nộp (.zip, code)", rx=115, ry=22)
    uc_sv_ls = draw_uc_ellipse(draw, col3_x, 860, "Xem lịch sử nộp bài", rx=110, ry=22)

    uc_sv_diem = draw_uc_ellipse(draw, col1_x, 960, "Xem kết quả điểm & nhận xét", rx=130, ry=22)
    uc_sv_loi = draw_uc_ellipse(draw, col2_x, 960, "Xem gợi ý sửa lỗi từ AI", rx=120, ry=22)

    uc_sv_tutor = draw_uc_ellipse(draw, col1_x, 1070, "Trợ lý Gia sư ảo AI Tutor 24/7", rx=135, ry=24)
    uc_sv_hoi = draw_uc_ellipse(draw, col2_x, 1070, "Hỏi đáp kiến thức bài học", rx=125, ry=22)
    uc_sv_code = draw_uc_ellipse(draw, col3_x, 1070, "Review & giải thích lỗi code", rx=125, ry=22)

    # Student connections
    draw_arrow(draw, a_sv, uc_sv_vao['left'])
    draw_arrow(draw, a_sv, uc_sv_dash['left'])
    draw_arrow(draw, a_sv, uc_sv_nop['left'])
    draw_arrow(draw, a_sv, uc_sv_diem['left'])
    draw_arrow(draw, a_sv, uc_sv_tutor['left'])

    draw_dashed_arrow(draw, uc_sv_vao['right'], uc_sv_dslop['left'], label="«include»")
    draw_dashed_arrow(draw, uc_sv_dash['right'], uc_sv_canhbao['left'], label="«extend»")
    draw_dashed_arrow(draw, uc_sv_nop['right'], uc_sv_up['left'], label="«include»")
    draw_dashed_arrow(draw, uc_sv_up['right'], uc_sv_ls['left'], label="«extend»")
    draw_dashed_arrow(draw, uc_sv_diem['right'], uc_sv_loi['left'], label="«include»")
    draw_dashed_arrow(draw, uc_sv_tutor['right'], uc_sv_hoi['left'], label="«include»")
    draw_dashed_arrow(draw, uc_sv_hoi['right'], uc_sv_code['left'], label="«extend»")

    draw_arrow(draw, uc_sv_up['right'], ext_storage)
    draw_arrow(draw, uc_sv_hoi['right'], (ext_gemini[0], 660))
    draw_arrow(draw, uc_sv_code['right'], (ext_gemini[0], 700))

    img.save(out_path, quality=95)
    print("Built combined detailed diagram at:", out_path)

if __name__ == "__main__":
    out_dir = r"C:\Users\DELL\OneDrive\Máy tính\DATN\quanlyhoctap"
    build_teacher_detailed_use_case(os.path.join(out_dir, "bieu_do_use_case_chi_tiet_giang_vien.png"))
    build_student_detailed_use_case(os.path.join(out_dir, "bieu_do_use_case_chi_tiet_sinh_vien.png"))
    build_combined_detailed_use_case(os.path.join(out_dir, "hinh_3_2_use_case_chi_tiet.png"))
    print("ALL DETAILED DIAGRAMS GENERATED SUCCESSFULLY!")

