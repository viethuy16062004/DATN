# -*- coding: utf-8 -*-
import os
from PIL import Image, ImageDraw, ImageFont

def draw_rounded_rectangle(draw, xy, corner_radius, fill=None, outline=None, width=2):
    draw.rounded_rectangle(xy, radius=corner_radius, fill=fill, outline=outline, width=width)

def draw_arrow(draw, start, end, color=(0, 102, 204), width=3, arrow_size=10, bidirectional=False):
    import math
    x0, y0 = start
    x1, y1 = end
    draw.line([(x0, y0), (x1, y1)], fill=color, width=width)
    angle = math.atan2(y1 - y0, x1 - x0)
    p1 = (x1 - arrow_size * math.cos(angle - math.pi / 6), y1 - arrow_size * math.sin(angle - math.pi / 6))
    p2 = (x1 - arrow_size * math.cos(angle + math.pi / 6), y1 - arrow_size * math.sin(angle + math.pi / 6))
    draw.polygon([(x1, y1), p1, p2], fill=color)

    if bidirectional:
        angle_s = math.atan2(y0 - y1, x0 - x1)
        p1_s = (x0 - arrow_size * math.cos(angle_s - math.pi / 6), y0 - arrow_size * math.sin(angle_s - math.pi / 6))
        p2_s = (x0 - arrow_size * math.cos(angle_s + math.pi / 6), y0 - arrow_size * math.sin(angle_s + math.pi / 6))
        draw.polygon([(x0, y0), p1_s, p2_s], fill=color)

def generate_jwt_diagram(output_path):
    W, H = 1400, 750
    img = Image.new("RGB", (W, H), (255, 255, 255))
    draw = ImageDraw.Draw(img)

    f_bold = r"C:\Windows\Fonts\segoeuib.ttf"
    f_reg = r"C:\Windows\Fonts\segoui.ttf" if os.path.exists(r"C:\Windows\Fonts\segoui.ttf") else r"C:\Windows\Fonts\segoeui.ttf"
    
    font_title = ImageFont.truetype(f_bold, 24)
    font_actor = ImageFont.truetype(f_bold, 17)
    font_step = ImageFont.truetype(f_reg, 14)
    font_step_bold = ImageFont.truetype(f_bold, 14)

    draw.text((W // 2, 35), "SƠ ĐỒ LUỒNG XÁC THỰC VÀ PHÂN QUYỀN STATELESS JWT", fill=(0, 51, 136), font=font_title, anchor="mm")

    # 4 Actors: Client (Frontend), BoLocJwt (Filter), Spring Security (Context), Database (MySQL)
    actors = [
        ("CLIENT (FRONTEND SPA)", 180, (235, 245, 255), (0, 80, 180)),
        ("BỘ LỌC JWT (BoLocJwt)", 520, (253, 248, 240), (180, 80, 0)),
        ("SPRING SECURITY CONTEXT", 860, (240, 253, 245), (0, 120, 60)),
        ("DATABASE (MySQL 8.0)", 1200, (250, 245, 255), (120, 30, 180))
    ]

    y_header_top = 70
    y_header_bot = 120
    y_line_end = 680

    for name, x, bg_col, text_col in actors:
        draw_rounded_rectangle(draw, (x - 130, y_header_top, x + 130, y_header_bot), corner_radius=10, fill=bg_col, outline=text_col, width=2)
        draw.text((x, (y_header_top + y_header_bot) // 2), name, fill=text_col, font=font_actor, anchor="mm")
        # Lifeline
        draw.line([(x, y_header_bot), (x, y_line_end)], fill=(200, 210, 225), width=2)

    # Steps
    steps = [
        # Step 1: Login Request
        (180, 520, 160, "1. POST /api/xac-thuc/dang-nhap (Email, Password)", (0, 70, 160)),
        # Step 2: Validate DB
        (520, 1200, 210, "2. Truy vấn & đối chiếu mật khẩu BCrypt (nguoi_dung)", (180, 70, 0)),
        # Step 3: DB returns user
        (1200, 520, 260, "3. Trả về thông tin người dùng & quyền hạn (VaiTro)", (120, 30, 170)),
        # Step 4: Token generate & return
        (520, 180, 310, "4. Tạo JWT (HMAC-SHA256) & trả về Client (Lưu LocalStorage)", (0, 100, 50)),
        # Step 5: Protected request with Bearer
        (180, 520, 390, "5. Yêu cầu nghiệp vụ (Header: Authorization: Bearer <Token>)", (0, 70, 160)),
        # Step 6: Validate Token
        (520, 860, 440, "6. Giải mã token, kiểm tra chữ ký & hạn sử dụng (exp)", (180, 70, 0)),
        # Step 7: Load SecurityContext
        (520, 860, 490, "7. Nạp UsernamePasswordAuthenticationToken vào SecurityContext", (0, 120, 60)),
        # Step 8: Authorize & Execute
        (860, 1200, 550, "8. Kiểm tra phân quyền @PreAuthorize và thực thi nghiệp vụ CSDL", (0, 120, 60)),
        # Step 9: Return result
        (860, 180, 610, "9. Trả về kết quả JSON cho Client (HTTP 200 OK)", (0, 100, 50))
    ]

    for x_start, x_end, y, label, col in steps:
        draw_arrow(draw, (x_start, y), (x_end, y), color=col, width=2, arrow_size=8)
        text_x = (x_start + x_end) // 2
        # Text background badge
        draw.text((text_x, y - 14), label, fill=col, font=font_step_bold, anchor="mm")

    img.save(output_path, "PNG", dpi=(300, 300))
    print(f"Generated JWT diagram at: {output_path}")

def generate_ai_grading_diagram(output_path):
    W, H = 1400, 720
    img = Image.new("RGB", (W, H), (255, 255, 255))
    draw = ImageDraw.Draw(img)

    f_bold = r"C:\Windows\Fonts\segoeuib.ttf"
    f_reg = r"C:\Windows\Fonts\segoeui.ttf"
    
    font_title = ImageFont.truetype(f_bold, 24)
    font_box_title = ImageFont.truetype(f_bold, 17)
    font_desc = ImageFont.truetype(f_reg, 13)
    font_arrow = ImageFont.truetype(f_bold, 13)

    draw.text((W // 2, 35), "QUY TRÌNH ĐÁNH GIÁ NGỮ NGHĨA AI SEMANTIC GRADING", fill=(0, 51, 136), font=font_title, anchor="mm")

    # 4 Sequential Stages
    stages = [
        ("BƯỚC 1: TIẾP NHẬN BÀI NỘP", [
            "• Sinh viên nộp bài trực tuyến",
            "• File Word (.docx), Excel (.xlsx)",
            "• Kho mã nguồn nén (.zip)",
            "• Lưu trữ tại máy chủ & DB"
        ], 60, (235, 245, 255), (0, 80, 180)),
        ("BƯỚC 2: BÓC TÁCH MÃ NGUỒN", [
            "• ZipStream giải nén bộ nhớ đệm",
            "• Bóc tách xml từ file .docx",
            "• Đọc đệ quy file code (.java, .js...)",
            "• Xây dựng ngữ cảnh Prompt hoàn chỉnh"
        ], 390, (253, 248, 240), (180, 80, 0)),
        ("BƯỚC 3: PHÂN TÍCH VỚI GEMINI AI", [
            "• Gemini 2.0 / 1.5 Flash API",
            "• Đối chiếu code thật với Rubric",
            "• Phát hiện lỗi logic, validate, try-catch",
            "• Ràng buộc Structured JSON Output"
        ], 720, (253, 245, 255), (120, 30, 180)),
        ("BƯỚC 4: GIẢNG VIÊN DUYỆT ĐIỂM", [
            "• Hiển thị điểm số gợi ý & Rubric",
            "• Lời phê sư phạm chỉ rõ lỗi sai",
            "• Giảng viên kiểm tra & hiệu chỉnh",
            "• Bấm duyệt điểm & thông báo sinh viên"
        ], 1050, (240, 253, 245), (0, 120, 60))
    ]

    box_w = 290
    y_box_top = 90
    y_box_bot = 480

    for title, items, bx0, bg_col, text_col in stages:
        bx1 = bx0 + box_w
        draw_rounded_rectangle(draw, (bx0, y_box_top, bx1, y_box_bot), corner_radius=16, fill=bg_col, outline=text_col, width=2)
        
        # Header Badge
        draw_rounded_rectangle(draw, (bx0 + 10, y_box_top + 12, bx1 - 10, y_box_top + 55), corner_radius=8, fill=text_col)
        draw.text(((bx0 + bx1) // 2, y_box_top + 33), title, fill=(255, 255, 255), font=font_box_title, anchor="mm")

        # Items
        curr_y = y_box_top + 80
        for it in items:
            draw.text((bx0 + 20, curr_y), it, fill=(45, 55, 70), font=font_desc)
            curr_y += 35

        # Arrow to next stage
        if bx0 < 1000:
            ax0 = bx1 + 4
            ax1 = bx1 + 36
            ay = (y_box_top + y_box_bot) // 2
            draw_arrow(draw, (ax0, ay), (ax1, ay), color=(0, 102, 204), width=3, arrow_size=10)

    # Bottom summary card
    bot_y0, bot_y1 = 530, 660
    draw_rounded_rectangle(draw, (60, bot_y0, W - 60, bot_y1), corner_radius=14, fill=(245, 248, 252), outline=(180, 205, 235), width=2)
    draw.text((W // 2, bot_y0 + 35), "GIÁ TRỊ CỐT LÕI CỦA CƠ CHẾ AI SEMANTIC GRADING", fill=(0, 51, 136), font=font_box_title, anchor="mm")
    desc_bot = "Không dùng so khớp chuỗi cứng nhắc • Đọc hiểu ngữ nghĩa mã nguồn thực tế • Chỉ rõ lỗi sai ở từng hàm, từng file • Giúp giảng viên tiết kiệm 70% thời gian chấm bài và phản hồi nhận xét sư phạm chuẩn xác."
    draw.text((W // 2, bot_y0 + 80), desc_bot, fill=(60, 80, 110), font=font_desc, anchor="mm")

    img.save(output_path, "PNG", dpi=(300, 300))
    print(f"Generated AI grading diagram at: {output_path}")

if __name__ == '__main__':
    generate_jwt_diagram(r"c:\Users\DELL\OneDrive\Máy tính\DATN\quanlyhoctap\so_do_xac_thuc_jwt.png")
    generate_ai_grading_diagram(r"c:\Users\DELL\OneDrive\Máy tính\DATN\quanlyhoctap\so_do_ai_semantic_grading.png")

