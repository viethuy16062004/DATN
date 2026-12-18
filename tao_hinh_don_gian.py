# -*- coding: utf-8 -*-
import os
from PIL import Image, ImageDraw, ImageFont

def draw_rounded_rectangle(draw, xy, corner_radius, fill=None, outline=None, width=2):
    draw.rounded_rectangle(xy, radius=corner_radius, fill=fill, outline=outline, width=width)

def draw_arrow(draw, start, end, color=(50, 70, 100), width=3, arrow_size=12, bidirectional=True):
    import math
    x0, y0 = start
    x1, y1 = end
    draw.line([(x0, y0), (x1, y1)], fill=color, width=width)
    
    # Arrowhead at end
    angle = math.atan2(y1 - y0, x1 - x0)
    p1 = (x1 - arrow_size * math.cos(angle - math.pi / 6), y1 - arrow_size * math.sin(angle - math.pi / 6))
    p2 = (x1 - arrow_size * math.cos(angle + math.pi / 6), y1 - arrow_size * math.sin(angle + math.pi / 6))
    draw.polygon([(x1, y1), p1, p2], fill=color)

    if bidirectional:
        angle_s = math.atan2(y0 - y1, x0 - x1)
        p1_s = (x0 - arrow_size * math.cos(angle_s - math.pi / 6), y0 - arrow_size * math.sin(angle_s - math.pi / 6))
        p2_s = (x0 - arrow_size * math.cos(angle_s + math.pi / 6), y0 - arrow_size * math.sin(angle_s + math.pi / 6))
        draw.polygon([(x0, y0), p1_s, p2_s], fill=color)

def generate_simple_diagram(output_path):
    W, H = 1400, 1100
    img = Image.new("RGB", (W, H), (255, 255, 255))
    draw = ImageDraw.Draw(img)

    font_path = r"C:\Windows\Fonts\segoeui.ttf"
    font_bold_path = r"C:\Windows\Fonts\segoeuib.ttf"
    
    f_title = ImageFont.truetype(font_bold_path, 28)
    f_box_header = ImageFont.truetype(font_bold_path, 20)
    f_sub = ImageFont.truetype(font_path, 16)
    f_proto = ImageFont.truetype(font_bold_path, 15)
    f_tier_title = ImageFont.truetype(font_bold_path, 18)
    f_tier_desc = ImageFont.truetype(font_path, 15)

    # Title
    draw.text((W // 2, 45), "SƠ ĐỒ KIẾN TRÚC ĐA DỊCH VỤ 3 TẦNG (DECOUPLED)", fill=(0, 51, 136), font=f_title, anchor="mm")

    # ================= 1. FRONTEND =================
    fe_y0, fe_y1 = 90, 210
    draw_rounded_rectangle(draw, (200, fe_y0, W - 200, fe_y1), corner_radius=16, fill=(240, 248, 255), outline=(0, 102, 204), width=2)
    draw.text((W // 2, fe_y0 + 35), "1. TẦNG TRÌNH DIỄN (FRONTEND SPA)", fill=(0, 80, 180), font=f_box_header, anchor="mm")
    draw.text((W // 2, fe_y0 + 75), "React 19 • Vite • Tailwind CSS • Giao diện Giảng viên, Sinh viên & Quản trị viên", fill=(60, 80, 110), font=f_sub, anchor="mm")

    # Arrow 1: Between FE and BE
    proto_y = 265
    draw_arrow(draw, (W // 2, fe_y1), (W // 2, proto_y - 20), color=(0, 102, 204), width=3, bidirectional=True)
    draw_rounded_rectangle(draw, (380, proto_y - 18, W - 380, proto_y + 18), corner_radius=10, fill=(245, 247, 250), outline=(180, 195, 215), width=1)
    draw.text((W // 2, proto_y), "RESTful API (HTTP / HTTPS) • JSON • Bảo mật Stateless JWT", fill=(70, 90, 120), font=f_proto, anchor="mm")
    draw_arrow(draw, (W // 2, proto_y + 18), (W // 2, 320), color=(0, 102, 204), width=3, bidirectional=True)

    # ================= 2. BACKEND 3-TIER =================
    be_y0, be_y1 = 320, 800
    draw_rounded_rectangle(draw, (150, be_y0, W - 150, be_y1), corner_radius=20, fill=(255, 255, 255), outline=(0, 51, 136), width=3)
    
    # Backend Tag Title
    draw_rounded_rectangle(draw, (180, be_y0 - 16, 680, be_y0 + 18), corner_radius=8, fill=(0, 51, 136))
    draw.text((430, be_y0 + 1), "2. TẦNG MÁY CHỦ XỬ LÝ (BACKEND - Spring Boot 3 & Java 21)", fill=(255, 255, 255), font=f_sub, anchor="mm")

    # --- TIER 1: CONTROLLER ---
    t1_y0, t1_y1 = be_y0 + 40, be_y0 + 160
    draw_rounded_rectangle(draw, (200, t1_y0, W - 200, t1_y1), corner_radius=14, fill=(243, 249, 255), outline=(170, 205, 245), width=2)
    draw.text((W // 2, t1_y0 + 35), "TẦNG CONTROLLER (Presentation Layer / REST API)", fill=(0, 70, 160), font=f_tier_title, anchor="mm")
    draw.text((W // 2, t1_y0 + 75), "Tiếp nhận yêu cầu HTTP • Kiểm tra hợp lệ dữ liệu (DTO Validation) • Xác thực & Phân quyền JWT", fill=(70, 90, 120), font=f_tier_desc, anchor="mm")

    # Arrow inside BE: T1 -> T2
    arrow_t1_t2 = (t1_y1 + be_y0 + 195) // 2
    draw_arrow(draw, (W // 2, t1_y1), (W // 2, be_y0 + 195), color=(0, 85, 180), width=3, bidirectional=True)

    # --- TIER 2: SERVICE ---
    t2_y0, t2_y1 = be_y0 + 195, be_y0 + 315
    draw_rounded_rectangle(draw, (200, t2_y0, W - 200, t2_y1), corner_radius=14, fill=(255, 250, 240), outline=(235, 195, 140), width=2)
    draw.text((W // 2, t2_y0 + 35), "TẦNG SERVICE (Business Logic Layer)", fill=(180, 80, 0), font=f_tier_title, anchor="mm")
    draw.text((W // 2, t2_y0 + 75), "Xử lý logic nghiệp vụ • Quản lý giao dịch (@Transactional) • Bóc tách file nộp • Điều phối gọi AI", fill=(110, 85, 60), font=f_tier_desc, anchor="mm")

    # Arrow inside BE: T2 -> T3
    draw_arrow(draw, (W // 2, t2_y1), (W // 2, be_y0 + 350), color=(0, 120, 70), width=3, bidirectional=True)

    # --- TIER 3: REPOSITORY ---
    t3_y0, t3_y1 = be_y0 + 350, be_y0 + 455
    draw_rounded_rectangle(draw, (200, t3_y0, W - 200, t3_y1), corner_radius=14, fill=(240, 253, 245), outline=(160, 220, 185), width=2)
    draw.text((W // 2, t3_y0 + 35), "TẦNG REPOSITORY (Data Access Layer - Spring Data JPA & Hibernate)", fill=(0, 120, 60), font=f_tier_title, anchor="mm")
    draw.text((W // 2, t3_y0 + 75), "Trừu tượng hóa truy vấn CSDL • Ánh xạ thực thể ORM • Chống tấn công SQL Injection", fill=(60, 100, 80), font=f_tier_desc, anchor="mm")

    # ================= 3. BOTTOM: DATABASE & AI SERVICE =================
    bot_y0, bot_y1 = 870, 1030

    # Left: Database MySQL
    db_x0, db_x1 = 150, 680
    draw_rounded_rectangle(draw, (db_x0, bot_y0, db_x1, bot_y1), corner_radius=16, fill=(245, 248, 255), outline=(0, 80, 160), width=2)
    draw.text(((db_x0 + db_x1) // 2, bot_y0 + 40), "CƠ SỞ DỮ LIỆU (MySQL 8.0)", fill=(0, 70, 150), font=f_box_header, anchor="mm")
    draw.text(((db_x0 + db_x1) // 2, bot_y0 + 85), "10 bảng chuẩn hóa 3NF • utf8mb4\nLưu trữ tài khoản, lớp học, bài tập, điểm số", fill=(60, 80, 110), font=f_sub, anchor="mm")

    # Right: Gemini AI
    ai_x0, ai_x1 = 720, W - 150
    draw_rounded_rectangle(draw, (ai_x0, bot_y0, ai_x1, bot_y1), corner_radius=16, fill=(253, 245, 255), outline=(130, 40, 180), width=2)
    draw.text(((ai_x0 + ai_x1) // 2, bot_y0 + 40), "TRÍ TUỆ NHÂN TẠO (Google Gemini AI)", fill=(120, 30, 170), font=f_box_header, anchor="mm")
    draw.text(((ai_x0 + ai_x1) // 2, bot_y0 + 85), "Gemini 2.0 / 1.5 Flash API • AI Semantic Grading chấm code\nAI Phân tích học lực lớp • AI Tutor 24/7 & Lộ trình cứu điểm", fill=(90, 60, 110), font=f_sub, anchor="mm")

    # Connector Arrow: Backend Repo -> Database
    draw_arrow(draw, (415, be_y1), (415, bot_y0), color=(0, 80, 160), width=3, bidirectional=True)
    draw.text((430, (be_y1 + bot_y0) // 2), "JDBC / SQL", fill=(0, 70, 150), font=f_proto, anchor="lm")

    # Connector Arrow: Backend Service -> Gemini AI
    draw_arrow(draw, (1085, be_y1), (1085, bot_y0), color=(120, 30, 170), width=3, bidirectional=True)
    draw.text((1100, (be_y1 + bot_y0) // 2), "HTTPS / JSON", fill=(110, 30, 160), font=f_proto, anchor="lm")

    img.save(output_path, "PNG", dpi=(300, 300))
    print(f"Successfully generated simple architecture diagram at: {output_path}")

if __name__ == '__main__':
    generate_simple_diagram(r"c:\Users\DELL\OneDrive\Máy tính\DATN\quanlyhoctap\kien_truc_decoupled_don_gian.png")

