# -*- coding: utf-8 -*-
import os
import math
from PIL import Image, ImageDraw, ImageFont

f_bold = r"C:\Windows\Fonts\segoeuib.ttf"
f_reg = r"C:\Windows\Fonts\segoeui.ttf"

font_title = ImageFont.truetype(f_bold, 28)
font_sub = ImageFont.truetype(f_reg, 16)
font_actor_title = ImageFont.truetype(f_bold, 17)
font_actor_tag = ImageFont.truetype(f_reg, 13)
font_box_title = ImageFont.truetype(f_bold, 16)
font_uc_bold = ImageFont.truetype(f_bold, 12)
font_uc_reg = ImageFont.truetype(f_reg, 11)
font_badge = ImageFont.truetype(f_bold, 11)
font_rel = ImageFont.truetype(f_bold, 11)

def draw_rounded_rect(draw, xy, radius=10, fill=None, outline=None, width=2):
    draw.rounded_rectangle(xy, radius=radius, fill=fill, outline=outline, width=width)

def draw_centered_text(draw, xy, text, font, fill, line_spacing=4):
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

def draw_actor_stickman(draw, cx, cy, name, role="Primary Actor", color=(30, 64, 175), bg_badge=(239, 246, 255)):
    # Outer card
    w, h = 180, 190
    draw_rounded_rect(draw, (cx - w//2, cy - h//2, cx + w//2, cy + h//2), radius=12, fill=(255, 255, 255), outline=color, width=2)
    # Head
    r = 18
    head_y = cy - 35
    draw.ellipse((cx - r, head_y - r, cx + r, head_y + r), outline=color, width=3, fill=(248, 250, 252))
    # Body
    draw.line([(cx, head_y + r), (cx, head_y + r + 34)], fill=color, width=3)
    # Arms
    draw.line([(cx - 25, head_y + r + 12), (cx + 25, head_y + r + 12)], fill=color, width=3)
    # Legs
    draw.line([(cx, head_y + r + 34), (cx - 18, head_y + r + 62)], fill=color, width=3)
    draw.line([(cx, head_y + r + 34), (cx + 18, head_y + r + 62)], fill=color, width=3)
    
    # Label badge at bottom
    draw_rounded_rect(draw, (cx - 80, cy + 50, cx + 80, cy + 85), radius=6, fill=bg_badge)
    draw_centered_text(draw, (cx, cy + 60), name, font=font_actor_title, fill=color)
    draw_centered_text(draw, (cx, cy + 75), f"<<{role}>>", font=font_actor_tag, fill=(100, 116, 139))

def draw_actor_service(draw, cx, cy, name, sub="gemini-2.5-flash", color=(217, 119, 6)):
    w, h = 190, 160
    draw_rounded_rect(draw, (cx - w//2, cy - h//2, cx + w//2, cy + h//2), radius=12, fill=(255, 255, 255), outline=color, width=2)
    # Inner icon box
    draw_rounded_rect(draw, (cx - 40, cy - 60, cx + 40, cy - 5), radius=8, fill=(254, 243, 199), outline=color, width=1)
    draw_centered_text(draw, (cx, cy - 32), "AI", font=font_title, fill=(180, 83, 9))
    draw_centered_text(draw, (cx, cy + 18), name, font=font_actor_title, fill=(120, 53, 15))
    draw_centered_text(draw, (cx, cy + 38), f"({sub})", font=font_actor_tag, fill=(180, 83, 9))
    draw_centered_text(draw, (cx, cy + 60), "<<External AI Service>>", font=font_rel, fill=(100, 116, 139))

def draw_use_case(draw, cx, cy, rx, ry, text, fill_col, border_col, text_col=(15, 23, 42)):
    # Soft shadow
    draw.ellipse((cx - rx + 3, cy - ry + 3, cx + rx + 3, cy + ry + 3), fill=(226, 232, 240))
    # Main ellipse
    draw.ellipse((cx - rx, cy - ry, cx + rx, cy + ry), fill=fill_col, outline=border_col, width=2)
    draw_centered_text(draw, (cx, cy), text, font=font_uc_bold, fill=text_col)
    return (cx, cy, rx, ry)

def draw_dashed_arrow(draw, start, end, label=None, color=(217, 119, 6), width=2, arrow_size=9):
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
        bbox = draw.textbbox((0, 0), label, font=font_rel)
        bw = bbox[2] - bbox[0] + 10
        bh = bbox[3] - bbox[1] + 4
        draw.rounded_rectangle((mid_x - bw/2, mid_y - bh/2, mid_x + bw/2, mid_y + bh/2), radius=4, fill=(255, 255, 255), outline=color, width=1)
        draw_centered_text(draw, (mid_x, mid_y), label, font=font_rel, fill=color)

def draw_smooth_connection(draw, start, end, color=(71, 85, 105), width=2):
    x0, y0 = start
    x1, y1 = end
    # Draw smooth orthogonal/curved path with 2 intermediate points
    mid_x = (x0 + x1) / 2
    points = []
    steps = 20
    for i in range(steps + 1):
        t = i / steps
        # Cubic Bezier from (x0, y0) with handles (mid_x, y0) and (mid_x, y1) to (x1, y1)
        cx1, cy1 = mid_x, y0
        cx2, cy2 = mid_x, y1
        bx = (1-t)**3 * x0 + 3*(1-t)**2*t * cx1 + 3*(1-t)*t**2 * cx2 + t**3 * x1
        by = (1-t)**3 * y0 + 3*(1-t)**2*t * cy1 + 3*(1-t)*t**2 * cy2 + t**3 * y1
        points.append((bx, by))
    draw.line(points, fill=color, width=width)

def render_intuitive_use_case_diagram(out_path):
    W, H = 1850, 1250
    img = Image.new("RGB", (W, H), (248, 250, 252))
    draw = ImageDraw.Draw(img)

    # Header Card
    draw_rounded_rect(draw, (40, 20, W - 40, 95), radius=12, fill=(255, 255, 255), outline=(203, 213, 225), width=2)
    draw.text((W // 2, 45), "BIỂU ĐỒ CA SỬ DỤNG (USE CASE) TỔNG QUAN HỆ THỐNG SMART LMS", fill=(30, 41, 59), font=font_title, anchor="mm")
    draw.text((W // 2, 75), "Đề tài: Xây dựng hệ thống quản lý học tập thông minh ứng dụng AI (AI Classroom)", fill=(100, 116, 139), font=font_sub, anchor="mm")

    # System Boundary (Center Main Box)
    sys_x1, sys_y1, sys_x2, sys_y2 = 270, 115, 1580, 1195
    draw_rounded_rect(draw, (sys_x1, sys_y1, sys_x2, sys_y2), radius=16, fill=(255, 255, 255), outline=(148, 163, 184), width=2)
    
    # Boundary Banner
    draw_rounded_rect(draw, (sys_x1, sys_y1, sys_x2, sys_y1 + 42), radius=16, fill=(238, 242, 255), outline=(129, 140, 248), width=1)
    draw.rectangle((sys_x1, sys_y1 + 25, sys_x2, sys_y1 + 42), fill=(238, 242, 255))
    draw.text((W // 2, sys_y1 + 21), "Ranh giới Hệ thống: HỆ THỐNG QUẢN LÝ HỌC TẬP THÔNG MINH (SMART LMS)", fill=(49, 46, 129), font=font_box_title, anchor="mm")

    # ================= 4 SECTIONS INSIDE SYSTEM =================
    # Section 1: Dùng chung & Xác thực (Top Center, full width)
    s1_x1, s1_y1, s1_x2, s1_y2 = 295, 175, 1555, 290
    draw_rounded_rect(draw, (s1_x1, s1_y1, s1_x2, s1_y2), radius=10, fill=(248, 250, 252), outline=(203, 213, 225), width=1)
    draw.text((s1_x1 + 18, s1_y1 + 15), "1. PHÂN HỆ XÁC THỰC VÀ QUẢN LÝ TÀI KHOẢN (DÙNG CHUNG)", fill=(71, 85, 105), font=font_box_title)

    uc_dangky = draw_use_case(draw, 450, s1_y1 + 65, 110, 26, "Đăng ký tài khoản\n(Sinh viên / Giảng viên)", (239, 246, 255), (37, 99, 235))
    uc_dangnhap = draw_use_case(draw, 740, s1_y1 + 65, 110, 26, "Đăng nhập hệ thống\n(Email & Mật khẩu)", (239, 246, 255), (37, 99, 235))
    uc_jwt = draw_use_case(draw, 1060, s1_y1 + 65, 120, 26, "Xác thực Stateless JWT\n& Phân quyền RBAC", (254, 243, 199), (217, 119, 6))
    uc_hoso = draw_use_case(draw, 1370, s1_y1 + 65, 115, 26, "Quản lý hồ sơ cá nhân\n& Đổi mật khẩu", (239, 246, 255), (37, 99, 235))

    # <<include>> Đăng nhập -> Xác thực JWT
    draw_dashed_arrow(draw, (uc_dangnhap[0] + uc_dangnhap[2], uc_dangnhap[1]), 
                      (uc_jwt[0] - uc_jwt[2], uc_jwt[1]), label="<<include>>", color=(180, 83, 9))

    # Section 2: Phân hệ Giảng viên (Left Middle)
    s2_x1, s2_y1, s2_x2, s2_y2 = 295, 310, 915, 725
    draw_rounded_rect(draw, (s2_x1, s2_y1, s2_x2, s2_y2), radius=10, fill=(245, 247, 255), outline=(199, 210, 254), width=1)
    draw.text((s2_x1 + 18, s2_y1 + 18), "2. PHÂN HỆ GIẢNG DẠY (TEACHER PORTAL)", fill=(30, 64, 175), font=font_box_title)

    uc_gv_lop = draw_use_case(draw, 450, s2_y1 + 70, 115, 25, "Quản lý Lớp học\n(Tạo lớp & cấp mã tham gia)", (255, 255, 255), (79, 70, 229))
    uc_gv_duyet = draw_use_case(draw, 740, s2_y1 + 70, 115, 25, "Phê duyệt thành viên\n(Duyệt / Từ chối SV vào lớp)", (255, 255, 255), (79, 70, 229))
    
    uc_gv_giao = draw_use_case(draw, 450, s2_y1 + 160, 120, 26, "Giao bài tập đa lớp\n(Markdown & Đính kèm tệp)", (255, 255, 255), (79, 70, 229))
    uc_gv_boc = draw_use_case(draw, 740, s2_y1 + 160, 120, 26, "Quản lý bài nộp\n& Bóc tách tệp (.zip, code)", (255, 255, 255), (79, 70, 229))

    uc_gv_cham = draw_use_case(draw, 450, s2_y1 + 250, 115, 25, "Chấm điểm bài nộp\n(Nhập điểm & nhận xét)", (255, 255, 255), (79, 70, 229))
    uc_gv_ai_grade = draw_use_case(draw, 750, s2_y1 + 250, 130, 28, "AI Semantic Grading\n(Gợi ý điểm & bóc tách lỗi)", (254, 243, 199), (217, 119, 6), (120, 53, 15))

    uc_gv_thongke = draw_use_case(draw, 600, s2_y1 + 345, 125, 25, "Thống kê phổ điểm\n& Báo cáo kết quả lớp học", (255, 255, 255), (79, 70, 229))

    # <<extend>> Chấm điểm <- AI Semantic Grading
    draw_dashed_arrow(draw, (uc_gv_ai_grade[0] - uc_gv_ai_grade[2], uc_gv_ai_grade[1]),
                      (uc_gv_cham[0] + uc_gv_cham[2], uc_gv_cham[1]), label="<<extend>>", color=(217, 119, 6))

    # Section 3: Phân hệ Quản trị (Right Middle)
    s3_x1, s3_y1, s3_x2, s3_y2 = 935, 310, 1555, 725
    draw_rounded_rect(draw, (s3_x1, s3_y1, s3_x2, s3_y2), radius=10, fill=(250, 245, 255), outline=(233, 213, 255), width=1)
    draw.text((s3_x1 + 18, s3_y1 + 18), "3. PHÂN HỆ QUẢN TRỊ (ADMIN PORTAL)", fill=(126, 34, 206), font=font_box_title)

    uc_ad_user = draw_use_case(draw, 1100, s3_y1 + 80, 120, 26, "Quản lý Người dùng\n& Phân quyền RBAC", (255, 255, 255), (147, 51, 234))
    uc_ad_pass = draw_use_case(draw, 1390, s3_y1 + 80, 115, 26, "Đặt lại mật khẩu\nngười dùng", (255, 255, 255), (147, 51, 234))

    uc_ad_token = draw_use_case(draw, 1100, s3_y1 + 200, 125, 28, "Giám sát Audit Logs\n& Hạn mức Gemini Token", (254, 243, 199), (217, 119, 6), (120, 53, 15))
    uc_ad_stat = draw_use_case(draw, 1390, s3_y1 + 200, 120, 26, "Báo cáo thống kê\ntổng thể hệ thống", (255, 255, 255), (147, 51, 234))

    # Section 4: Phân hệ Sinh viên & Gia sư AI (Bottom Full Width)
    s4_x1, s4_y1, s4_x2, s4_y2 = 295, 745, 1555, 1070
    draw_rounded_rect(draw, (s4_x1, s4_y1, s4_x2, s4_y2), radius=10, fill=(240, 253, 244), outline=(187, 247, 208), width=1)
    draw.text((s4_x1 + 18, s4_y1 + 18), "4. PHÂN HỆ HỌC TẬP & GIA SƯ ẢO (STUDENT LEARNING & AI TUTOR)", fill=(20, 83, 45), font=font_box_title)

    uc_sv_vao = draw_use_case(draw, 470, s4_y1 + 80, 120, 26, "Tham gia lớp học\n(Nhập mã lớp mời)", (255, 255, 255), (22, 163, 74))
    uc_sv_dash = draw_use_case(draw, 790, s4_y1 + 80, 135, 28, "Dashboard Lộ trình học tập\n& Cảnh báo nguy cơ (<6.0)", (255, 255, 255), (22, 163, 74))
    uc_sv_nop = draw_use_case(draw, 1130, s4_y1 + 80, 135, 28, "Nộp bài trực tuyến đa tệp\n(ZIP, DOCX, XLSX, Code)", (255, 255, 255), (22, 163, 74))
    uc_sv_xem = draw_use_case(draw, 1420, s4_y1 + 80, 110, 26, "Xem kết quả chấm\n& Nhận xét của GV", (255, 255, 255), (22, 163, 74))

    uc_sv_ai = draw_use_case(draw, 920, s4_y1 + 210, 155, 32, "Trợ lý Gia sư ảo AI Tutor 24/7\n(Hỏi đáp kiến thức, review lỗi code)", (254, 243, 199), (217, 119, 6), (120, 53, 15))

    # ================= 4 ACTORS OUTSIDE SYSTEM =================
    # Actor 1: Giảng viên (Left Top)
    draw_actor_stickman(draw, 140, 480, "GIẢNG VIÊN\n(Teacher)", role="Primary Actor", color=(30, 64, 175), bg_badge=(239, 246, 255))
    # Actor 2: Sinh viên (Left Bottom)
    draw_actor_stickman(draw, 140, 910, "SINH VIÊN\n(Student)", role="Primary Actor", color=(22, 101, 52), bg_badge=(240, 253, 244))
    # Actor 3: Quản trị viên (Right Top)
    draw_actor_stickman(draw, 1710, 480, "QUẢN TRỊ VIÊN\n(Admin)", role="Primary Actor", color=(147, 51, 234), bg_badge=(243, 232, 255))
    # Actor 4: Google Gemini AI (Right Bottom)
    draw_actor_service(draw, 1710, 910, "Google Gemini AI", sub="gemini-2.5-flash", color=(217, 119, 6))

    # ================= CLEAN, UNCLUTTERED CONNECTIONS =================
    # Giảng viên connects (Left -> Right into Teacher & Auth)
    gv_pt = (230, 480)
    draw_smooth_connection(draw, gv_pt, (uc_dangnhap[0] - uc_dangnhap[2], uc_dangnhap[1]), color=(30, 64, 175))
    draw_smooth_connection(draw, gv_pt, (uc_gv_lop[0] - uc_gv_lop[2], uc_gv_lop[1]), color=(30, 64, 175))
    draw_smooth_connection(draw, gv_pt, (uc_gv_giao[0] - uc_gv_giao[2], uc_gv_giao[1]), color=(30, 64, 175))
    draw_smooth_connection(draw, gv_pt, (uc_gv_cham[0] - uc_gv_cham[2], uc_gv_cham[1]), color=(30, 64, 175))

    # Sinh viên connects (Left -> Right into Student & Auth)
    sv_pt = (230, 910)
    draw_smooth_connection(draw, sv_pt, (uc_dangky[0] - uc_dangky[2], uc_dangky[1]), color=(22, 101, 52))
    draw_smooth_connection(draw, sv_pt, (uc_dangnhap[0] - uc_dangnhap[2], uc_dangnhap[1] + 15), color=(22, 101, 52))
    draw_smooth_connection(draw, sv_pt, (uc_sv_vao[0] - uc_sv_vao[2], uc_sv_vao[1]), color=(22, 101, 52))
    draw_smooth_connection(draw, sv_pt, (uc_sv_dash[0] - uc_sv_dash[2], uc_sv_dash[1]), color=(22, 101, 52))
    draw_smooth_connection(draw, sv_pt, (uc_sv_nop[0] - uc_sv_nop[2], uc_sv_nop[1]), color=(22, 101, 52))
    draw_smooth_connection(draw, sv_pt, (uc_sv_ai[0] - uc_sv_ai[2], uc_sv_ai[1]), color=(22, 101, 52))

    # Quản trị viên connects (Right -> Left into Admin & Auth)
    ad_pt = (1620, 480)
    draw_smooth_connection(draw, ad_pt, (uc_hoso[0] + uc_hoso[2], uc_hoso[1]), color=(147, 51, 234))
    draw_smooth_connection(draw, ad_pt, (uc_ad_user[0] + uc_ad_user[2], uc_ad_user[1]), color=(147, 51, 234))
    draw_smooth_connection(draw, ad_pt, (uc_ad_pass[0] + uc_ad_pass[2], uc_ad_pass[1]), color=(147, 51, 234))
    draw_smooth_connection(draw, ad_pt, (uc_ad_token[0] + uc_ad_token[2], uc_ad_token[1]), color=(147, 51, 234))
    draw_smooth_connection(draw, ad_pt, (uc_ad_stat[0] + uc_ad_stat[2], uc_ad_stat[1]), color=(147, 51, 234))

    # Google Gemini AI connects (Right -> Left into AI Use Cases)
    ai_pt = (1615, 910)
    draw_smooth_connection(draw, ai_pt, (uc_gv_ai_grade[0] + uc_gv_ai_grade[2], uc_gv_ai_grade[1]), color=(217, 119, 6), width=2)
    draw_smooth_connection(draw, ai_pt, (uc_sv_ai[0] + uc_sv_ai[2], uc_sv_ai[1]), color=(217, 119, 6), width=2)
    draw_smooth_connection(draw, ai_pt, (uc_ad_token[0] + uc_ad_token[2], uc_ad_token[1] + 15), color=(217, 119, 6), width=2)

    # Footer Notes
    note_y = 1090
    draw_rounded_rect(draw, (sys_x1 + 25, note_y, sys_x2 - 25, note_y + 85), radius=8, fill=(248, 250, 252), outline=(226, 232, 240), width=1)
    draw.text((sys_x1 + 45, note_y + 16), "GHI CHÚ QUY CHUẨN UML & Ý NGHĨA MÀU SẮC:", fill=(30, 41, 59), font=font_rel)
    
    # Legend color pills
    draw_rounded_rect(draw, (sys_x1 + 45, note_y + 45, sys_x1 + 180, note_y + 70), radius=4, fill=(239, 246, 255), outline=(37, 99, 235), width=1)
    draw_centered_text(draw, (sys_x1 + 112, note_y + 57), "Chức năng cơ bản", font=font_badge, fill=(30, 64, 175))

    draw_rounded_rect(draw, (sys_x1 + 195, note_y + 45, sys_x1 + 350, note_y + 70), radius=4, fill=(254, 243, 199), outline=(217, 119, 6), width=1)
    draw_centered_text(draw, (sys_x1 + 272, note_y + 57), "Tính năng AI Gemini", font=font_badge, fill=(180, 83, 9))

    draw.text((sys_x1 + 375, note_y + 50), "• Association (đường liền): Tác nhân được quyền kích hoạt chức năng.", fill=(71, 85, 105), font=font_uc_reg)
    draw.text((sys_x1 + 830, note_y + 50), "• <<include>>: Ca sử dụng bắt buộc kèm theo (Đăng nhập -> Cấp JWT).", fill=(71, 85, 105), font=font_uc_reg)
    draw.text((sys_x1 + 1300, note_y + 50), "• <<extend>>: Mở rộng tùy chọn (AI Grading).", fill=(71, 85, 105), font=font_uc_reg)

    img.save(out_path, quality=95)
    print("Rendered intuitive diagram at:", out_path)

if __name__ == "__main__":
    out_dir = r"C:\Users\DELL\OneDrive\Máy tính\DATN\quanlyhoctap"
    out_file = os.path.join(out_dir, "bieu_do_use_case_truc_quan.png")
    render_intuitive_use_case_diagram(out_file)
    print("Done!")

