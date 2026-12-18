# -*- coding: utf-8 -*-
import os
import math
from PIL import Image, ImageDraw, ImageFont

def get_font(size, bold=False):
    font_paths = [
        "C:/Windows/Fonts/timesbd.ttf" if bold else "C:/Windows/Fonts/times.ttf",
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
        "C:/Windows/Fonts/calibrib.ttf" if bold else "C:/Windows/Fonts/calibri.ttf",
    ]
    for p in font_paths:
        if os.path.exists(p):
            try:
                return ImageFont.truetype(p, size)
            except Exception:
                pass
    return ImageFont.load_default()

def draw_centered_text(draw, cx, cy, text, font, fill=(0, 0, 0)):
    lines = text.split('\n')
    line_heights = []
    line_widths = []
    for l in lines:
        bbox = draw.textbbox((0, 0), l, font=font)
        line_widths.append(bbox[2] - bbox[0])
        line_heights.append(bbox[3] - bbox[1])
    total_h = sum(line_heights) + (len(lines) - 1) * 3
    start_y = cy - total_h / 2
    cur_y = start_y
    for i, l in enumerate(lines):
        w = line_widths[i]
        draw.text((cx - w / 2, cur_y), l, font=font, fill=fill)
        cur_y += line_heights[i] + 3

def draw_dashed_vertical_line(draw, x, y_start, y_end, color=(0, 0, 0), width=1, dash=6, gap=4):
    cur_y = y_start
    while cur_y < y_end:
        next_y = min(cur_y + dash, y_end)
        draw.line([(x, cur_y), (x, next_y)], fill=color, width=width)
        cur_y += dash + gap

def draw_dashed_horizontal_line(draw, x_start, x_end, y, color=(0, 0, 0), width=1, dash=6, gap=4):
    cur_x = x_start
    while cur_x < x_end:
        next_x = min(cur_x + dash, x_end)
        draw.line([(cur_x, y), (next_x, y)], fill=color, width=width)
        cur_x += dash + gap

def draw_message(draw, x1, y1, x2, text, is_dashed=False, font_size=10, bold=False):
    font = get_font(font_size, bold=bold)
    
    # Draw line
    if is_dashed:
        if x1 < x2:
            draw_dashed_horizontal_line(draw, x1, x2, y1, color=(0, 0, 0), width=1)
        else:
            draw_dashed_horizontal_line(draw, x2, x1, y1, color=(0, 0, 0), width=1)
    else:
        draw.line([(x1, y1), (x2, y1)], fill=(0, 0, 0), width=1)
        
    # Draw arrow head
    arrow_size = 7
    direction = 1 if x2 > x1 else -1
    p_tip = (x2, y1)
    p_top = (x2 - direction * arrow_size, y1 - 4)
    p_bot = (x2 - direction * arrow_size, y1 + 4)
    
    if is_dashed:
        # Open arrow head or solid
        draw.line([p_top, p_tip], fill=(0, 0, 0), width=1)
        draw.line([p_bot, p_tip], fill=(0, 0, 0), width=1)
    else:
        draw.polygon([p_tip, p_top, p_bot], fill=(0, 0, 0))
        
    # Text
    mid_x = (x1 + x2) / 2
    bbox = draw.textbbox((0, 0), text, font=font)
    text_w = bbox[2] - bbox[0]
    draw.text((mid_x - text_w / 2, y1 - 14), text, font=font, fill=(0, 0, 0))

def draw_self_call(draw, x, y, text, font_size=10, bold=False, loop_w=28, loop_h=18):
    font = get_font(font_size, bold=bold)
    x_right = x + loop_w
    y_bot = y + loop_h
    
    # Draw line: right, down, left
    draw.line([(x, y), (x_right, y)], fill=(0, 0, 0), width=1)
    draw.line([(x_right, y), (x_right, y_bot)], fill=(0, 0, 0), width=1)
    draw.line([(x_right, y_bot), (x, y_bot)], fill=(0, 0, 0), width=1)
    
    # Arrow head pointing to x
    p_tip = (x, y_bot)
    p_top = (x + 6, y_bot - 4)
    p_bot = (x + 6, y_bot + 4)
    draw.polygon([p_tip, p_top, p_bot], fill=(0, 0, 0))
    
    # Text
    draw.text((x_right + 8, y + 2), text, font=font, fill=(0, 0, 0))

def draw_alt_box(draw, x0, y0, x1, y1, y_split=None, cond1="", cond2=""):
    # Main rectangle
    draw.rectangle([x0, y0, x1, y1], outline=(0, 0, 0), width=1, fill=None)
    
    # alt label box at top left
    tab_w = 36
    tab_h = 18
    # Pentagon or notch box
    draw.rectangle([x0, y0, x0 + tab_w, y0 + tab_h], fill=(255, 255, 255), outline=(0, 0, 0), width=1)
    font_alt = get_font(10, bold=True)
    draw_centered_text(draw, x0 + tab_w // 2, y0 + tab_h // 2, "alt", font_alt, fill=(0, 0, 0))
    
    # Condition 1
    if cond1:
        font_c = get_font(10, bold=True)
        draw.text((x0 + tab_w + 10, y0 + 3), f"[{cond1}]", font=font_c, fill=(0, 0, 0))
        
    # Split dashed line
    if y_split:
        draw_dashed_horizontal_line(draw, x0, x1, y_split, color=(0, 0, 0), width=1, dash=6, gap=4)
        if cond2:
            font_c = get_font(10, bold=True)
            draw.text((x0 + 15, y_split + 4), f"[{cond2}]", font=font_c, fill=(0, 0, 0))

def draw_activation_bar(draw, cx, y_start, y_end, w=12):
    draw.rectangle([cx - w // 2, y_start, cx + w // 2, y_end], fill=(255, 255, 255), outline=(0, 0, 0), width=1)

# ================= 1. HÌNH 3.19: SEQUENCE XÁC THỰC JWT =================
def gen_sequence_jwt(out_path):
    W, H = 1080, 680
    img = Image.new("RGB", (W, H), (255, 255, 255))
    draw = ImageDraw.Draw(img)
    
    lifelines = [
        ("Người dùng", 130),
        ("Giao diện (Web / App)", 390),
        ("Máy chủ hệ thống", 690),
        ("Cơ sở dữ liệu", 950)
    ]
    
    # Draw participant boxes
    box_w, box_h = 150, 36
    top_y = 25
    bottom_y = H - 35
    font_p = get_font(11, bold=True)
    
    for name, cx in lifelines:
        draw.rectangle([cx - box_w // 2, top_y, cx + box_w // 2, top_y + box_h], fill=(255, 255, 255), outline=(0, 0, 0), width=1)
        draw_centered_text(draw, cx, top_y + box_h // 2, name, font_p, fill=(0, 0, 0))
        draw_dashed_vertical_line(draw, cx, top_y + box_h, bottom_y)
        
    # Activation bars
    c1, c2, c3, c4 = [cx for _, cx in lifelines]
    
    draw_activation_bar(draw, c2, 85, 620)
    draw_activation_bar(draw, c3, 115, 595)
    draw_activation_bar(draw, c4, 150, 205)
    draw_activation_bar(draw, c4, 460, 505)
    
    # Messages
    # 1. Nhập email & mat khau
    draw_message(draw, c1, 95, c2 - 6, "(1) Nhập thông tin đăng nhập (email, mật khẩu)")
    
    # 2. Gửi yêu cầu đăng nhập
    draw_message(draw, c2 + 6, 125, c3 - 6, "(2) Gửi yêu cầu đăng nhập (POST /api/auth/login)")
    
    # 3. Kiểm tra email trong CSDL
    draw_message(draw, c3 + 6, 155, c4 - 6, "(3) Tìm kiếm người dùng theo email trong CSDL")
    
    # 4. Trả về kết quả
    draw_message(draw, c4 - 6, 195, c3 + 6, "(4) Trả về bản ghi người dùng (mật khẩu băm BCrypt, vai trò)", is_dashed=True)
    
    # alt box
    alt_y0 = 225
    alt_y_split = 380
    alt_y1 = 635
    draw_alt_box(draw, 50, alt_y0, 1030, alt_y1, y_split=alt_y_split,
                 cond1="Sai thông tin đăng nhập hoặc tài khoản bị khóa",
                 cond2="Xác thực thông tin hợp lệ")
                 
    # Compartment 1: Error flow
    # 5. Đối soát thất bại
    draw_message(draw, c3 - 6, 280, c2 + 6, "(5) Trả về lỗi 401 Unauthorized (\"Sai thông tin đăng nhập\")", is_dashed=True)
    draw_message(draw, c2 - 6, 320, c1, "(6) Hiển thị thông báo lỗi yêu cầu kiểm tra lại email/mật khẩu", is_dashed=True)
    
    # Compartment 2: Success flow
    # 7. Đối soát BCrypt thành công & tạo token
    draw_self_call(draw, c3 + 6, 405, "(7) Khởi tạo JWT Token (Access Token & Refresh Token)")
    
    # 8. Cập nhật last_login trong CSDL
    draw_message(draw, c3 + 6, 465, c4 - 6, "(8) Cập nhật thời điểm đăng nhập cuối (last_login)")
    draw_message(draw, c4 - 6, 495, c3 + 6, "(9) Xác nhận cập nhật CSDL thành công", is_dashed=True)
    
    # 10. Trả token về Client
    draw_message(draw, c3 - 6, 540, c2 + 6, "(10) Trả về HTTP 200 OK kèm JWT Token & Thông tin User DTO", is_dashed=True)
    
    # 11. Lưu token & chuyển hướng
    draw_message(draw, c2 - 6, 580, c1, "(11) Lưu token cục bộ (LocalStorage) và chuyển hướng Dashboard", is_dashed=True)
    
    img.save(out_path, quality=95)
    print("Saved:", out_path)

# ================= 2. HÌNH 3.20: SEQUENCE CHẤM ĐIỂM AI SEMANTIC GRADING =================
def gen_sequence_ai_grading(out_path):
    W, H = 1180, 720
    img = Image.new("RGB", (W, H), (255, 255, 255))
    draw = ImageDraw.Draw(img)
    
    lifelines = [
        ("Giảng viên", 110),
        ("Giao diện (Teacher UI)", 330),
        ("Máy chủ (Spring Boot)", 590),
        ("Google Gemini AI API", 870),
        ("Cơ sở dữ liệu (MySQL)", 1080)
    ]
    
    box_w, box_h = 160, 36
    top_y = 25
    bottom_y = H - 35
    font_p = get_font(10.5, bold=True)
    
    for name, cx in lifelines:
        draw.rectangle([cx - box_w // 2, top_y, cx + box_w // 2, top_y + box_h], fill=(255, 255, 255), outline=(0, 0, 0), width=1)
        draw_centered_text(draw, cx, top_y + box_h // 2, name, font_p, fill=(0, 0, 0))
        draw_dashed_vertical_line(draw, cx, top_y + box_h, bottom_y)
        
    c1, c2, c3, c4, c5 = [cx for _, cx in lifelines]
    
    draw_activation_bar(draw, c2, 85, 660)
    draw_activation_bar(draw, c3, 115, 640)
    draw_activation_bar(draw, c5, 145, 195)
    draw_activation_bar(draw, c4, 225, 415)
    draw_activation_bar(draw, c5, 435, 475)
    draw_activation_bar(draw, c5, 575, 625)
    
    # 1. Bấm AI gợi ý chấm điểm
    draw_message(draw, c1, 95, c2 - 6, "(1) Nhấn nút \"AI Gợi ý chấm điểm\" trên giao diện bài nộp")
    
    # 2. Gửi request
    draw_message(draw, c2 + 6, 125, c3 - 6, "(2) Gửi yêu cầu (POST /api/giang-vien/ai-cham-diem/{baiNopId})")
    
    # 3. Lấy đề bài, rubric, bài làm
    draw_message(draw, c3 + 6, 155, c5 - 6, "(3) Truy vấn Đề bài, Tiêu chí Rubric & Tệp mã nguồn đã bóc tách")
    draw_message(draw, c5 - 6, 185, c3 + 6, "(4) Trả về nội dung đề bài, rubric & code của sinh viên", is_dashed=True)
    
    # 5. Đóng gói & gọi Gemini
    draw_message(draw, c3 + 6, 225, c4 - 6, "(5) Đóng gói Prompt JSON Schema và gọi REST API Gemini 2.5 Flash")
    
    # alt box for Gemini result
    alt_y0 = 255
    alt_y_split = 360
    alt_y1 = 495
    draw_alt_box(draw, 40, alt_y0, 1140, alt_y1, y_split=alt_y_split,
                 cond1="Lỗi mạng / Timeout / Hết hạn mức Token",
                 cond2="Gemini phân tích cú pháp & so khớp Rubric thành công")
                 
    # Compartment 1: Fallback
    draw_self_call(draw, c3 + 6, 285, "(6) Kích hoạt Chấm điểm dự phòng nội bộ (Heuristic Fallback)")
    draw_message(draw, c3 - 6, 335, c2 + 6, "(7) Trả về DTO gợi ý điểm số theo thuật toán dự phòng", is_dashed=True)
    
    # Compartment 2: AI success
    draw_message(draw, c4 - 6, 395, c3 + 6, "(8) Trả về chuỗi JSON chuẩn hóa (diemGoiY, nhanXet, doanMaLoi)", is_dashed=True)
    draw_message(draw, c3 + 6, 435, c5 - 6, "(9) Ghi nhận số lượng token tiêu thụ vào bảng `token_usage`")
    draw_message(draw, c5 - 6, 465, c3 + 6, "(10) Xác nhận ghi log token thành công", is_dashed=True)
    
    # 11. Trả DTO về Client
    draw_message(draw, c3 - 6, 515, c2 + 6, "(11) Trả về DTO điểm gợi ý & phân tích lỗi sai chi tiết", is_dashed=True)
    draw_message(draw, c2 - 6, 535, c1, "(12) Tự động điền điểm gợi ý & nhận xét vào form chấm bài", is_dashed=True)
    
    # 13. Giảng viên duyệt & lưu
    draw_message(draw, c1, 565, c2 - 6, "(13) Giảng viên tinh chỉnh điểm (nếu cần) & bấm \"Lưu & Công bố điểm\"")
    draw_message(draw, c2 + 6, 585, c3 - 6, "(14) Gửi yêu cầu lưu điểm (POST /api/giang-vien/luu-diem)")
    draw_message(draw, c3 + 6, 605, c5 - 6, "(15) Lưu `cham_diem`, chuyển `bai_nop` (DA_CHAM), tính lại `tien_do` & phát `thong_bao`")
    draw_message(draw, c5 - 6, 625, c3 + 6, "(16) Xác nhận cập nhật CSDL thành công", is_dashed=True)
    draw_message(draw, c3 - 6, 645, c2 + 6, "(17) Trả về thông báo công bố điểm chính thức thành công", is_dashed=True)
    
    img.save(out_path, quality=95)
    print("Saved:", out_path)

# ================= 3. HÌNH 3.21: SEQUENCE AI TUTOR 24/7 =================
def gen_sequence_ai_tutor(out_path):
    W, H = 1180, 710
    img = Image.new("RGB", (W, H), (255, 255, 255))
    draw = ImageDraw.Draw(img)
    
    lifelines = [
        ("Sinh viên", 110),
        ("Giao diện (AI Tutor Widget)", 350),
        ("Máy chủ (Spring Boot Backend)", 630),
        ("Google Gemini AI API", 890),
        ("Cơ sở dữ liệu (MySQL)", 1090)
    ]
    
    box_w, box_h = 165, 36
    top_y = 25
    bottom_y = H - 35
    font_p = get_font(10.5, bold=True)
    
    for name, cx in lifelines:
        draw.rectangle([cx - box_w // 2, top_y, cx + box_w // 2, top_y + box_h], fill=(255, 255, 255), outline=(0, 0, 0), width=1)
        draw_centered_text(draw, cx, top_y + box_h // 2, name, font_p, fill=(0, 0, 0))
        draw_dashed_vertical_line(draw, cx, top_y + box_h, bottom_y)
        
    c1, c2, c3, c4, c5 = [cx for _, cx in lifelines]
    
    draw_activation_bar(draw, c2, 85, 655)
    draw_activation_bar(draw, c3, 115, 635)
    draw_activation_bar(draw, c5, 145, 195)
    draw_activation_bar(draw, c5, 360, 410)
    draw_activation_bar(draw, c4, 435, 510)
    draw_activation_bar(draw, c5, 525, 575)
    
    # 1. Nhập câu hỏi
    draw_message(draw, c1, 95, c2 - 6, "(1) Nhập câu hỏi lý thuyết hoặc dán đoạn mã lỗi biên dịch")
    
    # 2. Bấm Gửi câu hỏi
    draw_message(draw, c2 + 6, 125, c3 - 6, "(2) Bấm \"Gửi câu hỏi\" (POST /api/sinh-vien/ai-tutor/chat)")
    
    # 3. Kiểm tra Quota
    draw_message(draw, c3 + 6, 155, c5 - 6, "(3) Kiểm tra hạn mức tiêu thụ Token (Quota) trong ngày của SV")
    draw_message(draw, c5 - 6, 185, c3 + 6, "(4) Trả về số lượng Token khả dụng", is_dashed=True)
    
    # alt box for Quota & AI call
    alt_y0 = 215
    alt_y_split = 320
    alt_y1 = 615
    draw_alt_box(draw, 40, alt_y0, 1140, alt_y1, y_split=alt_y_split,
                 cond1="Vượt quá hạn mức Token cho phép trong ngày",
                 cond2="Hạn mức Token khả dụng")
                 
    # Compartment 1: Exceeded Quota
    draw_message(draw, c3 - 6, 255, c2 + 6, "(5) Trả về mã lỗi 429 (\"Đạt giới hạn số lượng gọi AI trong ngày\")", is_dashed=True)
    draw_message(draw, c2 - 6, 285, c1, "(6) Widget hiển thị cảnh báo yêu cầu sinh viên thử lại vào ngày mai", is_dashed=True)
    
    # Compartment 2: Allowed
    draw_message(draw, c3 + 6, 355, c5 - 6, "(7) Truy vấn lịch sử hội thoại gần nhất & thông tin bài học")
    draw_message(draw, c5 - 6, 395, c3 + 6, "(8) Trả về danh sách tin nhắn cũ & ngữ cảnh học phần", is_dashed=True)
    
    draw_message(draw, c3 + 6, 435, c4 - 6, "(9) Nạp Prompt gợi mở Socratic & gọi Gemini 2.5 Flash")
    draw_message(draw, c4 - 6, 495, c3 + 6, "(10) Trả về phản hồi định hướng tư duy kèm Markdown code snippet", is_dashed=True)
    
    draw_message(draw, c3 + 6, 535, c5 - 6, "(11) Lưu hội thoại vào `lich_su_ai` & ghi log token vào `token_usage`")
    draw_message(draw, c5 - 6, 565, c3 + 6, "(12) Xác nhận lưu nhật ký hội thoại thành công", is_dashed=True)
    
    draw_message(draw, c3 - 6, 595, c2 + 6, "(13) Trả về DTO câu trả lời cho Client", is_dashed=True)
    draw_message(draw, c2 - 6, 625, c1, "(14) Widget render câu trả lời trực quan (hỗ trợ copy code & hỏi tiếp)", is_dashed=True)
    
    img.save(out_path, quality=95)
    print("Saved:", out_path)

if __name__ == "__main__":
    gen_sequence_jwt("hinh_3_19_sequence_xac_thuc_jwt.png")
    gen_sequence_ai_grading("hinh_3_20_sequence_cham_diem_ai.png")
    gen_sequence_ai_tutor("hinh_3_21_sequence_ai_tutor.png")
    print("All 3 Sequence Diagrams generated successfully in reference style!")

