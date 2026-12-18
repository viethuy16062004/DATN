# -*- coding: utf-8 -*-
import os
import math
from PIL import Image, ImageDraw, ImageFont

f_bold = r"C:\Windows\Fonts\segoeuib.ttf"
f_reg = r"C:\Windows\Fonts\segoeui.ttf"

font_title = ImageFont.truetype(f_bold, 26)
font_sys = ImageFont.truetype(f_bold, 20)
font_actor = ImageFont.truetype(f_bold, 16)
font_actor_sub = ImageFont.truetype(f_reg, 13)
font_group = ImageFont.truetype(f_bold, 14)
font_uc = ImageFont.truetype(f_bold, 12)
font_uc_reg = ImageFont.truetype(f_reg, 11)
font_rel = ImageFont.truetype(f_reg, 11)
font_rel_bold = ImageFont.truetype(f_bold, 11)

def draw_rounded_rect(draw, xy, radius=8, fill=None, outline=None, width=2):
    draw.rounded_rectangle(xy, radius=radius, fill=fill, outline=outline, width=width)

def draw_centered_text(draw, xy, text, font, fill, line_spacing=3):
    cx, cy = xy
    sub_lines = str(text).split('\n')
    line_heights = []
    line_widths = []
    for sl in sub_lines:
        bbox = draw.textbbox((0, 0), sl, font=font)
        line_widths.append(bbox[2] - bbox[0])
        line_heights.append(bbox[3] - bbox[1])
    total_h = sum(line_heights) + line_spacing * (len(sub_lines) - 1)
    curr_y = cy - total_h / 2
    for j, sl in enumerate(sub_lines):
        draw.text((cx - line_widths[j] / 2, curr_y), sl, fill=fill, font=font)
        curr_y += line_heights[j] + line_spacing

def draw_stick_man(draw, center_x, center_y, name, role="Actor", color=(30, 64, 175)):
    # Head
    r = 18
    draw.ellipse((center_x - r, center_y - 50 - r, center_x + r, center_y - 50 + r), outline=color, width=3, fill=(240, 245, 255))
    # Body
    draw.line([(center_x, center_y - 32), (center_x, center_y + 18)], fill=color, width=3)
    # Arms
    draw.line([(center_x - 28, center_y - 12), (center_x + 28, center_y - 12)], fill=color, width=3)
    # Legs
    draw.line([(center_x, center_y + 18), (center_x - 20, center_y + 52)], fill=color, width=3)
    draw.line([(center_x, center_y + 18), (center_x + 20, center_y + 52)], fill=color, width=3)
    # Label
    draw_centered_text(draw, (center_x, center_y + 76), name, font=font_actor, fill=color)
    draw_centered_text(draw, (center_x, center_y + 96), f"<<{role}>>", font=font_actor_sub, fill=(100, 116, 139))

def draw_system_actor(draw, center_x, center_y, name, role="External System", color=(217, 119, 6)):
    w, h = 180, 80
    draw_rounded_rect(draw, (center_x - w//2, center_y - h//2, center_x + w//2, center_y + h//2), radius=10, fill=(254, 243, 199), outline=color, width=2)
    draw_centered_text(draw, (center_x, center_y - 14), f"<<{role}>>", font=font_actor_sub, fill=(180, 83, 9))
    draw_centered_text(draw, (center_x, center_y + 14), name, font=font_actor, fill=(120, 53, 15))

def draw_dashed_arrow(draw, start, end, label=None, color=(71, 85, 105), width=2, arrow_size=8):
    x0, y0 = start
    x1, y1 = end
    dist = math.hypot(x1 - x0, y1 - y0)
    if dist < 1:
        return
    dots = max(2, int(dist / 8))
    for i in range(dots):
        if i % 2 == 0:
            s = (x0 + (x1 - x0) * (i / dots), y0 + (y1 - y0) * (i / dots))
            e = (x0 + (x1 - x0) * ((i + 1) / dots), y0 + (y1 - y0) * ((i + 1) / dots))
            draw.line([s, e], fill=color, width=width)
    
    # Arrow head
    angle = math.atan2(y1 - y0, x1 - x0)
    p1 = (x1 - arrow_size * math.cos(angle - math.pi / 6), y1 - arrow_size * math.sin(angle - math.pi / 6))
    p2 = (x1 - arrow_size * math.cos(angle + math.pi / 6), y1 - arrow_size * math.sin(angle + math.pi / 6))
    draw.polygon([(x1, y1), p1, p2], fill=color)

    if label:
        mid_x = (x0 + x1) / 2
        mid_y = (y0 + y1) / 2 - 12
        bbox = draw.textbbox((0, 0), label, font=font_rel_bold)
        bw = bbox[2] - bbox[0] + 8
        bh = bbox[3] - bbox[1] + 4
        draw.rectangle((mid_x - bw/2, mid_y - bh/2, mid_x + bw/2, mid_y + bh/2), fill=(255, 255, 255))
        draw_centered_text(draw, (mid_x, mid_y), label, font=font_rel_bold, fill=color)

def generate_full_use_case_diagram(out_path):
    W, H = 1750, 1180
    img = Image.new("RGB", (W, H), (255, 255, 255))
    draw = ImageDraw.Draw(img)

    # Header / Title
    draw.text((W // 2, 35), "BIỂU ĐỒ CA SỬ DỤNG (USE CASE) TỔNG QUAN HỆ THỐNG SMART LMS", fill=(15, 23, 42), font=font_title, anchor="mm")
    draw.text((W // 2, 65), "Đề tài: Xây dựng hệ thống quản lý học tập thông minh ứng dụng AI", fill=(71, 85, 105), font=font_actor_sub, anchor="mm")

    # System Boundary Box
    sys_x1, sys_y1, sys_x2, sys_y2 = 280, 95, 1470, 1140
    draw_rounded_rect(draw, (sys_x1, sys_y1, sys_x2, sys_y2), radius=16, fill=(248, 250, 252), outline=(148, 163, 184), width=3)
    draw_rounded_rect(draw, (sys_x1, sys_y1, sys_x2, sys_y1 + 42), radius=16, fill=(224, 231, 255), outline=(99, 102, 241), width=2)
    draw.rectangle((sys_x1, sys_y1 + 24, sys_x2, sys_y1 + 42), fill=(224, 231, 255))
    draw.text((W // 2, sys_y1 + 21), "HỆ THỐNG QUẢN LÝ HỌC TẬP THÔNG MINH (SMART LMS)", fill=(30, 27, 75), font=font_sys, anchor="mm")

    # Actors
    # 1. Giảng viên (Teacher) - Left Upper
    draw_stick_man(draw, 140, 320, "GIẢNG VIÊN\n(Teacher)", role="Primary Actor", color=(30, 64, 175))
    # 2. Sinh viên (Student) - Left Lower
    draw_stick_man(draw, 140, 780, "SINH VIÊN\n(Student)", role="Primary Actor", color=(22, 101, 52))
    # 3. Quản trị viên (Admin) - Right Upper
    draw_stick_man(draw, 1610, 280, "QUẢN TRỊ VIÊN\n(Admin)", role="Primary Actor", color=(147, 51, 234))
    # 4. Google Gemini API - Right Lower (Secondary / Supporting System)
    draw_system_actor(draw, 1610, 780, "Google Gemini AI\n(gemini-2.5-flash)", role="AI Service", color=(217, 119, 6))

    # Groups & Use Cases
    # Define Use Case helper
    def draw_uc(cx, cy, text, rx=115, ry=26, bg=(255, 255, 255), border=(37, 99, 235), text_col=(15, 23, 42)):
        draw.ellipse((cx - rx, cy - ry, cx + rx, cy + ry), fill=bg, outline=border, width=2)
        draw_centered_text(draw, (cx, cy), text, font=font_uc, fill=text_col)
        return (cx, cy, rx, ry)

    # ---------------- Group 1: Xác thực & Hồ sơ (Authentication & Profile) ----------------
    g1_y = 150
    draw_rounded_rect(draw, (310, g1_y, 1440, g1_y + 130), radius=10, fill=(241, 245, 249), outline=(203, 213, 225), width=1)
    draw.text((330, g1_y + 14), "1. Phân hệ Xác thực & Quản lý Tài khoản (Dùng chung)", fill=(71, 85, 105), font=font_group)

    uc_dangky = draw_uc(450, g1_y + 65, "Đăng ký tài khoản\n(Sinh viên / Giảng viên)", rx=105, ry=24, bg=(239, 246, 255), border=(37, 99, 235))
    uc_dangnhap = draw_uc(720, g1_y + 65, "Đăng nhập hệ thống\n(Email & Password)", rx=105, ry=24, bg=(239, 246, 255), border=(37, 99, 235))
    uc_jwt = draw_uc(990, g1_y + 65, "Xác thực Stateless JWT\n& Phân quyền RBAC", rx=105, ry=24, bg=(254, 243, 199), border=(217, 119, 6))
    uc_hoso = draw_uc(1270, g1_y + 65, "Quản lý hồ sơ cá nhân\n& Đổi mật khẩu", rx=105, ry=24, bg=(239, 246, 255), border=(37, 99, 235))

    # <<include>> Đăng nhập -> Xác thực JWT
    draw_dashed_arrow(draw, (825, g1_y + 65), (885, g1_y + 65), label="<<include>>", color=(180, 83, 9))

    # ---------------- Group 2: Phân hệ Giảng viên (Teacher Portal) ----------------
    g2_y = 300
    draw_rounded_rect(draw, (310, g2_y, 1440, g2_y + 240), radius=10, fill=(241, 245, 249), outline=(203, 213, 225), width=1)
    draw.text((330, g2_y + 14), "2. Phân hệ Giảng dạy (Teacher Management)", fill=(30, 64, 175), font=font_group)

    # Row 1
    uc_quanlylop = draw_uc(460, g2_y + 65, "Quản lý Lớp học\n(Tạo, sửa, cấp mã lớp)", rx=110, ry=24, bg=(238, 242, 255), border=(79, 70, 229))
    uc_duyet_sv = draw_uc(730, g2_y + 65, "Phê duyệt thành viên\n(Duyệt / Từ chối SV vào lớp)", rx=110, ry=24, bg=(238, 242, 255), border=(79, 70, 229))
    uc_giaobai = draw_uc(1010, g2_y + 65, "Giao bài tập đa lớp\n(Markdown, Đính kèm tệp)", rx=115, ry=24, bg=(238, 242, 255), border=(79, 70, 229))
    uc_thongkelop = draw_uc(1280, g2_y + 65, "Thống kê phổ điểm\n& Báo cáo lớp học", rx=105, ry=24, bg=(238, 242, 255), border=(79, 70, 229))

    # Row 2
    uc_boctach = draw_uc(460, g2_y + 155, "Quản lý bài nộp\n& Bóc tách tệp (.zip, code)", rx=115, ry=24, bg=(238, 242, 255), border=(79, 70, 229))
    uc_chamdiem = draw_uc(770, g2_y + 155, "Chấm điểm bài tập\n(Nhập điểm & nhận xét)", rx=110, ry=24, bg=(238, 242, 255), border=(79, 70, 229))
    uc_ai_grading = draw_uc(1140, g2_y + 155, "AI Semantic Grading\n(Gợi ý điểm & phân tích lỗi)", rx=125, ry=26, bg=(254, 243, 199), border=(217, 119, 6))

    # <<extend>> Chấm điểm bài tập <- AI Semantic Grading
    draw_dashed_arrow(draw, (1015, g2_y + 155), (880, g2_y + 155), label="<<extend>>", color=(217, 119, 6))

    # ---------------- Group 3: Phân hệ Sinh viên (Student Portal) ----------------
    g3_y = 560
    draw_rounded_rect(draw, (310, g3_y, 1440, g3_y + 240), radius=10, fill=(241, 245, 249), outline=(203, 213, 225), width=1)
    draw.text((330, g3_y + 14), "3. Phân hệ Học tập (Student Learning & AI Tutor)", fill=(20, 83, 45), font=font_group)

    # Row 1
    uc_vaolop = draw_uc(460, g3_y + 65, "Tham gia lớp học\n(Nhập mã lớp mời)", rx=110, ry=24, bg=(240, 253, 244), border=(22, 163, 74))
    uc_dashboard = draw_uc(760, g3_y + 65, "Dashboard Lộ trình học tập\n& Cảnh báo nguy cơ (<6.0)", rx=120, ry=25, bg=(240, 253, 244), border=(22, 163, 74))
    uc_nopbai = draw_uc(1060, g3_y + 65, "Nộp bài trực tuyến đa tệp\n(ZIP, DOCX, XLSX, Code)", rx=120, ry=25, bg=(240, 253, 244), border=(22, 163, 74))

    # Row 2
    uc_xemdiem = draw_uc(540, g3_y + 155, "Xem kết quả chấm điểm\n(Điểm số & Nhận xét của GV)", rx=120, ry=24, bg=(240, 253, 244), border=(22, 163, 74))
    uc_ai_tutor = draw_uc(980, g3_y + 155, "Trợ lý Gia sư ảo AI Tutor 24/7\n(Hỏi đáp kiến thức, review lỗi)", rx=130, ry=26, bg=(254, 243, 199), border=(217, 119, 6))

    # ---------------- Group 4: Phân hệ Quản trị (Admin Portal) ----------------
    g4_y = 820
    draw_rounded_rect(draw, (310, g4_y, 1440, g4_y + 170), radius=10, fill=(241, 245, 249), outline=(203, 213, 225), width=1)
    draw.text((330, g4_y + 14), "4. Phân hệ Quản trị & Giám sát (Admin & Monitoring)", fill=(126, 34, 206), font=font_group)

    uc_ad_user = draw_uc(460, g4_y + 75, "Quản lý Người dùng\n& Phân quyền RBAC", rx=110, ry=24, bg=(243, 232, 255), border=(147, 51, 234))
    uc_ad_pass = draw_uc(730, g4_y + 75, "Đặt lại mật khẩu\nngười dùng", rx=100, ry=24, bg=(243, 232, 255), border=(147, 51, 234))
    uc_ad_token = draw_uc(1010, g4_y + 75, "Giám sát Audit Log\n& Hạn mức Gemini Token", rx=115, ry=24, bg=(243, 232, 255), border=(147, 51, 234))
    uc_ad_thongke = draw_uc(1280, g4_y + 75, "Báo cáo thống kê\ntổng thể hệ thống", rx=105, ry=24, bg=(243, 232, 255), border=(147, 51, 234))

    # ---------------- Association Lines ----------------
    # Line style helper
    def draw_assoc(start_xy, end_xy, color=(71, 85, 105), width=2):
        draw.line([start_xy, end_xy], fill=color, width=width)

    # Teacher Associations (From cx=140, cy=320)
    t_pt = (200, 320)
    # Common
    draw_assoc(t_pt, (uc_dangnhap[0] - uc_dangnhap[2], uc_dangnhap[1]), color=(30, 64, 175))
    draw_assoc(t_pt, (uc_hoso[0] - uc_hoso[2], uc_hoso[1]), color=(30, 64, 175))
    # Teacher UCs
    draw_assoc(t_pt, (uc_quanlylop[0] - uc_quanlylop[2], uc_quanlylop[1]), color=(30, 64, 175))
    draw_assoc(t_pt, (uc_duyet_sv[0] - uc_duyet_sv[2], uc_duyet_sv[1]), color=(30, 64, 175))
    draw_assoc(t_pt, (uc_giaobai[0] - uc_giaobai[2], uc_giaobai[1]), color=(30, 64, 175))
    draw_assoc(t_pt, (uc_boctach[0] - uc_boctach[2], uc_boctach[1]), color=(30, 64, 175))
    draw_assoc(t_pt, (uc_chamdiem[0] - uc_chamdiem[2], uc_chamdiem[1]), color=(30, 64, 175))
    draw_assoc(t_pt, (uc_thongkelop[0] - uc_thongkelop[2], uc_thongkelop[1]), color=(30, 64, 175))

    # Student Associations (From cx=140, cy=780)
    s_pt = (200, 780)
    # Common
    draw_assoc(s_pt, (uc_dangky[0] - uc_dangky[2], uc_dangky[1]), color=(22, 101, 52))
    draw_assoc(s_pt, (uc_dangnhap[0] - uc_dangnhap[2], uc_dangnhap[1] + 15), color=(22, 101, 52))
    # Student UCs
    draw_assoc(s_pt, (uc_vaolop[0] - uc_vaolop[2], uc_vaolop[1]), color=(22, 101, 52))
    draw_assoc(s_pt, (uc_dashboard[0] - uc_dashboard[2], uc_dashboard[1]), color=(22, 101, 52))
    draw_assoc(s_pt, (uc_nopbai[0] - uc_nopbai[2], uc_nopbai[1]), color=(22, 101, 52))
    draw_assoc(s_pt, (uc_xemdiem[0] - uc_xemdiem[2], uc_xemdiem[1]), color=(22, 101, 52))
    draw_assoc(s_pt, (uc_ai_tutor[0] - uc_ai_tutor[2], uc_ai_tutor[1]), color=(22, 101, 52))

    # Admin Associations (From cx=1610, cy=280)
    a_pt = (1530, 280)
    draw_assoc(a_pt, (uc_dangnhap[0] + uc_dangnhap[2], uc_dangnhap[1]), color=(147, 51, 234))
    draw_assoc(a_pt, (uc_ad_user[0] + uc_ad_user[2], uc_ad_user[1]), color=(147, 51, 234))
    draw_assoc(a_pt, (uc_ad_pass[0] + uc_ad_pass[2], uc_ad_pass[1]), color=(147, 51, 234))
    draw_assoc(a_pt, (uc_ad_token[0] + uc_ad_token[2], uc_ad_token[1]), color=(147, 51, 234))
    draw_assoc(a_pt, (uc_ad_thongke[0] + uc_ad_thongke[2], uc_ad_thongke[1]), color=(147, 51, 234))

    # External AI Service Associations (From cx=1610, cy=780)
    ai_pt = (1520, 780)
    draw_assoc(ai_pt, (uc_ai_grading[0] + uc_ai_grading[2], uc_ai_grading[1]), color=(217, 119, 6), width=2)
    draw_assoc(ai_pt, (uc_ai_tutor[0] + uc_ai_tutor[2], uc_ai_tutor[1]), color=(217, 119, 6), width=2)
    draw_assoc(ai_pt, (uc_ad_token[0] + uc_ad_token[2], uc_ad_token[1] + 15), color=(217, 119, 6), width=2)

    # Legend / Note at bottom
    leg_y = 1010
    draw_rounded_rect(draw, (310, leg_y, 1440, leg_y + 110), radius=8, fill=(255, 255, 255), outline=(203, 213, 225), width=1)
    draw.text((330, leg_y + 16), "QUY ƯỚC KÝ HIỆU VÀ QUAN HỆ TRONG BIỂU ĐỒ UML USE CASE:", fill=(30, 41, 59), font=font_group)
    
    # Symbols
    draw.line([(330, leg_y + 50), (410, leg_y + 50)], fill=(71, 85, 105), width=2)
    draw.text((425, leg_y + 42), "Association: Đường kết nối tác nhân và ca sử dụng được phép thực thi.", fill=(15, 23, 42), font=font_rel)
    
    draw_dashed_arrow(draw, (330, leg_y + 80), (410, leg_y + 80), color=(180, 83, 9))
    draw.text((425, leg_y + 72), "<<include>>: Ca sử dụng bắt buộc phải thực thi kèm (Đăng nhập -> Cấp & xác thực Stateless JWT).", fill=(15, 23, 42), font=font_rel)

    draw_dashed_arrow(draw, (930, leg_y + 80), (1010, leg_y + 80), color=(217, 119, 6))
    draw.text((1025, leg_y + 72), "<<extend>>: Ca sử dụng mở rộng tùy chọn khi cần hỗ trợ (Chấm bài -> AI Semantic Grading).", fill=(15, 23, 42), font=font_rel)

    img.save(out_path, quality=95)
    print("Generated standard Use Case Diagram successfully at:", out_path)

if __name__ == "__main__":
    out_dir = r"C:\Users\DELL\OneDrive\Máy tính\DATN\quanlyhoctap"
    out_file = os.path.join(out_dir, "bieu_do_use_case_tong_quan_chuan.png")
    generate_full_use_case_diagram(out_file)
    # Also overwrite hinh_3_1_use_case_tong_quan.png so the word doc gets the updated image
    generate_full_use_case_diagram(os.path.join(out_dir, "hinh_3_1_use_case_tong_quan.png"))

