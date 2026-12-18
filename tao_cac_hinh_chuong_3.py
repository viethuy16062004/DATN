# -*- coding: utf-8 -*-
import os
import math
from PIL import Image, ImageDraw, ImageFont

f_bold = r"C:\Windows\Fonts\segoeuib.ttf"
f_reg = r"C:\Windows\Fonts\segoeui.ttf"

font_title = ImageFont.truetype(f_bold, 24)
font_sub = ImageFont.truetype(f_reg, 16)
font_h1 = ImageFont.truetype(f_bold, 18)
font_h2 = ImageFont.truetype(f_bold, 15)
font_text = ImageFont.truetype(f_reg, 13)
font_text_bold = ImageFont.truetype(f_bold, 13)
font_small = ImageFont.truetype(f_reg, 11)
font_small_bold = ImageFont.truetype(f_bold, 11)

def draw_rounded_rect(draw, xy, radius=8, fill=None, outline=None, width=2):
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

def draw_arrow(draw, start, end, color=(37, 99, 235), width=2, arrow_size=9, dashed=False):
    x0, y0 = start
    x1, y1 = end
    if dashed:
        dist = math.hypot(x1 - x0, y1 - y0)
        dots = int(dist / 8)
        for i in range(dots):
            if i % 2 == 0:
                s = (x0 + (x1 - x0) * (i / dots), y0 + (y1 - y0) * (i / dots))
                e = (x0 + (x1 - x0) * ((i + 1) / dots), y0 + (y1 - y0) * ((i + 1) / dots))
                draw.line([s, e], fill=color, width=width)
    else:
        draw.line([(x0, y0), (x1, y1)], fill=color, width=width)
    
    angle = math.atan2(y1 - y0, x1 - x0)
    p1 = (x1 - arrow_size * math.cos(angle - math.pi / 6), y1 - arrow_size * math.sin(angle - math.pi / 6))
    p2 = (x1 - arrow_size * math.cos(angle + math.pi / 6), y1 - arrow_size * math.sin(angle + math.pi / 6))
    draw.polygon([(x1, y1), p1, p2], fill=color)

def draw_stick_man(draw, center_x, center_y, label, color=(30, 64, 175)):
    r = 16
    draw.ellipse((center_x - r, center_y - 45 - r, center_x + r, center_y - 45 + r), outline=color, width=3, fill=(240, 245, 255))
    draw.line([(center_x, center_y - 29), (center_x, center_y + 15)], fill=color, width=3)
    draw.line([(center_x - 25, center_y - 12), (center_x + 25, center_y - 12)], fill=color, width=3)
    draw.line([(center_x, center_y + 15), (center_x - 18, center_y + 45)], fill=color, width=3)
    draw.line([(center_x, center_y + 15), (center_x + 18, center_y + 45)], fill=color, width=3)
    draw_centered_text(draw, (center_x, center_y + 65), label, font=font_h2, fill=color)

# 1. HÌNH 3.1: USE CASE TỔNG QUAN
def gen_hinh_3_1(out_path):
    W, H = 1400, 850
    img = Image.new("RGB", (W, H), (255, 255, 255))
    draw = ImageDraw.Draw(img)

    draw.text((W // 2, 35), "HÌNH 3.1: BIỂU ĐỒ CA SỬ DỤNG (USE CASE) TỔNG QUAN HỆ THỐNG SMART LMS", fill=(15, 23, 42), font=font_title, anchor="mm")
    
    draw_rounded_rect(draw, (320, 80, 1080, 810), radius=12, fill=(248, 250, 252), outline=(148, 163, 184), width=2)
    draw.text((700, 105), "<<Hệ thống Quản lý học tập thông minh Smart LMS>>", fill=(30, 41, 59), font=font_h1, anchor="mm")

    draw_stick_man(draw, 160, 230, "GIẢNG VIÊN\n(Teacher)")
    draw_stick_man(draw, 160, 600, "SINH VIÊN\n(Student)")
    draw_stick_man(draw, 1240, 430, "QUẢN TRỊ VIÊN\n(Admin)")

    use_cases = [
        (1, "Đăng nhập / Đăng ký\n& Cấp JWT", 700, 160, (239, 246, 255), (37, 99, 235)),
        (2, "Quản lý Lớp học\n& Duyệt thành viên", 510, 260, (238, 242, 255), (79, 70, 229)),
        (3, "Giao bài tập đa lớp\n(Đính kèm tài liệu)", 510, 360, (238, 242, 255), (79, 70, 229)),
        (4, "Chấm điểm AI Semantic Grading\n& Đề xuất nhận xét", 510, 460, (254, 243, 199), (217, 119, 6)),
        (5, "Tham gia lớp học\nbằng Mã lớp", 890, 260, (240, 253, 244), (22, 163, 74)),
        (6, "Nộp bài trực tuyến đa định dạng\n(ZIP, DOCX, XLSX, Code)", 700, 560, (240, 253, 244), (22, 163, 74)),
        (7, "Dashboard Lộ trình học tập\n& Cảnh báo trượt môn (<6.0)", 890, 460, (240, 253, 244), (22, 163, 74)),
        (8, "Trợ lý Gia sư ảo AI Tutor 24/7\n(Hỏi đáp & Review code)", 700, 680, (254, 243, 199), (217, 119, 6)),
        (9, "Quản trị Người dùng & Phân quyền\n(RBAC Admin Portal)", 890, 360, (243, 232, 255), (147, 51, 234)),
        (10, "Giám sát Hệ thống, Audit Logs\n& Hạn mức Gemini Token", 700, 770, (243, 232, 255), (147, 51, 234)),
    ]

    for uid, name, cx, cy, bg, border in use_cases:
        rx, ry = 145, 32
        draw.ellipse((cx - rx, cy - ry, cx + rx, cy + ry), fill=bg, outline=border, width=2)
        draw_centered_text(draw, (cx, cy), name, font=font_text_bold, fill=(15, 23, 42))

    teacher_pos = (190, 230)
    for cx, cy in [(700, 160), (510, 260), (510, 360), (510, 460)]:
        draw.line([teacher_pos, (cx - 145, cy)], fill=(37, 99, 235), width=2)
    
    student_pos = (190, 600)
    for cx, cy in [(700, 160), (890, 260), (700, 560), (890, 460), (700, 680)]:
        draw.line([student_pos, (cx - 145 if cx > 300 else cx, cy)], fill=(22, 163, 74), width=2)

    admin_pos = (1210, 430)
    for cx, cy in [(700, 160), (890, 360), (700, 770)]:
        draw.line([admin_pos, (cx + 145, cy)], fill=(147, 51, 234), width=2)

    img.save(out_path, quality=95)
    print("Generated:", out_path)

# 2. HÌNH 3.2: USE CASE CHI TIẾT
def gen_hinh_3_2(out_path):
    W, H = 1400, 780
    img = Image.new("RGB", (W, H), (255, 255, 255))
    draw = ImageDraw.Draw(img)

    draw.text((W // 2, 35), "HÌNH 3.2: BIỂU ĐỒ USE CASE CHI TIẾT PHÂN HỆ GIẢNG VIÊN VÀ SINH VIÊN", fill=(15, 23, 42), font=font_title, anchor="mm")

    draw_rounded_rect(draw, (40, 80, 680, 750), radius=10, fill=(248, 250, 252), outline=(148, 163, 184), width=2)
    draw.text((360, 110), "PHÂN HỆ GIẢNG VIÊN (TEACHER PORTAL)", fill=(30, 64, 175), font=font_h1, anchor="mm")
    draw_stick_man(draw, 110, 380, "GIẢNG VIÊN")

    teacher_ucs = [
        ("Tạo lớp học & Cấp mã tham gia", 380, 170),
        ("Phê duyệt / Từ chối yêu cầu vào lớp", 380, 240),
        ("Giao bài tập Markdown & Hẹn giờ nộp", 380, 310),
        ("Chọn lớp áp dụng bài tập (Đa lớp)", 380, 380),
        ("Tải về & Bóc tách tệp nộp (.zip, .docx)", 380, 450),
        ("Kích hoạt AI Semantic Grading gợi ý điểm", 380, 520),
        ("Chỉnh sửa, xác nhận điểm & nhận xét", 380, 590),
        ("Xem biểu đồ phổ điểm & Xuất kết quả", 380, 660),
    ]
    for text, cx, cy in teacher_ucs:
        draw.ellipse((cx - 150, cy - 25, cx + 150, cy + 25), fill=(239, 246, 255), outline=(37, 99, 235), width=2)
        draw_centered_text(draw, (cx, cy), text, font=font_text_bold, fill=(15, 23, 42))
        draw.line([(150, 380), (cx - 150, cy)], fill=(37, 99, 235), width=2)

    draw_rounded_rect(draw, (720, 80, 1360, 750), radius=10, fill=(248, 250, 252), outline=(148, 163, 184), width=2)
    draw.text((1040, 110), "PHÂN HỆ SINH VIÊN (STUDENT PORTAL)", fill=(22, 101, 52), font=font_h1, anchor="mm")
    draw_stick_man(draw, 1290, 380, "SINH VIÊN")

    student_ucs = [
        ("Nhập mã lớp để gửi yêu cầu tham gia", 1020, 170),
        ("Xem Dashboard lộ trình học tập cá nhân", 1020, 240),
        ("Xem cảnh báo môn học có nguy cơ (<6.0)", 1020, 310),
        ("Nộp bài tập trực tuyến (Kéo thả tệp)", 1020, 380),
        ("Xem điểm số, nhận xét & phân tích lỗi AI", 1020, 450),
        ("Hỏi đáp kiến thức với AI Tutor 24/7", 1020, 520),
        ("Yêu cầu AI Tutor giải thích mã nguồn/lỗi", 1020, 590),
        ("Xem lịch sử nộp bài & tiến độ hoàn thành", 1020, 660),
    ]
    for text, cx, cy in student_ucs:
        draw.ellipse((cx - 150, cy - 25, cx + 150, cy + 25), fill=(240, 253, 244), outline=(22, 163, 74), width=2)
        draw_centered_text(draw, (cx, cy), text, font=font_text_bold, fill=(15, 23, 42))
        draw.line([(1250, 380), (cx + 150, cy)], fill=(22, 163, 74), width=2)

    img.save(out_path, quality=95)
    print("Generated:", out_path)

# 3. HÌNH 3.3: ACTIVITY GIAO BÀI TẬP ĐA LỚP
def gen_hinh_3_3(out_path):
    W, H = 1400, 850
    img = Image.new("RGB", (W, H), (255, 255, 255))
    draw = ImageDraw.Draw(img)

    draw.text((W // 2, 35), "HÌNH 3.3: BIỂU ĐỒ HOẠT ĐỘNG (ACTIVITY DIAGRAM) LUỒNG GIAO BÀI TẬP ĐA LỚP", fill=(15, 23, 42), font=font_title, anchor="mm")

    lanes = [
        ("GIẢNG VIÊN (UI/FRONTEND)", 250, 50, 450),
        ("HỆ THỐNG XỬ LÝ (BACKEND API)", 700, 450, 950),
        ("CƠ SỞ DỮ LIỆU (DATABASE)", 1175, 950, 1350)
    ]
    for name, cx, x1, x2 in lanes:
        draw.rectangle((x1, 70, x2, 820), outline=(203, 213, 225), width=2, fill=(248, 250, 252))
        draw_rounded_rect(draw, (x1 + 10, 80, x2 - 10, 120), radius=6, fill=(224, 231, 255), outline=(99, 102, 241), width=1)
        draw.text((cx, 100), name, fill=(30, 27, 75), font=font_h2, anchor="mm")

    draw.ellipse((250 - 15, 140 - 15, 250 + 15, 140 + 15), fill=(15, 23, 42))
    draw_arrow(draw, (250, 155), (250, 185))

    draw_rounded_rect(draw, (140, 185, 360, 235), radius=8, fill=(255, 255, 255), outline=(37, 99, 235), width=2)
    draw_centered_text(draw, (250, 210), "Mở form 'Giao bài tập mới'", font=font_text_bold, fill=(15, 23, 42))
    draw_arrow(draw, (250, 235), (250, 265))

    draw_rounded_rect(draw, (130, 265, 370, 325), radius=8, fill=(255, 255, 255), outline=(37, 99, 235), width=2)
    draw_centered_text(draw, (250, 295), "Nhập Tiêu đề, Hạn nộp, Điểm\nĐính kèm tệp đề bài & Markdown", font=font_text, fill=(15, 23, 42))
    draw_arrow(draw, (250, 325), (250, 355))

    draw_rounded_rect(draw, (130, 355, 370, 415), radius=8, fill=(255, 255, 255), outline=(37, 99, 235), width=2)
    draw_centered_text(draw, (250, 385), "Chọn danh sách lớp học áp dụng\n(Multi-class Selection)", font=font_text_bold, fill=(15, 23, 42))
    draw_arrow(draw, (370, 385), (560, 385))

    draw_rounded_rect(draw, (560, 355, 840, 415), radius=8, fill=(255, 255, 255), outline=(79, 70, 229), width=2)
    draw_centered_text(draw, (700, 385), "Kiểm tra quyền sở hữu lớp học\nvà tính hợp lệ của hạn nộp", font=font_text, fill=(15, 23, 42))
    draw_arrow(draw, (700, 415), (700, 450))

    draw.polygon([(700, 450), (750, 485), (700, 520), (650, 485)], fill=(254, 243, 199), outline=(217, 119, 6), width=2)
    draw.text((700, 485), "Hợp lệ?", fill=(15, 23, 42), font=font_text_bold, anchor="mm")
    draw_arrow(draw, (650, 485), (250, 485), color=(220, 38, 38))
    draw_arrow(draw, (250, 485), (250, 425), color=(220, 38, 38))
    draw.text((450, 470), "[Không hợp lệ: Báo lỗi]", fill=(220, 38, 38), font=font_small_bold, anchor="mm")

    draw_arrow(draw, (750, 485), (1030, 485))
    draw.text((890, 470), "[Hợp lệ: Tiến hành lưu]", fill=(22, 163, 74), font=font_small_bold, anchor="mm")

    draw_rounded_rect(draw, (1030, 455, 1320, 515), radius=8, fill=(255, 255, 255), outline=(22, 163, 74), width=2)
    draw_centered_text(draw, (1175, 485), "Tạo bản ghi vào bảng `bai_tap`\nKhởi tạo tiến độ cho sinh viên", font=font_text_bold, fill=(15, 23, 42))
    draw_arrow(draw, (1175, 515), (1175, 550))

    draw_rounded_rect(draw, (1030, 550, 1320, 610), radius=8, fill=(255, 255, 255), outline=(22, 163, 74), width=2)
    draw_centered_text(draw, (1175, 580), "Tạo thông báo trong bảng `thong_bao`\ncho toàn bộ sinh viên trong các lớp", font=font_text, fill=(15, 23, 42))
    draw_arrow(draw, (1030, 580), (840, 580))

    draw_rounded_rect(draw, (560, 555, 840, 615), radius=8, fill=(255, 255, 255), outline=(79, 70, 229), width=2)
    draw_centered_text(draw, (700, 585), "Trả về HTTP 201 Created\nvà Danh sách bài tập đã tạo", font=font_text_bold, fill=(15, 23, 42))
    draw_arrow(draw, (560, 585), (370, 585))

    draw_rounded_rect(draw, (140, 555, 370, 615), radius=8, fill=(240, 253, 244), outline=(22, 163, 74), width=2)
    draw_centered_text(draw, (255, 585), "Toast: 'Giao bài tập thành công!'\nCập nhật danh sách bài tập", font=font_text_bold, fill=(22, 101, 52))
    draw_arrow(draw, (255, 615), (255, 660))

    draw.ellipse((255 - 18, 660 - 18, 255 + 18, 660 + 18), outline=(15, 23, 42), width=2, fill=(255, 255, 255))
    draw.ellipse((255 - 12, 660 - 12, 255 + 12, 660 + 12), fill=(15, 23, 42))

    img.save(out_path, quality=95)
    print("Generated:", out_path)

# 4. HÌNH 3.4: ACTIVITY NỘP BÀI
def gen_hinh_3_4(out_path):
    W, H = 1400, 820
    img = Image.new("RGB", (W, H), (255, 255, 255))
    draw = ImageDraw.Draw(img)

    draw.text((W // 2, 35), "HÌNH 3.4: BIỂU ĐỒ HOẠT ĐỘNG (ACTIVITY DIAGRAM) LUỒNG NỘP BÀI VÀ BÓC TÁCH TỆP TIN", fill=(15, 23, 42), font=font_title, anchor="mm")

    lanes = [
        ("SINH VIÊN (WEB CLIENT)", 240, 50, 430),
        ("DỊCH VỤ TỆP TIN & BACKEND", 690, 430, 950),
        ("HỆ THỐNG LƯU TRỮ & DATABASE", 1150, 950, 1350)
    ]
    for name, cx, x1, x2 in lanes:
        draw.rectangle((x1, 70, x2, 790), outline=(203, 213, 225), width=2, fill=(248, 250, 252))
        draw_rounded_rect(draw, (x1 + 10, 80, x2 - 10, 120), radius=6, fill=(220, 252, 231), outline=(22, 163, 74), width=1)
        draw.text((cx, 100), name, fill=(20, 83, 45), font=font_h2, anchor="mm")

    draw.ellipse((240 - 15, 145 - 15, 240 + 15, 145 + 15), fill=(15, 23, 42))
    draw_arrow(draw, (240, 160), (240, 190))

    draw_rounded_rect(draw, (120, 190, 360, 240), radius=8, fill=(255, 255, 255), outline=(22, 163, 74), width=2)
    draw_centered_text(draw, (240, 215), "Chọn bài tập cần làm & xem yêu cầu", font=font_text_bold, fill=(15, 23, 42))
    draw_arrow(draw, (240, 240), (240, 275))

    draw_rounded_rect(draw, (120, 275, 360, 335), radius=8, fill=(255, 255, 255), outline=(22, 163, 74), width=2)
    draw_centered_text(draw, (240, 305), "Kéo thả tệp (.zip, .docx, .py, .java)\nNhập ghi chú nộp bài (nếu có)", font=font_text, fill=(15, 23, 42))
    draw_arrow(draw, (360, 305), (550, 305))

    draw_rounded_rect(draw, (550, 280, 830, 330), radius=8, fill=(255, 255, 255), outline=(37, 99, 235), width=2)
    draw_centered_text(draw, (690, 305), "Kiểm tra định dạng & dung lượng (<=50MB)", font=font_text_bold, fill=(15, 23, 42))
    draw_arrow(draw, (690, 330), (690, 365))

    draw.polygon([(690, 365), (735, 400), (690, 435), (645, 400)], fill=(254, 243, 199), outline=(217, 119, 6), width=2)
    draw.text((690, 400), "Hợp lệ?", fill=(15, 23, 42), font=font_text_bold, anchor="mm")
    draw_arrow(draw, (645, 400), (240, 400), color=(220, 38, 38))
    draw_arrow(draw, (240, 400), (240, 345), color=(220, 38, 38))
    draw.text((440, 385), "[Sai định dạng / Quá dung lượng]", fill=(220, 38, 38), font=font_small_bold, anchor="mm")

    draw_arrow(draw, (735, 400), (1010, 400))
    draw.text((875, 385), "[Hợp lệ]", fill=(22, 163, 74), font=font_small_bold, anchor="mm")

    draw_rounded_rect(draw, (1010, 375, 1290, 435), radius=8, fill=(255, 255, 255), outline=(79, 70, 229), width=2)
    draw_centered_text(draw, (1150, 405), "Lưu tệp vật lý vào thư mục /uploads/\nĐổi tên tệp tránh trùng lặp UUID", font=font_text, fill=(15, 23, 42))
    draw_arrow(draw, (1150, 435), (1150, 465))

    draw_rounded_rect(draw, (1010, 465, 1290, 525), radius=8, fill=(255, 255, 255), outline=(79, 70, 229), width=2)
    draw_centered_text(draw, (1150, 495), "DichVuTepTin tự động giải nén .zip\nĐọc nội dung văn bản & cây thư mục mã nguồn", font=font_text_bold, fill=(15, 23, 42))
    draw_arrow(draw, (1150, 525), (1150, 565))

    draw_rounded_rect(draw, (1010, 565, 1290, 625), radius=8, fill=(255, 255, 255), outline=(22, 163, 74), width=2)
    draw_centered_text(draw, (1150, 595), "Lưu bản ghi vào bảng `bai_nop`\nCập nhật bảng `tien_do` (so_bai_da_nop++)", font=font_text_bold, fill=(15, 23, 42))
    draw_arrow(draw, (1010, 595), (830, 595))

    draw_rounded_rect(draw, (550, 565, 830, 625), radius=8, fill=(255, 255, 255), outline=(37, 99, 235), width=2)
    draw_centered_text(draw, (690, 595), "Trả về trạng thái CHO_CHAM\nvà Thời gian nộp (Đúng hạn / Nộp muộn)", font=font_text, fill=(15, 23, 42))
    draw_arrow(draw, (550, 595), (360, 595))

    draw_rounded_rect(draw, (120, 565, 360, 625), radius=8, fill=(240, 253, 244), outline=(22, 163, 74), width=2)
    draw_centered_text(draw, (240, 595), "Hiển thị Badge 'Đã nộp bài'\nCho phép xem lại / tải lại tệp đã nộp", font=font_text_bold, fill=(20, 83, 45))
    draw_arrow(draw, (240, 625), (240, 670))

    draw.ellipse((240 - 18, 670 - 18, 240 + 18, 670 + 18), outline=(15, 23, 42), width=2, fill=(255, 255, 255))
    draw.ellipse((240 - 12, 670 - 12, 240 + 12, 670 + 12), fill=(15, 23, 42))

    img.save(out_path, quality=95)
    print("Generated:", out_path)

# 5. HÌNH 3.5: ACTIVITY CHẤM ĐIỂM AI
def gen_hinh_3_5(out_path):
    W, H = 1400, 840
    img = Image.new("RGB", (W, H), (255, 255, 255))
    draw = ImageDraw.Draw(img)

    draw.text((W // 2, 35), "HÌNH 3.5: BIỂU ĐỒ HOẠT ĐỘNG (ACTIVITY DIAGRAM) LUỒNG CHẤM ĐIỂM AI SEMANTIC GRADING", fill=(15, 23, 42), font=font_title, anchor="mm")

    lanes = [
        ("GIẢNG VIÊN (TEACHER UI)", 230, 50, 410),
        ("HỆ THỐNG BACKEND & AI GATEWAY", 670, 410, 930),
        ("GOOGLE GEMINI API & CSDL", 1140, 930, 1350)
    ]
    for name, cx, x1, x2 in lanes:
        draw.rectangle((x1, 70, x2, 810), outline=(203, 213, 225), width=2, fill=(248, 250, 252))
        draw_rounded_rect(draw, (x1 + 10, 80, x2 - 10, 120), radius=6, fill=(254, 243, 199), outline=(217, 119, 6), width=1)
        draw.text((cx, 100), name, fill=(120, 53, 15), font=font_h2, anchor="mm")

    draw.ellipse((230 - 15, 145 - 15, 230 + 15, 145 + 15), fill=(15, 23, 42))
    draw_arrow(draw, (230, 160), (230, 190))

    draw_rounded_rect(draw, (110, 190, 350, 240), radius=8, fill=(255, 255, 255), outline=(37, 99, 235), width=2)
    draw_centered_text(draw, (230, 215), "Mở chi tiết bài nộp của sinh viên", font=font_text_bold, fill=(15, 23, 42))
    draw_arrow(draw, (230, 240), (230, 275))

    draw_rounded_rect(draw, (110, 275, 350, 335), radius=8, fill=(254, 243, 199), outline=(217, 119, 6), width=2)
    draw_centered_text(draw, (230, 305), "Nhấn nút 'AI Gợi ý chấm điểm'\n(AI Semantic Grading)", font=font_text_bold, fill=(120, 53, 15))
    draw_arrow(draw, (350, 305), (510, 305))

    draw_rounded_rect(draw, (510, 275, 830, 335), radius=8, fill=(255, 255, 255), outline=(79, 70, 229), width=2)
    draw_centered_text(draw, (670, 305), "Thu thập Đề bài, Tiêu chí chấm (Rubric)\nvà Mã nguồn / Bài làm sinh viên", font=font_text, fill=(15, 23, 42))
    draw_arrow(draw, (670, 335), (670, 365))

    draw_rounded_rect(draw, (510, 365, 830, 425), radius=8, fill=(255, 255, 255), outline=(79, 70, 229), width=2)
    draw_centered_text(draw, (670, 395), "Ghép Prompt theo chuẩn JSON Schema\nGửi POST sang Gemini API", font=font_text_bold, fill=(15, 23, 42))
    draw_arrow(draw, (830, 395), (990, 395))

    draw_rounded_rect(draw, (990, 365, 1310, 425), radius=8, fill=(255, 255, 255), outline=(217, 119, 6), width=2)
    draw_centered_text(draw, (1150, 395), "Gemini đọc hiểu logic code & so khớp rubric\nSinh JSON: diem_de_xuat, nhan_xet, loi_sai", font=font_text_bold, fill=(15, 23, 42))
    draw_arrow(draw, (1150, 425), (1150, 460))

    draw_rounded_rect(draw, (990, 460, 1310, 510), radius=8, fill=(255, 255, 255), outline=(22, 163, 74), width=2)
    draw_centered_text(draw, (1150, 485), "Ghi nhận token & log vào bảng `lich_su_ai`", font=font_text, fill=(15, 23, 42))
    draw_arrow(draw, (990, 485), (830, 485))

    draw_rounded_rect(draw, (510, 460, 830, 520), radius=8, fill=(255, 255, 255), outline=(79, 70, 229), width=2)
    draw_centered_text(draw, (670, 490), "Điền tự động Điểm đề xuất & Nhận xét\nvào các ô nhập liệu của Giảng viên", font=font_text, fill=(15, 23, 42))
    draw_arrow(draw, (510, 490), (350, 490))

    draw_rounded_rect(draw, (110, 460, 350, 520), radius=8, fill=(238, 242, 255), outline=(79, 70, 229), width=2)
    draw_centered_text(draw, (230, 490), "Giảng viên xem xét (Human-in-the-loop)\nĐiều chỉnh điểm / nhận xét (nếu cần)", font=font_text_bold, fill=(30, 27, 75))
    draw_arrow(draw, (230, 520), (230, 560))

    draw_rounded_rect(draw, (110, 560, 350, 610), radius=8, fill=(255, 255, 255), outline=(22, 163, 74), width=2)
    draw_centered_text(draw, (230, 585), "Nhấn 'Lưu & Công bố điểm'", font=font_text_bold, fill=(15, 23, 42))
    draw_arrow(draw, (350, 585), (990, 585))

    draw_rounded_rect(draw, (990, 560, 1310, 620), radius=8, fill=(240, 253, 244), outline=(22, 163, 74), width=2)
    draw_centered_text(draw, (1150, 590), "Lưu `cham_diem`, chuyển trạng thái DA_CHAM\nTính lại `diem_trung_binh` trong bảng `tien_do`", font=font_text_bold, fill=(20, 83, 45))
    draw_arrow(draw, (1150, 620), (1150, 660))

    draw_rounded_rect(draw, (990, 660, 1310, 710), radius=8, fill=(255, 255, 255), outline=(22, 163, 74), width=2)
    draw_centered_text(draw, (1150, 685), "Ghi thông báo kết quả điểm vào `thong_bao`", font=font_text, fill=(15, 23, 42))
    draw_arrow(draw, (990, 685), (230, 685))

    draw.ellipse((230 - 18, 730 - 18, 230 + 18, 730 + 18), outline=(15, 23, 42), width=2, fill=(255, 255, 255))
    draw.ellipse((230 - 12, 730 - 12, 230 + 12, 730 + 12), fill=(15, 23, 42))
    draw_arrow(draw, (230, 685), (230, 712))

    img.save(out_path, quality=95)
    print("Generated:", out_path)

# 6. HÌNH 3.6: SEQUENCE JWT
def gen_hinh_3_6(out_path):
    W, H = 1400, 780
    img = Image.new("RGB", (W, H), (255, 255, 255))
    draw = ImageDraw.Draw(img)

    draw.text((W // 2, 35), "HÌNH 3.6: BIỂU ĐỒ TUẦN TỰ (SEQUENCE DIAGRAM) XÁC THỰC ĐĂNG NHẬP VÀ PHÂN QUYỀN JWT", fill=(15, 23, 42), font=font_title, anchor="mm")

    actors = [
        ("NGƯỜI DÙNG\n(Client React)", 180, (239, 246, 255), (37, 99, 235)),
        ("ĐIỀU KHIỂN XÁC THỰC\n(DieuKhienXacThuc)", 500, (238, 242, 255), (79, 70, 229)),
        ("DỊCH VỤ XÁC THỰC\n(DichVuXacThuc)", 820, (254, 243, 199), (217, 119, 6)),
        ("BỘ LỌC JWT\n(BoLocJwt)", 1080, (240, 253, 244), (22, 163, 74)),
        ("CSDL & CONTEXT\n(MySQL / Security)", 1300, (243, 232, 255), (147, 51, 234))
    ]

    for name, x, bg, border in actors:
        draw_rounded_rect(draw, (x - 85, 75, x + 85, 125), radius=8, fill=bg, outline=border, width=2)
        draw_centered_text(draw, (x, 100), name, font=font_text_bold, fill=(15, 23, 42))
        draw.line([(x, 125), (x, 740)], fill=(203, 213, 225), width=2)

    def draw_activation(x, y1, y2, color):
        draw.rectangle((x - 7, y1, x + 7, y2), fill=color, outline=(71, 85, 105), width=1)

    draw_activation(180, 150, 710, (219, 234, 254))
    draw_activation(500, 160, 380, (224, 231, 255))
    draw_activation(820, 180, 360, (254, 240, 138))
    draw_activation(1300, 200, 280, (233, 213, 255))
    draw_activation(1080, 480, 680, (187, 247, 208))
    draw_activation(1300, 540, 640, (233, 213, 255))

    draw.text((100, 140), "GIAI ĐOẠN 1: ĐĂNG NHẬP VÀ CẤP PHÁT TOKEN", fill=(30, 64, 175), font=font_h2)
    draw_arrow(draw, (180, 165), (500, 165), color=(37, 99, 235))
    draw.text((340, 155), "1. POST /api/xac-thuc/dang-nhap (Email, Password)", fill=(15, 23, 42), font=font_text_bold, anchor="mb")

    draw_arrow(draw, (500, 190), (820, 190), color=(79, 70, 229))
    draw.text((660, 180), "2. xacThuc(dangNhapYeuCau)", fill=(15, 23, 42), font=font_text, anchor="mb")

    draw_arrow(draw, (820, 215), (1300, 215), color=(217, 119, 6))
    draw.text((1060, 205), "3. findByEmail(email) -> nguoi_dung", fill=(15, 23, 42), font=font_text, anchor="mb")

    draw_arrow(draw, (1300, 250), (820, 250), color=(147, 51, 234), dashed=True)
    draw.text((1060, 240), "4. Trả về thông tin NguoiDung (Hash BCrypt, VaiTro)", fill=(15, 23, 42), font=font_text, anchor="mb")

    draw.line([(820, 275), (860, 275), (860, 310), (820, 310)], fill=(217, 119, 6), width=2)
    draw_arrow(draw, (860, 310), (820, 310), color=(217, 119, 6))
    draw.text((870, 292), "5. Đối chiếu mật khẩu BCrypt & Sinh JWT Token (HMAC-SHA256)", fill=(120, 53, 15), font=font_text_bold, anchor="lm")

    draw_arrow(draw, (820, 335), (500, 335), color=(79, 70, 229), dashed=True)
    draw.text((660, 325), "6. XacThucPhanHoi (token, hoTen, vaiTro)", fill=(15, 23, 42), font=font_text, anchor="mb")

    draw_arrow(draw, (500, 365), (180, 365), color=(37, 99, 235), dashed=True)
    draw.text((340, 355), "7. HTTP 200 OK: Lưu token vào LocalStorage", fill=(22, 101, 52), font=font_text_bold, anchor="mb")

    draw.line([(60, 420), (1340, 420)], fill=(203, 213, 225), width=1)
    draw.text((100, 435), "GIAI ĐOẠN 2: TRUY CẬP TÀI NGUYÊN BẢO VỆ (STATELESS REQUEST VỚI BEARER TOKEN)", fill=(30, 64, 175), font=font_h2)

    draw_arrow(draw, (180, 485), (1080, 485), color=(37, 99, 235))
    draw.text((630, 475), "8. GET /api/giang-vien/lop-hoc (Header: Authorization: Bearer <JWT>)", fill=(15, 23, 42), font=font_text_bold, anchor="mb")

    draw.line([(1080, 505), (1120, 505), (1120, 535), (1080, 535)], fill=(22, 163, 74), width=2)
    draw_arrow(draw, (1120, 535), (1080, 535), color=(22, 163, 74))
    draw.text((1130, 520), "9. Giải mã JWT, kiểm tra chữ ký & hạn exp", fill=(20, 83, 45), font=font_text, anchor="lm")

    draw_arrow(draw, (1080, 560), (1300, 560), color=(22, 163, 74))
    draw.text((1190, 550), "10. Nạp Authentication vào SecurityContext", fill=(15, 23, 42), font=font_text, anchor="mb")

    draw_arrow(draw, (1300, 610), (1080, 610), color=(147, 51, 234), dashed=True)
    draw.text((1190, 600), "11. Thực thi truy vấn dữ liệu theo phân quyền", fill=(15, 23, 42), font=font_text, anchor="mb")

    draw_arrow(draw, (1080, 660), (180, 660), color=(37, 99, 235), dashed=True)
    draw.text((630, 650), "12. HTTP 200 OK: Trả về danh sách lớp học của Giảng viên", fill=(22, 101, 52), font=font_text_bold, anchor="mb")

    img.save(out_path, quality=95)
    print("Generated:", out_path)

# 7. HÌNH 3.7: SEQUENCE AI SEMANTIC GRADING
def gen_hinh_3_7(out_path):
    W, H = 1400, 780
    img = Image.new("RGB", (W, H), (255, 255, 255))
    draw = ImageDraw.Draw(img)

    draw.text((W // 2, 35), "HÌNH 3.7: BIỂU ĐỒ TUẦN TỰ (SEQUENCE DIAGRAM) QUY TRÌNH CHẤM ĐIỂM AI SEMANTIC GRADING", fill=(15, 23, 42), font=font_title, anchor="mm")

    actors = [
        ("GIẢNG VIÊN\n(React UI)", 160, (239, 246, 255), (37, 99, 235)),
        ("ĐIỀU KHIỂN CHẤM ĐIỂM\n(DieuKhienChamDiem)", 450, (238, 242, 255), (79, 70, 229)),
        ("DỊCH VỤ AI\n(DichVuAi)", 750, (254, 243, 199), (217, 119, 6)),
        ("AI GATEWAY\n(Node.js / Express)", 1050, (255, 237, 213), (234, 88, 12)),
        ("GOOGLE GEMINI API\n(gemini-2.5-flash)", 1300, (240, 253, 244), (22, 163, 74))
    ]

    for name, x, bg, border in actors:
        draw_rounded_rect(draw, (x - 85, 75, x + 85, 125), radius=8, fill=bg, outline=border, width=2)
        draw_centered_text(draw, (x, 100), name, font=font_text_bold, fill=(15, 23, 42))
        draw.line([(x, 125), (x, 740)], fill=(203, 213, 225), width=2)

    def draw_activation(x, y1, y2, color):
        draw.rectangle((x - 7, y1, x + 7, y2), fill=color, outline=(71, 85, 105), width=1)

    draw_activation(160, 150, 710, (219, 234, 254))
    draw_activation(450, 160, 680, (224, 231, 255))
    draw_activation(750, 200, 520, (254, 240, 138))
    draw_activation(1050, 240, 480, (254, 215, 170))
    draw_activation(1300, 280, 440, (187, 247, 208))

    draw_arrow(draw, (160, 170), (450, 170), color=(37, 99, 235))
    draw.text((305, 160), "1. POST /api/giang-vien/cham-diem/goi-y-ai (baiNopId)", fill=(15, 23, 42), font=font_text_bold, anchor="mb")

    draw_arrow(draw, (450, 205), (750, 205), color=(79, 70, 229))
    draw.text((600, 195), "2. goiYChamDiem(baiTap, baiNop, tieuChi)", fill=(15, 23, 42), font=font_text, anchor="mb")

    draw_arrow(draw, (750, 245), (1050, 245), color=(217, 119, 6))
    draw.text((900, 235), "3. POST /ai/grade-submission (Prompt + Rubric + Code)", fill=(15, 23, 42), font=font_text_bold, anchor="mb")

    draw_arrow(draw, (1050, 285), (1300, 285), color=(234, 88, 12))
    draw.text((1175, 275), "4. generateContent(model='gemini-2.5-flash')", fill=(15, 23, 42), font=font_text, anchor="mb")

    draw.line([(1300, 310), (1340, 310), (1340, 350), (1300, 350)], fill=(22, 163, 74), width=2)
    draw_arrow(draw, (1340, 350), (1300, 350), color=(22, 163, 74))
    draw.text((1350, 330), "5. Đọc hiểu AST mã nguồn\n& So khớp Rubric chấm điểm", fill=(20, 83, 45), font=font_text, anchor="lm")

    draw_arrow(draw, (1300, 380), (1050, 380), color=(22, 163, 74), dashed=True)
    draw.text((1175, 370), "6. JSON: {diemSo: 8.5, nhanXet, loiSai: [...] }", fill=(15, 23, 42), font=font_text_bold, anchor="mb")

    draw_arrow(draw, (1050, 420), (750, 420), color=(234, 88, 12), dashed=True)
    draw.text((900, 410), "7. Trả về cấu trúc phản hồi chuẩn hóa", fill=(15, 23, 42), font=font_text, anchor="mb")

    draw.line([(750, 445), (790, 445), (790, 480), (750, 480)], fill=(217, 119, 6), width=2)
    draw_arrow(draw, (790, 480), (750, 480), color=(217, 119, 6))
    draw.text((800, 462), "8. Lưu nhật ký suy luận vào bảng `lich_su_ai`", fill=(120, 53, 15), font=font_text, anchor="lm")

    draw_arrow(draw, (750, 505), (450, 505), color=(79, 70, 229), dashed=True)
    draw.text((600, 495), "9. AiPhanHoi (diemGoiY, danhGiaChiTiet)", fill=(15, 23, 42), font=font_text, anchor="mb")

    draw_arrow(draw, (450, 535), (160, 535), color=(37, 99, 235), dashed=True)
    draw.text((305, 525), "10. Hiển thị gợi ý điểm & Phân tích lỗi lên UI", fill=(22, 101, 52), font=font_text_bold, anchor="mb")

    draw_arrow(draw, (160, 610), (450, 610), color=(37, 99, 235))
    draw.text((305, 600), "11. POST /api/giang-vien/cham-diem/xac-nhan (diemChinhThuc, nhanXet)", fill=(15, 23, 42), font=font_text_bold, anchor="mb")

    draw_arrow(draw, (450, 660), (160, 660), color=(37, 99, 235), dashed=True)
    draw.text((305, 650), "12. HTTP 200: Đã cập nhật `cham_diem`, `tien_do` & gửi thông báo", fill=(22, 101, 52), font=font_text_bold, anchor="mb")

    img.save(out_path, quality=95)
    print("Generated:", out_path)

# 8. HÌNH 3.8: SEQUENCE AI TUTOR
def gen_hinh_3_8(out_path):
    W, H = 1400, 750
    img = Image.new("RGB", (W, H), (255, 255, 255))
    draw = ImageDraw.Draw(img)

    draw.text((W // 2, 35), "HÌNH 3.8: BIỂU ĐỒ TUẦN TỰ (SEQUENCE DIAGRAM) TRỢ LÝ GIA SƯ ẢO AI TUTOR 24/7", fill=(15, 23, 42), font=font_title, anchor="mm")

    actors = [
        ("SINH VIÊN\n(React Chat UI)", 180, (240, 253, 244), (22, 163, 74)),
        ("ĐIỀU KHIỂN AI\n(DieuKhienAi)", 500, (238, 242, 255), (79, 70, 229)),
        ("DỊCH VỤ AI TUTOR\n(DichVuAi / GeminiDichVu)", 820, (254, 243, 199), (217, 119, 6)),
        ("CƠ SỞ DỮ LIỆU\n(lich_su_ai)", 1080, (243, 232, 255), (147, 51, 234)),
        ("GOOGLE GEMINI API\n(gemini-2.5-flash)", 1300, (254, 240, 138), (202, 138, 4))
    ]

    for name, x, bg, border in actors:
        draw_rounded_rect(draw, (x - 85, 75, x + 85, 125), radius=8, fill=bg, outline=border, width=2)
        draw_centered_text(draw, (x, 100), name, font=font_text_bold, fill=(15, 23, 42))
        draw.line([(x, 125), (x, 710)], fill=(203, 213, 225), width=2)

    def draw_activation(x, y1, y2, color):
        draw.rectangle((x - 7, y1, x + 7, y2), fill=color, outline=(71, 85, 105), width=1)

    draw_activation(180, 150, 680, (187, 247, 208))
    draw_activation(500, 160, 640, (224, 231, 255))
    draw_activation(820, 190, 600, (254, 240, 138))
    draw_activation(1080, 230, 310, (233, 213, 255))
    draw_activation(1300, 370, 480, (254, 240, 138))
    draw_activation(1080, 520, 580, (233, 213, 255))

    draw_arrow(draw, (180, 165), (500, 165), color=(22, 163, 74))
    draw.text((340, 155), "1. POST /api/ai/chat (noiDung, maLop, baiTapId)", fill=(15, 23, 42), font=font_text_bold, anchor="mb")

    draw_arrow(draw, (500, 195), (820, 195), color=(79, 70, 229))
    draw.text((660, 185), "2. xuLyHoiDapAiTutor(yeuCau)", fill=(15, 23, 42), font=font_text, anchor="mb")

    draw_arrow(draw, (820, 235), (1080, 235), color=(217, 119, 6))
    draw.text((950, 225), "3. Truy vấn ngữ cảnh bài học & Lịch sử trao đổi gần nhất", fill=(15, 23, 42), font=font_text, anchor="mb")

    draw_arrow(draw, (1080, 280), (820, 280), color=(147, 51, 234), dashed=True)
    draw.text((950, 270), "4. Trả về bối cảnh đề bài & đoạn hội thoại trước", fill=(15, 23, 42), font=font_text, anchor="mb")

    draw.line([(820, 310), (860, 310), (860, 345), (820, 345)], fill=(217, 119, 6), width=2)
    draw_arrow(draw, (860, 345), (820, 345), color=(217, 119, 6))
    draw.text((870, 328), "5. System Prompt: Đóng vai Gia sư sư phạm, hướng dẫn tư duy", fill=(120, 53, 15), font=font_text_bold, anchor="lm")

    draw_arrow(draw, (820, 375), (1300, 375), color=(217, 119, 6))
    draw.text((1060, 365), "6. generateContent(SystemPrompt + UserQuery)", fill=(15, 23, 42), font=font_text_bold, anchor="mb")

    draw.line([(1300, 395), (1340, 395), (1340, 430), (1300, 430)], fill=(202, 138, 4), width=2)
    draw_arrow(draw, (1340, 430), (1300, 430), color=(202, 138, 4))
    draw.text((1350, 412), "7. Sinh giải thích gợi mở\n& Code snippet minh họa", fill=(120, 53, 15), font=font_text, anchor="lm")

    draw_arrow(draw, (1300, 465), (820, 465), color=(202, 138, 4), dashed=True)
    draw.text((1060, 455), "8. Trả về câu trả lời định dạng Markdown", fill=(15, 23, 42), font=font_text_bold, anchor="mb")

    draw_arrow(draw, (820, 525), (1080, 525), color=(217, 119, 6))
    draw.text((950, 515), "9. Lưu {cauHoi, cauTraLoi, token} vào `lich_su_ai`", fill=(15, 23, 42), font=font_text, anchor="mb")

    draw_arrow(draw, (820, 570), (500, 570), color=(79, 70, 229), dashed=True)
    draw.text((660, 560), "10. AiPhanHoi (traLoiMarkdown, thoiGian)", fill=(15, 23, 42), font=font_text, anchor="mb")

    draw_arrow(draw, (500, 620), (180, 620), color=(22, 163, 74), dashed=True)
    draw.text((340, 610), "11. Render câu trả lời định dạng cú pháp mã & công thức toán", fill=(20, 83, 45), font=font_text_bold, anchor="mb")

    img.save(out_path, quality=95)
    print("Generated:", out_path)

# 9. HÌNH 3.9: ERD DATABASE
def gen_hinh_3_9(out_path):
    W, H = 1500, 1000
    img = Image.new("RGB", (W, H), (255, 255, 255))
    draw = ImageDraw.Draw(img)

    draw.text((W // 2, 35), "HÌNH 3.9: LƯỢC ĐỒ THỰC THỂ LIÊN KẾT (ERD) CƠ SỞ DỮ LIỆU SMART LMS", fill=(15, 23, 42), font=font_title, anchor="mm")

    def draw_entity(x, y, w, h, table_name, pk_cols, fk_cols, normal_cols, header_color=(37, 99, 235)):
        draw_rounded_rect(draw, (x, y, x + w, y + h), radius=8, fill=(255, 255, 255), outline=header_color, width=2)
        draw_rounded_rect(draw, (x, y, x + w, y + 36), radius=8, fill=header_color, outline=header_color, width=1)
        draw.rectangle((x, y + 20, x + w, y + 36), fill=header_color)
        draw.text((x + w // 2, y + 18), table_name, fill=(255, 255, 255), font=font_h2, anchor="mm")
        
        cy = y + 48
        for col, dtype in pk_cols:
            draw.text((x + 12, cy), "PK  " + col, fill=(180, 83, 9), font=font_small_bold)
            draw.text((x + w - 12, cy), dtype, fill=(100, 116, 139), font=font_small, anchor="rt")
            cy += 20
        for col, dtype in fk_cols:
            draw.text((x + 12, cy), "FK  " + col, fill=(37, 99, 235), font=font_small_bold)
            draw.text((x + w - 12, cy), dtype, fill=(100, 116, 139), font=font_small, anchor="rt")
            cy += 20
        for col, dtype in normal_cols:
            draw.text((x + 12, cy), "    " + col, fill=(15, 23, 42), font=font_small)
            draw.text((x + w - 12, cy), dtype, fill=(100, 116, 139), font=font_small, anchor="rt")
            cy += 20

    # Tables
    draw_entity(60, 280, 260, 270, "nguoi_dung",
                [("id", "BIGINT AUTO_INC")],
                [],
                [("email", "VARCHAR(100) UNIQUE"),
                 ("mat_khau", "VARCHAR(255)"),
                 ("ho_ten", "VARCHAR(100)"),
                 ("vai_tro", "VARCHAR(30)"),
                 ("anh_dai_dien", "VARCHAR(500)"),
                 ("so_dien_thoai", "VARCHAR(20)"),
                 ("gioi_tinh", "VARCHAR(20)"),
                 ("ngay_tao", "DATETIME")],
                (30, 64, 175))

    draw_entity(420, 280, 250, 230, "lop_hoc",
                [("id", "BIGINT AUTO_INC")],
                [("giao_vien_id", "BIGINT")],
                [("ten_lop", "VARCHAR(150)"),
                 ("mo_ta", "TEXT"),
                 ("ma_lop", "VARCHAR(20) UNIQUE"),
                 ("anh_bia", "VARCHAR(255)"),
                 ("cho_phep_ma_lop", "BOOLEAN"),
                 ("ngay_tao", "DATETIME")],
                (79, 70, 229))

    draw_entity(240, 620, 250, 180, "thanh_vien_lop_hoc",
                [("id", "BIGINT AUTO_INC")],
                [("sinh_vien_id", "BIGINT"),
                 ("lop_hoc_id", "BIGINT")],
                [("ngay_tham_gia", "DATETIME"),
                 ("trang_thai", "VARCHAR(30)")],
                (2, 132, 199))

    draw_entity(540, 620, 250, 190, "yeu_cau_tham_gia",
                [("id", "BIGINT AUTO_INC")],
                [("sinh_vien_id", "BIGINT"),
                 ("lop_hoc_id", "BIGINT")],
                [("trang_thai", "VARCHAR(30)"),
                 ("ngay_gui", "DATETIME"),
                 ("ngay_duyet", "DATETIME")],
                (2, 132, 199))

    draw_entity(780, 280, 250, 230, "bai_tap",
                [("id", "BIGINT AUTO_INC")],
                [("lop_hoc_id", "BIGINT")],
                [("tieu_de", "VARCHAR(200)"),
                 ("noi_dung", "TEXT"),
                 ("han_nop", "DATETIME"),
                 ("diem_toi_da", "DOUBLE"),
                 ("tep_dinh_kem", "VARCHAR(500)"),
                 ("ngay_tao", "DATETIME")],
                (217, 119, 6))

    draw_entity(1140, 280, 270, 240, "bai_nop",
                [("id", "BIGINT AUTO_INC")],
                [("bai_tap_id", "BIGINT"),
                 ("sinh_vien_id", "BIGINT")],
                [("noi_dung", "TEXT"),
                 ("tep_nop", "VARCHAR(500)"),
                 ("ngay_nop", "DATETIME"),
                 ("trang_thai", "VARCHAR(30)")],
                (22, 163, 74))

    draw_entity(1140, 600, 270, 250, "cham_diem",
                [("id", "BIGINT AUTO_INC")],
                [("bai_nop_id", "BIGINT UNIQUE"),
                 ("giao_vien_id", "BIGINT")],
                [("diem_so", "DOUBLE"),
                 ("nhan_xet", "TEXT"),
                 ("chi_tiet_tieu_chi", "TEXT"),
                 ("danh_gia_nang_luc", "TEXT"),
                 ("ke_hoach_hoc_tap", "LONGTEXT"),
                 ("ngay_cham", "DATETIME")],
                (185, 28, 28))

    draw_entity(850, 600, 250, 230, "tien_do",
                [("id", "BIGINT AUTO_INC")],
                [("sinh_vien_id", "BIGINT"),
                 ("lop_hoc_id", "BIGINT")],
                [("tong_bai_tap", "INT"),
                 ("so_bai_da_nop", "INT"),
                 ("so_bai_da_cham", "INT"),
                 ("diem_trung_binh", "DOUBLE"),
                 ("phan_tram_hoan_thanh", "DOUBLE"),
                 ("ngay_cap_nhat", "DATETIME")],
                (13, 148, 136))

    draw_entity(420, 80, 250, 180, "thong_bao",
                [("id", "BIGINT AUTO_INC")],
                [("nguoi_nhan_id", "BIGINT")],
                [("tieu_de", "VARCHAR(200)"),
                 ("noi_dung", "TEXT"),
                 ("da_doc", "BOOLEAN"),
                 ("loai_thong_bao", "VARCHAR(50)"),
                 ("lien_ket", "VARCHAR(255)"),
                 ("ngay_tao", "DATETIME")],
                (147, 51, 234))

    draw_entity(60, 80, 260, 180, "lich_su_ai",
                [("id", "BIGINT AUTO_INC")],
                [("nguoi_dung_id", "BIGINT")],
                [("chuc_nang", "VARCHAR(50)"),
                 ("cau_hoi_dau_vao", "LONGTEXT"),
                 ("ket_qua_ai", "LONGTEXT"),
                 ("ngay_tao", "DATETIME")],
                (234, 88, 12))

    def draw_rel(x1, y1, x2, y2, label1="1", label2="N", color=(100, 116, 139)):
        draw.line([(x1, y1), (x2, y2)], fill=color, width=2)
        draw.text((x1 + 6, y1 - 12), label1, fill=(220, 38, 38), font=font_small_bold)
        draw.text((x2 - 16, y2 - 12), label2, fill=(220, 38, 38), font=font_small_bold)

    draw_rel(320, 350, 420, 350, "1", "N")
    draw_rel(670, 350, 780, 350, "1", "N")
    draw_rel(1030, 350, 1140, 350, "1", "N")
    draw_rel(1275, 520, 1275, 600, "1", "1")
    draw_rel(180, 280, 180, 260, "1", "N")

    draw.line([(320, 320), (370, 320), (370, 160), (420, 160)], fill=(100, 116, 139), width=2)
    draw.text((325, 305), "1", fill=(220, 38, 38), font=font_small_bold)
    draw.text((400, 145), "N", fill=(220, 38, 38), font=font_small_bold)

    draw_rounded_rect(draw, (60, 860, 1410, 930), radius=6, fill=(241, 245, 249), outline=(203, 213, 225), width=1)
    draw.text((80, 875), "GHI CHÚ QUAN HỆ CƠ SỞ DỮ LIỆU SMART LMS:", fill=(30, 41, 59), font=font_text_bold)
    draw.text((80, 898), "• nguoi_dung - lop_hoc (1 - N): Một giảng viên quản lý nhiều lớp học.   • lop_hoc - bai_tap (1 - N): Một lớp có nhiều bài tập được giao.", fill=(71, 85, 105), font=font_small)
    draw.text((80, 915), "• bai_tap - bai_nop (1 - N): Nhiều sinh viên nộp bài cho 1 bài tập.    • bai_nop - cham_diem (1 - 1): Mỗi bài nộp có duy nhất một kết quả chấm điểm.", fill=(71, 85, 105), font=font_small)

    img.save(out_path, quality=95)
    print("Generated:", out_path)

# 10. HÌNH 3.10: DESIGN SYSTEM COLORS
def gen_hinh_3_10(out_path):
    W, H = 1400, 800
    img = Image.new("RGB", (W, H), (255, 255, 255))
    draw = ImageDraw.Draw(img)

    draw.text((W // 2, 35), "HÌNH 3.10: HỆ THỐNG DESIGN SYSTEM VÀ BẢNG MÃ MÀU GIAO DIỆN SMART LMS", fill=(15, 23, 42), font=font_title, anchor="mm")

    draw_rounded_rect(draw, (50, 75, 1350, 240), radius=10, fill=(248, 250, 252), outline=(203, 213, 225), width=2)
    draw.text((70, 95), "1. BẢNG MÀU CHỦ ĐẠO THƯƠNG HIỆU (BRAND PALETTE - TAILWIND BLUE)", fill=(30, 58, 138), font=font_h1)

    brand_shades = [
        ("Brand 50", "#eff6ff", (239, 246, 255), (30, 58, 138)),
        ("Brand 100", "#dbeafe", (219, 234, 254), (30, 58, 138)),
        ("Brand 300", "#93c5fd", (147, 197, 253), (30, 58, 138)),
        ("Brand 500", "#3b82f6", (59, 130, 246), (255, 255, 255)),
        ("Brand 600", "#2563eb", (37, 99, 235), (255, 255, 255)),
        ("Brand 700", "#1d4ed8", (29, 78, 216), (255, 255, 255)),
        ("Brand 900", "#1e3a8a", (30, 58, 138), (255, 255, 255)),
    ]
    sw_w, sw_h = 160, 85
    start_x = 75
    for name, hex_code, rgb, text_col in brand_shades:
        draw_rounded_rect(draw, (start_x, 125, start_x + sw_w, 125 + sw_h), radius=8, fill=rgb, outline=(203, 213, 225), width=1)
        draw.text((start_x + sw_w // 2, 125 + 28), name, fill=text_col, font=font_h2, anchor="mm")
        draw.text((start_x + sw_w // 2, 125 + 56), hex_code, fill=text_col, font=font_text_bold, anchor="mm")
        start_x += sw_w + 17

    draw_rounded_rect(draw, (50, 260, 1350, 430), radius=10, fill=(248, 250, 252), outline=(203, 213, 225), width=2)
    draw.text((70, 280), "2. MÀU TRẠNG THÁI NGHIỆP VỤ & TÍN HIỆU PHẢN HỒI (SEMANTIC STATUS COLORS)", fill=(30, 41, 59), font=font_h1)

    semantic_colors = [
        ("Success / Đã nộp", "Emerald 600\n#16a34a", (22, 163, 74), (255, 255, 255)),
        ("Warning / AI Tutor", "Amber 500\n#f59e0b", (245, 158, 11), (255, 255, 255)),
        ("Danger / Quá hạn", "Rose 600\n#e11d48", (225, 29, 72), (255, 255, 255)),
        ("Info / Chờ chấm", "Sky 500\n#0ea5e9", (14, 165, 233), (255, 255, 255)),
        ("Background", "Slate 50\n#f8fafc", (248, 250, 252), (15, 23, 42)),
        ("Text Heading", "Slate 900\n#0f172a", (15, 23, 42), (255, 255, 255)),
    ]
    sw_w = 190
    start_x = 75
    for name, hex_code, rgb, text_col in semantic_colors:
        draw_rounded_rect(draw, (start_x, 315, start_x + sw_w, 315 + sw_h), radius=8, fill=rgb, outline=(148, 163, 184), width=1)
        draw.text((start_x + sw_w // 2, 315 + 25), name, fill=text_col, font=font_text_bold, anchor="mm")
        draw_centered_text(draw, (start_x + sw_w // 2, 315 + 55), hex_code, font=font_small_bold, fill=text_col)
        start_x += sw_w + 22

    draw_rounded_rect(draw, (50, 450, 1350, 750), radius=10, fill=(248, 250, 252), outline=(203, 213, 225), width=2)
    draw.text((70, 475), "3. QUY CHUẨN TYPOGRAPHY, BUTTONS & GLASSMORPHISM CARD", fill=(30, 41, 59), font=font_h1)

    draw_rounded_rect(draw, (80, 510, 680, 725), radius=8, fill=(255, 255, 255), outline=(226, 232, 240), width=1)
    draw.text((100, 530), "Typography: Phông chữ chuẩn Inter / System Sans-serif", fill=(30, 64, 175), font=font_h2)
    draw.text((100, 565), "• Heading 1 (24px - Bold): Tiêu đề trang, Dashboard, Thống kê", fill=(15, 23, 42), font=font_text)
    draw.text((100, 595), "• Heading 2 (18px - SemiBold): Tiêu đề Module, Card, Modal Header", fill=(15, 23, 42), font=font_text)
    draw.text((100, 625), "• Body Text (14px - Regular): Nội dung văn bản, mô tả bài học, đề bài", fill=(15, 23, 42), font=font_text)
    draw.text((100, 655), "• Caption / Meta (12px - Medium): Ngày nộp, sĩ số lớp, badge trạng thái", fill=(15, 23, 42), font=font_text)
    draw.text((100, 685), "• Code / Markdown (13px - JetBrains Mono): Khối mã nguồn nộp bài, JSON", fill=(15, 23, 42), font=font_text)

    draw_rounded_rect(draw, (720, 510, 1320, 725), radius=8, fill=(255, 255, 255), outline=(226, 232, 240), width=1)
    draw.text((740, 530), "Thành phần giao diện (UI Components Standard)", fill=(30, 64, 175), font=font_h2)

    draw_rounded_rect(draw, (740, 565, 920, 605), radius=6, fill=(37, 99, 235))
    draw.text((830, 585), "Lưu & Giao bài", fill=(255, 255, 255), font=font_text_bold, anchor="mm")

    draw_rounded_rect(draw, (940, 565, 1140, 605), radius=6, fill=(245, 158, 11))
    draw.text((1040, 585), "✨ AI Gợi ý chấm", fill=(255, 255, 255), font=font_text_bold, anchor="mm")

    draw_rounded_rect(draw, (1160, 565, 1300, 605), radius=6, fill=(225, 29, 72))
    draw.text((1230, 585), "Xóa bài", fill=(255, 255, 255), font=font_text_bold, anchor="mm")

    draw_rounded_rect(draw, (740, 625, 1300, 710), radius=8, fill=(248, 250, 252), outline=(191, 219, 254), width=2)
    draw.text((760, 645), "Card Lớp học: LẬP TRÌNH WEB NÂNG CAO - IT002 (45 SV)", fill=(30, 58, 138), font=font_h2)
    draw.text((760, 675), "Hạn nộp bài gần nhất: 23:59 Chủ Nhật • Tiến độ nộp bài: 38/45 SV (84.4%)", fill=(71, 85, 105), font=font_small)
    draw_rounded_rect(draw, (1180, 640, 1285, 665), radius=4, fill=(220, 252, 231))
    draw.text((1232, 652), "Đang mở", fill=(22, 101, 52), font=font_small_bold, anchor="mm")

    img.save(out_path, quality=95)
    print("Generated:", out_path)

if __name__ == "__main__":
    out_dir = r"C:\Users\DELL\OneDrive\Máy tính\DATN\quanlyhoctap"
    gen_hinh_3_1(os.path.join(out_dir, "hinh_3_1_use_case_tong_quan.png"))
    gen_hinh_3_2(os.path.join(out_dir, "hinh_3_2_use_case_chi_tiet.png"))
    gen_hinh_3_3(os.path.join(out_dir, "hinh_3_3_activity_giao_bai_tap.png"))
    gen_hinh_3_4(os.path.join(out_dir, "hinh_3_4_activity_nop_bai.png"))
    gen_hinh_3_5(os.path.join(out_dir, "hinh_3_5_activity_cham_diem_ai.png"))
    gen_hinh_3_6(os.path.join(out_dir, "hinh_3_6_sequence_xac_thuc_jwt.png"))
    gen_hinh_3_7(os.path.join(out_dir, "hinh_3_7_sequence_cham_diem_ai.png"))
    gen_hinh_3_8(os.path.join(out_dir, "hinh_3_8_sequence_ai_tutor.png"))
    gen_hinh_3_9(os.path.join(out_dir, "hinh_3_9_erd_database.png"))
    gen_hinh_3_10(os.path.join(out_dir, "hinh_3_10_design_system_colors.png"))
    print("DONE ALL 10 DIAGRAMS!")
