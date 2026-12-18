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

def draw_rounded_rect(draw, x0, y0, x1, y1, radius=7, outline=(0, 0, 0), fill=(255, 255, 255), width=1):
    draw.rounded_rectangle([x0, y0, x1, y1], radius=radius, outline=outline, fill=fill, width=width)

def draw_action_node(draw, cx, cy, text, w=200, h=45, fill=(255, 255, 255), outline=(0, 0, 0), font_size=11, bold=False, text_color=(0, 0, 0), radius=8):
    x0, y0 = cx - w // 2, cy - h // 2
    x1, y1 = cx + w // 2, cy + h // 2
    draw_rounded_rect(draw, x0, y0, x1, y1, radius=radius, outline=outline, fill=fill, width=1)
    font = get_font(font_size, bold=bold)
    draw_centered_text(draw, cx, cy, text, font, fill=text_color)
    return (x0, y0, x1, y1)

def draw_diamond(draw, cx, cy, w, h, text="", fill=(255, 255, 255), outline=(0, 0, 0), font_size=10):
    pts = [(cx, cy - h // 2), (cx + w // 2, cy), (cx, cy + h // 2), (cx - w // 2, cy)]
    draw.polygon(pts, fill=fill, outline=outline)
    if text:
        font = get_font(font_size, bold=False)
        draw_centered_text(draw, cx, cy, text, font, fill=(0, 0, 0))
    return (cx - w // 2, cy - h // 2, cx + w // 2, cy + h // 2)

def draw_arrow_line(draw, points, color=(0, 0, 0), width=1, label=None, label_pos=None):
    for i in range(len(points) - 1):
        draw.line([points[i], points[i+1]], fill=color, width=width)
    
    # Draw arrow head at the last segment
    p_prev = points[-2]
    p_last = points[-1]
    dx = p_last[0] - p_prev[0]
    dy = p_last[1] - p_prev[1]
    dist = math.hypot(dx, dy)
    if dist > 0:
        ux, uy = dx / dist, dy / dist
        arrow_len = 7
        angle = math.atan2(uy, ux)
        a1 = (p_last[0] - arrow_len * math.cos(angle - math.pi / 6), p_last[1] - arrow_len * math.sin(angle - math.pi / 6))
        a2 = (p_last[0] - arrow_len * math.cos(angle + math.pi / 6), p_last[1] - arrow_len * math.sin(angle + math.pi / 6))
        draw.polygon([p_last, a1, a2], fill=color)
        
    if label and label_pos:
        font_lbl = get_font(10, bold=False)
        draw.text(label_pos, label, font=font_lbl, fill=(60, 60, 60))

def draw_initial_node(draw, cx, cy, r=10):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(0, 0, 0))

def draw_final_node(draw, cx, cy, r_outer=13, r_inner=8):
    draw.ellipse([cx - r_outer, cy - r_outer, cx + r_outer, cy + r_outer], outline=(0, 0, 0), width=1, fill=(255, 255, 255))
    draw.ellipse([cx - r_inner, cy - r_inner, cx + r_inner, cy + r_inner], fill=(0, 0, 0))

def create_activity_canvas(w=1080, h=720, lanes_info=[("Người dùng (Client Web / Mobile)", 330), ("Hệ thống Backend (Spring Boot & CSDL)", 380), ("Google Gemini AI Cloud", 310)]):
    img = Image.new("RGB", (w, h), (255, 255, 255))
    draw = ImageDraw.Draw(img)
    
    # Top and bottom margins
    top_y = 25
    header_h = 35
    bot_y = h - 25
    
    left_x = 35
    right_x = left_x + sum(span for _, span in lanes_info)
    
    # Draw outer rectangle
    draw.rectangle([left_x, top_y, right_x, bot_y], outline=(0, 0, 0), width=2, fill=(255, 255, 255))
    # Draw header background
    draw.rectangle([left_x, top_y, right_x, top_y + header_h], fill=(234, 239, 245), outline=(0, 0, 0), width=1)
    
    cur_x = left_x
    font_h = get_font(11, bold=True)
    lane_centers = []
    for idx, (title, span) in enumerate(lanes_info):
        cx = cur_x + span // 2
        lane_centers.append(cx)
        draw_centered_text(draw, cx, top_y + header_h // 2, title, font_h, fill=(0, 0, 0))
        if idx > 0:
            # Vertical line
            draw.line([(cur_x, top_y), (cur_x, bot_y)], fill=(0, 0, 0), width=1)
        cur_x += span
        
    return img, draw, lane_centers, top_y + header_h

# ================= 1. ACTIVITY CHẤM ĐIỂM AI SEMANTIC GRADING (CHUẨN HÌNH MẪU 100%) =================
def gen_activity_cham_diem_ai(out_path):
    lanes = [
        ("Người dùng (Giảng viên Web)", 320),
        ("Hệ thống Backend (Spring Boot & CSDL)", 380),
        ("Google Gemini AI Cloud (gemini-2.5-flash)", 320)
    ]
    img, draw, (c1, c2, c3), header_bot = create_activity_canvas(1060, 740, lanes)
    
    # Initial node in Lane 1
    draw_initial_node(draw, c1, 90)
    draw_arrow_line(draw, [(c1, 100), (c1, 125)])
    
    # Action 1: Mở chi tiết bài nộp
    draw_action_node(draw, c1, 145, "Mở chi tiết bài nộp & Rubric", w=200, h=38)
    draw_arrow_line(draw, [(c1, 164), (c1, 195)])
    
    # Action 2: Bấm nút "AI Gợi ý chấm điểm"
    draw_action_node(draw, c1, 215, "Bấm \"AI Gợi ý chấm điểm\"", w=190, h=38)
    draw_arrow_line(draw, [(c1 + 95, 215), (c2 - 100, 215)])
    
    # Action 3 (Lane 2): Đóng gói Prompt & JSON Schema
    draw_action_node(draw, c2, 215, "Đóng gói Prompt, Rubric &\nMã nguồn bài nộp sinh viên", w=200, h=40)
    draw_arrow_line(draw, [(c2, 235), (c2, 270)])
    
    # Decision 1: Trạng thái mạch?
    draw_diamond(draw, c2, 290, 130, 42, "Trạng thái mạch?")
    
    # Branch 1: Closed / Bình thường -> sang Lane 3
    draw_arrow_line(draw, [(c2 + 65, 290), (c3 - 105, 290)], label="[Closed / Bình thường]", label_pos=(c2 + 75, 275))
    
    # Action in Lane 3: Gọi REST API Gemini 2.5 Flash
    draw_action_node(draw, c3, 290, "Gọi REST API Gemini 2.5 Flash\n(Google GenAI SDK)", w=200, h=40)
    draw_arrow_line(draw, [(c3, 310), (c3, 345)])
    
    # Action in Lane 3: Phân tích cú pháp & Đánh giá Rubric
    draw_action_node(draw, c3, 365, "Phân tích cú pháp logic code &\nSo khớp tiêu chí Rubric", w=200, h=40)
    draw_arrow_line(draw, [(c3, 385), (c3, 420)])
    
    # Decision 2 in Lane 3: Gọi thành công?
    draw_diamond(draw, c3, 435, 120, 36, "Gọi thành công?")
    
    # Branch 2a: [Thành công] đi xuống
    draw_arrow_line(draw, [(c3, 453), (c3, 490)], label="[Thành công]", label_pos=(c3 + 8, 465))
    draw_action_node(draw, c3, 510, "Trả chuỗi JSON chuẩn hóa\n(diemGoiY, nhanXet, doanMaLoi)", w=210, h=40)
    
    # Branch 2b: [Lỗi / Timeout] rẽ trái sang Fallback
    draw_arrow_line(draw, [(c3 - 60, 435), (c2 + 105, 435)], label="[Lỗi / Timeout]", label_pos=(c2 + 115, 420))
    
    # Branch 1b: [Open / Ngắt mạch] từ Decision 1 đi xuống Fallback
    draw_arrow_line(draw, [(c2, 311), (c2, 415)], label="[Open / Ngắt mạch]", label_pos=(c2 + 8, 350))
    
    # Fallback Node: Kích hoạt Chấm điểm dự phòng nội bộ (Màu cam nổi bật chuẩn mẫu)
    draw_action_node(draw, c2, 435, "Kích hoạt Fallback nội bộ\n(Nạp quy tắc chấm thủ công dự phòng)", w=210, h=40,
                     fill=(255, 247, 237), outline=(217, 119, 6), text_color=(194, 65, 12), bold=True)
    draw_arrow_line(draw, [(c2, 455), (c2, 500)])
    
    # Merge Node (hình thoi nhỏ hợp lưu)
    draw_diamond(draw, c2, 510, 24, 20)
    # Arrow từ Action JSON Lane 3 sang Merge Node
    draw_arrow_line(draw, [(c3 - 105, 510), (c2 + 12, 510)])
    draw_arrow_line(draw, [(c2, 520), (c2, 545)])
    
    # Action Lưu DB & Phân rã
    draw_action_node(draw, c2, 565, "Tự động điền Form chấm điểm\n& Trả DTO gợi ý về Client", w=210, h=40, bold=True)
    draw_arrow_line(draw, [(c2 - 105, 565), (c1 + 95, 565)])
    
    # Lane 1: Giảng viên xem xét và tinh chỉnh
    draw_action_node(draw, c1, 565, "Hiển thị điểm & Nhận xét trực quan\n(Hỗ trợ Giảng viên hiệu chỉnh)", w=190, h=40)
    draw_arrow_line(draw, [(c1, 585), (c1, 615)])
    
    # Lane 1: Nhấn Lưu & Công bố điểm
    draw_action_node(draw, c1, 635, "Giảng viên bấm\n\"Lưu & Công bố điểm\"", w=190, h=38)
    draw_arrow_line(draw, [(c1 + 95, 635), (c2 - 105, 635)])
    
    # Lane 2: Ghi MySQL & Phát thông báo
    draw_action_node(draw, c2, 635, "Lưu bản ghi `cham_diem`, cập nhật\n`bai_nop` (DA_CHAM) & gửi `thong_bao`", w=220, h=40)
    draw_arrow_line(draw, [(c2, 655), (c2, 680)])
    
    # Final node in Lane 2
    draw_final_node(draw, c2, 695)
    
    img.save(out_path, quality=95)
    print("Saved:", out_path)

# ================= 2. ACTIVITY NỘP BÀI TRỰC TUYẾN & BÓC TÁCH TỆP TIN =================
def gen_activity_nop_bai(out_path):
    lanes = [
        ("Sinh viên (Client Web)", 320),
        ("Hệ thống Backend (Spring Boot & MySQL)", 380),
        ("Dịch vụ Tệp tin & Trích xuất (File Storage)", 320)
    ]
    img, draw, (c1, c2, c3), header_bot = create_activity_canvas(1060, 720, lanes)
    
    draw_initial_node(draw, c1, 90)
    draw_arrow_line(draw, [(c1, 100), (c1, 125)])
    
    draw_action_node(draw, c1, 145, "Chọn bài tập cần nộp\n& Đọc yêu cầu đề bài", w=190, h=38)
    draw_arrow_line(draw, [(c1, 164), (c1, 195)])
    
    draw_action_node(draw, c1, 215, "Kéo thả tệp nộp bài\n(.zip, code, <= 50MB)", w=190, h=38)
    draw_arrow_line(draw, [(c1, 234), (c1, 265)])
    
    draw_action_node(draw, c1, 285, "Bấm \"Xác nhận nộp bài\"", w=190, h=38)
    draw_arrow_line(draw, [(c1 + 95, 285), (c2 - 100, 285)])
    
    # Lane 2: Tiếp nhận & Kiểm tra
    draw_action_node(draw, c2, 285, "Tiếp nhận MultipartFile Request\n& Đọc Metadata tệp", w=200, h=38)
    draw_arrow_line(draw, [(c2, 304), (c2, 335)])
    
    # Decision: Dung lượng & Định dạng?
    draw_diamond(draw, c2, 355, 140, 40, "Tệp hợp lệ?")
    
    # Branch không hợp lệ -> Báo lỗi về Client
    draw_arrow_line(draw, [(c2 - 70, 355), (c1 + 95, 355)], label="[Không hợp lệ / >50MB]", label_pos=(c1 + 105, 340))
    draw_action_node(draw, c1, 355, "Hiển thị thông báo lỗi\n& Yêu cầu chọn lại tệp", w=190, h=38,
                     fill=(255, 245, 245), outline=(225, 29, 72), text_color=(190, 18, 60))
    
    # Branch hợp lệ -> Gửi sang File Storage (Lane 3)
    draw_arrow_line(draw, [(c2 + 70, 355), (c3 - 100, 355)], label="[Hợp lệ]", label_pos=(c2 + 80, 340))
    
    # Lane 3: Lưu trữ tệp vật lý
    draw_action_node(draw, c3, 355, "Lưu tệp vật lý vào thư mục máy chủ\n& Đặt tên mã hóa UUID", w=200, h=40)
    draw_arrow_line(draw, [(c3, 375), (c3, 410)])
    
    # Decision Lane 3: Có phải tệp .zip?
    draw_diamond(draw, c3, 430, 130, 38, "Là tệp nén .zip?")
    
    # Branch là .zip -> Tự động giải nén
    draw_arrow_line(draw, [(c3, 449), (c3, 485)], label="[Đúng (.zip / .rar)]", label_pos=(c3 + 8, 460))
    draw_action_node(draw, c3, 505, "Tự động giải nén ngầm &\nQuét cấu trúc cây thư mục mã nguồn", w=210, h=40)
    draw_arrow_line(draw, [(c3, 525), (c3, 550)])
    
    # Branch không phải .zip -> Merge
    draw_arrow_line(draw, [(c3 - 65, 430), (c3 - 90, 430), (c3 - 90, 560), (c3 - 12, 560)], label="[Tệp đơn]", label_pos=(c3 - 85, 470))
    
    # Merge node Lane 3
    draw_diamond(draw, c3, 560, 24, 20)
    draw_arrow_line(draw, [(c3, 525), (c3, 550)])
    draw_arrow_line(draw, [(c3 - 12, 560), (c2 + 105, 560)])
    
    # Lane 2: Ghi CSDL MySQL
    draw_action_node(draw, c2, 560, "Tạo bản ghi `bai_nop` (CHO_CHAM),\nđối soát deadline (Đúng hạn/Muộn)\n& Cập nhật bảng `tien_do`", w=210, h=46, bold=True)
    draw_arrow_line(draw, [(c2 - 105, 560), (c1 + 95, 560)])
    
    # Lane 1: Cập nhật giao diện
    draw_action_node(draw, c1, 560, "Hiển thị trạng thái \"Đã nộp bài\"\n& Xem lại cây thư mục mã nguồn", w=190, h=40)
    draw_arrow_line(draw, [(c1, 580), (c1, 620)])
    
    draw_final_node(draw, c1, 635)
    
    img.save(out_path, quality=95)
    print("Saved:", out_path)

# ================= 3. ACTIVITY GIAO BÀI TẬP ĐA LỚP =================
def gen_activity_giao_bai_tap(out_path):
    lanes = [
        ("Giảng viên (Client Web)", 320),
        ("Hệ thống Backend (Spring Boot & MySQL)", 380),
        ("Dịch vụ Lưu trữ Tệp tin (File Storage)", 320)
    ]
    img, draw, (c1, c2, c3), header_bot = create_activity_canvas(1060, 700, lanes)
    
    draw_initial_node(draw, c1, 90)
    draw_arrow_line(draw, [(c1, 100), (c1, 125)])
    
    draw_action_node(draw, c1, 145, "Truy cập giao diện Lớp học &\nChọn \"Tạo bài tập mới\"", w=190, h=38)
    draw_arrow_line(draw, [(c1, 164), (c1, 195)])
    
    draw_action_node(draw, c1, 215, "Soạn đề bài bằng Markdown,\ncấu hình Rubric & Hạn nộp", w=190, h=40)
    draw_arrow_line(draw, [(c1, 235), (c1, 265)])
    
    draw_action_node(draw, c1, 285, "Tích chọn danh sách nhiều lớp học\n& Đính kèm tệp tài liệu (nếu có)", w=190, h=40)
    draw_arrow_line(draw, [(c1, 305), (c1, 335)])
    
    draw_action_node(draw, c1, 355, "Bấm \"Giao bài tập\"", w=190, h=38)
    draw_arrow_line(draw, [(c1 + 95, 355), (c2 - 100, 355)])
    
    # Lane 2: Validate
    draw_action_node(draw, c2, 355, "Tiếp nhận DTO yêu cầu giao bài\n& Validate dữ liệu (tiêu đề, hạn nộp)", w=200, h=40)
    draw_arrow_line(draw, [(c2, 375), (c2, 410)])
    
    # Decision: Có tệp đính kèm?
    draw_diamond(draw, c2, 430, 130, 38, "Có tệp đính kèm?")
    
    # Branch có tệp -> gửi sang File Storage
    draw_arrow_line(draw, [(c2 + 65, 430), (c3 - 100, 430)], label="[Có tệp đính kèm]", label_pos=(c2 + 75, 415))
    draw_action_node(draw, c3, 430, "Lưu trữ tệp đề bài vật lý\n& Trả về URL tải xuống", w=200, h=38)
    draw_arrow_line(draw, [(c3, 449), (c3, 490), (c2 + 12, 490)])
    
    # Branch không có tệp -> Merge
    draw_arrow_line(draw, [(c2, 449), (c2, 480)], label="[Không có tệp]", label_pos=(c2 + 8, 460))
    
    # Merge node Lane 2
    draw_diamond(draw, c2, 490, 24, 20)
    draw_arrow_line(draw, [(c2, 500), (c2, 525)])
    
    # Lưu CSDL đa lớp
    draw_action_node(draw, c2, 550, "Khởi tạo các bản ghi `bai_tap`\ntương ứng với các lớp được chọn;\ntự động tạo bản ghi `tien_do` cho SV", w=210, h=48, bold=True)
    draw_arrow_line(draw, [(c2 - 105, 550), (c1 + 95, 550)])
    
    # Lane 1: Thông báo thành công
    draw_action_node(draw, c1, 550, "Hiển thị thông báo \"Giao bài thành công\"\n& Điều hướng về trang bài tập lớp", w=190, h=40)
    draw_arrow_line(draw, [(c1, 570), (c1, 610)])
    
    draw_final_node(draw, c1, 625)
    
    img.save(out_path, quality=95)
    print("Saved:", out_path)

# ================= 4. ACTIVITY TRỢ LÝ GIA SƯ ẢO AI TUTOR 24/7 =================
def gen_activity_ai_tutor(out_path):
    lanes = [
        ("Sinh viên (Client Web)", 320),
        ("Hệ thống Backend (Spring Boot & CSDL)", 380),
        ("Google Gemini AI Cloud (gemini-2.5-flash)", 320)
    ]
    img, draw, (c1, c2, c3), header_bot = create_activity_canvas(1060, 720, lanes)
    
    draw_initial_node(draw, c1, 90)
    draw_arrow_line(draw, [(c1, 100), (c1, 125)])
    
    draw_action_node(draw, c1, 145, "Mở Widget Trợ lý ảo AI Tutor\ntại giao diện học tập", w=190, h=38)
    draw_arrow_line(draw, [(c1, 164), (c1, 195)])
    
    draw_action_node(draw, c1, 215, "Nhập thắc mắc lý thuyết hoặc\ndán đoạn code lỗi biên dịch", w=190, h=38)
    draw_arrow_line(draw, [(c1, 234), (c1, 265)])
    
    draw_action_node(draw, c1, 285, "Bấm \"Gửi câu hỏi\"", w=190, h=38)
    draw_arrow_line(draw, [(c1 + 95, 285), (c2 - 100, 285)])
    
    # Lane 2: Tiếp nhận & Kiểm tra hạn mức
    draw_action_node(draw, c2, 285, "Tiếp nhận truy vấn &\nKiểm tra hạn mức Token (Quota)", w=200, h=38)
    draw_arrow_line(draw, [(c2, 304), (c2, 335)])
    
    # Decision: Còn token?
    draw_diamond(draw, c2, 355, 130, 38, "Còn hạn mức?")
    
    # Branch hết hạn mức
    draw_arrow_line(draw, [(c2 - 65, 355), (c1 + 95, 355)], label="[Vượt hạn mức]", label_pos=(c1 + 105, 340))
    draw_action_node(draw, c1, 355, "Thông báo: \"Hệ thống AI đạt hạn mức,\nvui lòng thử lại sau\"", w=190, h=38,
                     fill=(255, 245, 245), outline=(225, 29, 72), text_color=(190, 18, 60))
    
    # Branch còn hạn mức -> Đóng gói Prompt
    draw_arrow_line(draw, [(c2, 374), (c2, 405)], label="[Khả dụng]", label_pos=(c2 + 8, 385))
    draw_action_node(draw, c2, 425, "Nạp System Prompt sư phạm (Socratic)\n+ Ngữ cảnh bài học & Lịch sử hội thoại", w=210, h=40)
    draw_arrow_line(draw, [(c2 + 105, 425), (c3 - 100, 425)])
    
    # Lane 3: Xử lý tại Gemini AI
    draw_action_node(draw, c3, 425, "Gửi REST API tới Gemini 2.5 Flash\n(Google GenAI SDK)", w=200, h=40)
    draw_arrow_line(draw, [(c3, 445), (c3, 480)])
    
    draw_action_node(draw, c3, 500, "Gemini suy luận bản chất vấn đề,\nsinh phản hồi gợi mở & Markdown code", w=210, h=40)
    draw_arrow_line(draw, [(c3 - 105, 500), (c2 + 105, 500)])
    
    # Lane 2: Lưu nhật ký & Trừ token
    draw_action_node(draw, c2, 500, "Lưu tin nhắn vào bảng `lich_su_ai`\n& Ghi nhận token vào `token_usage`", w=210, h=40, bold=True)
    draw_arrow_line(draw, [(c2 - 105, 500), (c1 + 95, 500)])
    
    # Lane 1: Render câu trả lời
    draw_action_node(draw, c1, 500, "Render câu trả lời Markdown trực quan\n(Hỗ trợ Copy code & Đặt câu hỏi tiếp)", w=190, h=40)
    draw_arrow_line(draw, [(c1, 520), (c1, 560)])
    
    draw_final_node(draw, c1, 575)
    
    img.save(out_path, quality=95)
    print("Saved:", out_path)

if __name__ == "__main__":
    gen_activity_cham_diem_ai("hinh_3_17_activity_cham_diem_ai.png")
    gen_activity_nop_bai("hinh_3_16_activity_nop_bai.png")
    gen_activity_giao_bai_tap("hinh_3_15_activity_giao_bai_tap.png")
    gen_activity_ai_tutor("hinh_3_18_activity_ai_tutor.png")
    print("All 4 Activity Diagrams generated in exact reference style!")

