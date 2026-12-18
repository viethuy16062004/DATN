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
font_uc = ImageFont.truetype(f_times, 13)
font_uc_bd = ImageFont.truetype(f_times_bd, 13)
font_ext_tag = ImageFont.truetype(f_times_it, 11)
font_ext_name = ImageFont.truetype(f_times_bd, 13)
font_rel = ImageFont.truetype(f_times_it, 11)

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
    # Head
    r = 18
    draw.ellipse((cx - r, cy - 45 - r, cx + r, cy - 45 + r), outline=(0, 0, 0), width=2, fill=(255, 255, 255))
    # Body
    draw.line([(cx, cy - 27), (cx, cy + 22)], fill=(0, 0, 0), width=2)
    # Arms
    draw.line([(cx - 26, cy - 8), (cx + 26, cy - 8)], fill=(0, 0, 0), width=2)
    # Legs
    draw.line([(cx, cy + 22), (cx - 20, cy + 58)], fill=(0, 0, 0), width=2)
    draw.line([(cx, cy + 22), (cx + 20, cy + 58)], fill=(0, 0, 0), width=2)
    # Label
    draw_centered_text(draw, (cx, cy + 78), name, font=font_actor_name, fill=(0, 0, 0))
    draw_centered_text(draw, (cx, cy + 96), f"«{role}»", font=font_actor_tag, fill=(60, 60, 60))

def draw_external_actor(draw, cx, cy, name, role="external actor"):
    w, h = 180, 52
    draw.rectangle((cx - w//2, cy - h//2, cx + w//2, cy + h//2), outline=(0, 0, 0), width=2, fill=(255, 255, 255))
    draw_centered_text(draw, (cx, cy - 10), f"«{role}»", font=font_ext_tag, fill=(60, 60, 60))
    draw_centered_text(draw, (cx, cy + 10), name, font=font_ext_name, fill=(0, 0, 0))
    return (cx - w//2, cy)

def draw_uc_ellipse(draw, cx, cy, text, rx=115, ry=23, bold=False):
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

def build_accurate_thesis_diagram(out_path):
    W, H = 1680, 1160
    img = Image.new("RGB", (W, H), (255, 255, 255))
    draw = ImageDraw.Draw(img)

    # 1. Main System Box (Rectangle)
    box_x1 = 230
    box_y1 = 40
    box_x2 = 1380
    box_y2 = 1120

    draw.rectangle((box_x1, box_y1, box_x2, box_y2), outline=(0, 0, 0), width=2, fill=(255, 255, 255))

    # Header Tab at Top-Left of Box
    tab_w = 420
    tab_h = 36
    draw.rectangle((box_x1, box_y1, box_x1 + tab_w, box_y1 + tab_h), outline=(0, 0, 0), width=2, fill=(222, 230, 242))
    draw.text((box_x1 + 16, box_y1 + 9), "Hệ thống quản lý học tập (Smart LMS)", font=font_sys_title, fill=(0, 0, 0))

    # ================= 3 REAL ACTORS ON THE LEFT =================
    actor_x = 110

    # 1. Sinh viên (ROLE_SINH_VIEN)
    draw_stick_man(draw, actor_x, 260, "Sinh viên", "ROLE_SINH_VIEN")
    a_sv = (actor_x + 30, 260)

    # 2. Giảng viên (ROLE_GIAO_VIEN)
    draw_stick_man(draw, actor_x, 680, "Giảng viên", "ROLE_GIAO_VIEN")
    a_gv = (actor_x + 30, 680)

    # 3. Quản trị viên (ROLE_ADMIN)
    draw_stick_man(draw, actor_x, 1000, "Quản trị viên", "ROLE_ADMIN")
    a_ad = (actor_x + 30, 1000)

    # ================= 2 EXTERNAL ACTORS ON THE RIGHT =================
    ext_x = 1530
    ext_gemini = draw_external_actor(draw, ext_x, 560, "Google Gemini AI", "external actor")
    ext_storage = draw_external_actor(draw, ext_x, 770, "Dịch vụ Tệp (File Storage)", "external actor")

    # ================= USE CASES =================
    col1_x = 440
    col2_x = 800

    # --- NHÓM 1: DÙNG CHUNG (XÁC THỰC & HỒ SƠ) ---
    uc_auth = draw_uc_ellipse(draw, col1_x, 90, "Đăng ký & Đăng nhập", rx=110, ry=22)
    uc_jwt = draw_uc_ellipse(draw, col2_x, 90, "Xác thực Stateless JWT", rx=115, ry=22)
    uc_hoso = draw_uc_ellipse(draw, col1_x, 150, "Quản lý hồ sơ cá nhân", rx=110, ry=22)

    draw_arrow(draw, a_sv, uc_auth['left'])
    draw_arrow(draw, a_gv, uc_auth['left'])
    draw_arrow(draw, a_ad, uc_auth['left'])

    draw_arrow(draw, a_sv, uc_hoso['left'])
    draw_arrow(draw, a_gv, uc_hoso['left'])

    draw_dashed_arrow(draw, uc_auth['right'], uc_jwt['left'], label="«include»")

    # --- NHÓM 2: SINH VIÊN (STUDENT PORTAL) ---
    uc_thamgia = draw_uc_ellipse(draw, col1_x, 220, "Tham gia lớp học bằng mã mời", rx=125, ry=22)
    uc_dash = draw_uc_ellipse(draw, col1_x, 285, "Xem Dashboard tiến độ học tập", rx=125, ry=22)
    uc_canhbao = draw_uc_ellipse(draw, col2_x, 285, "Cảnh báo nguy cơ trượt (< 6.0)", rx=125, ry=22)

    uc_nopbai = draw_uc_ellipse(draw, col1_x, 355, "Nộp bài tập trực tuyến", rx=110, ry=22)
    uc_upload = draw_uc_ellipse(draw, col2_x, 355, "Tải tệp nộp (.zip, .docx, code)", rx=125, ry=22)

    uc_xemdiem = draw_uc_ellipse(draw, col1_x, 425, "Xem kết quả điểm & nhận xét GV", rx=125, ry=22)
    uc_aitutor = draw_uc_ellipse(draw, col2_x, 485, "Trợ lý Gia sư ảo AI Tutor 24/7", rx=130, ry=24)

    draw_arrow(draw, a_sv, uc_thamgia['left'])
    draw_arrow(draw, a_sv, uc_dash['left'])
    draw_arrow(draw, a_sv, uc_nopbai['left'])
    draw_arrow(draw, a_sv, uc_xemdiem['left'])
    draw_arrow(draw, a_sv, (uc_aitutor['left'][0], uc_aitutor['left'][1] - 5))

    draw_dashed_arrow(draw, uc_dash['right'], uc_canhbao['left'], label="«extend»")
    draw_dashed_arrow(draw, uc_nopbai['right'], uc_upload['left'], label="«include»")
    draw_arrow(draw, uc_upload['right'], (ext_storage[0], 355))
    draw_arrow(draw, uc_aitutor['right'], (ext_gemini[0], 485))

    # --- NHÓM 3: GIẢNG VIÊN (TEACHER PORTAL) ---
    uc_quanlylop = draw_uc_ellipse(draw, col1_x, 570, "Quản lý Lớp học & Cấp mã lớp", rx=125, ry=22)
    uc_duyetsv = draw_uc_ellipse(draw, col1_x, 635, "Phê duyệt sinh viên vào lớp", rx=115, ry=22)

    uc_giaobai = draw_uc_ellipse(draw, col1_x, 705, "Giao bài tập đa lớp (Markdown)", rx=125, ry=22)
    uc_tep_giao = draw_uc_ellipse(draw, col2_x, 705, "Đính kèm tệp đề bài / tài liệu", rx=120, ry=22)

    uc_boctach = draw_uc_ellipse(draw, col1_x, 775, "Tiếp nhận & Bóc tách bài nộp", rx=120, ry=22)
    uc_giaunen = draw_uc_ellipse(draw, col2_x, 775, "Giải nén .zip & Đọc code tự động", rx=125, ry=22)

    uc_chamdiem = draw_uc_ellipse(draw, col1_x, 845, "Chấm điểm & Đánh giá bài nộp", rx=120, ry=22)
    uc_aigrading = draw_uc_ellipse(draw, col2_x, 845, "AI Semantic Grading (Gợi ý điểm)", rx=135, ry=24)

    uc_thongkelop = draw_uc_ellipse(draw, col1_x, 915, "Xem thống kê phổ điểm lớp học", rx=125, ry=22)

    draw_arrow(draw, a_gv, uc_quanlylop['left'])
    draw_arrow(draw, a_gv, uc_duyetsv['left'])
    draw_arrow(draw, a_gv, uc_giaobai['left'])
    draw_arrow(draw, a_gv, uc_boctach['left'])
    draw_arrow(draw, a_gv, uc_chamdiem['left'])
    draw_arrow(draw, a_gv, uc_thongkelop['left'])

    draw_dashed_arrow(draw, uc_giaobai['right'], uc_tep_giao['left'], label="«include»")
    draw_dashed_arrow(draw, uc_boctach['right'], uc_giaunen['left'], label="«include»")
    draw_dashed_arrow(draw, uc_aigrading['left'], uc_chamdiem['right'], label="«extend»")

    draw_arrow(draw, uc_tep_giao['right'], (ext_storage[0], 705))
    draw_arrow(draw, uc_giaunen['right'], ext_storage)
    draw_arrow(draw, uc_aigrading['right'], (ext_gemini[0], 640))

    # --- NHÓM 4: QUẢN TRỊ VIÊN (ADMIN PORTAL) ---
    uc_admin_user = draw_uc_ellipse(draw, col1_x, 995, "Quản lý người dùng & Phân quyền", rx=130, ry=22)
    uc_admin_pass = draw_uc_ellipse(draw, col1_x, 1060, "Đặt lại mật khẩu người dùng", rx=115, ry=22)

    uc_admin_audit = draw_uc_ellipse(draw, col2_x, 995, "Giám sát Audit Logs & Hệ thống", rx=125, ry=22)
    uc_admin_token = draw_uc_ellipse(draw, col2_x, 1060, "Theo dõi hạn mức Gemini Token", rx=125, ry=22)

    draw_arrow(draw, a_ad, uc_admin_user['left'])
    draw_arrow(draw, a_ad, uc_admin_pass['left'])

    draw_arrow(draw, uc_admin_user['right'], uc_admin_audit['left'])
    draw_arrow(draw, a_ad, (uc_admin_token['left'][0], uc_admin_token['left'][1] + 5))
    draw_arrow(draw, uc_admin_token['right'], (ext_gemini[0], 700))

    img.save(out_path, quality=95)
    print("Accurate diagram generated at:", out_path)

if __name__ == "__main__":
    out_dir = r"C:\Users\DELL\OneDrive\Máy tính\DATN\quanlyhoctap"
    out_file = os.path.join(out_dir, "bieu_do_use_case_chuan_luan_van.png")
    build_accurate_thesis_diagram(out_file)
    build_accurate_thesis_diagram(os.path.join(out_dir, "hinh_3_1_use_case_tong_quan.png"))
