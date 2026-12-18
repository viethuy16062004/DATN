# -*- coding: utf-8 -*-
import os
import math
from PIL import Image, ImageDraw, ImageFont

def get_font(size, bold=False):
    # Try finding Windows TrueType fonts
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

def draw_stickman(draw, cx, cy, label, sub_label=None):
    r = 16
    # Head
    draw.ellipse((cx - r, cy - 40 - r, cx + r, cy - 40 + r), outline=(0, 0, 0), width=2, fill=(255, 255, 255))
    # Body
    draw.line((cx, cy - 40 + r, cx, cy + 10), fill=(0, 0, 0), width=2)
    # Arms
    draw.line((cx - 24, cy - 18, cx + 24, cy - 18), fill=(0, 0, 0), width=2)
    # Legs
    draw.line((cx, cy + 10, cx - 20, cy + 45), fill=(0, 0, 0), width=2)
    draw.line((cx, cy + 10, cx + 20, cy + 45), fill=(0, 0, 0), width=2)
    
    # Label
    font_main = get_font(13, bold=True)
    draw_centered_text(draw, cx, cy + 60, label, font_main, (0, 0, 0))
    if sub_label:
        font_sub = get_font(11, bold=False)
        draw_centered_text(draw, cx, cy + 76, sub_label, font_sub, (70, 70, 70))

def draw_external_actor(draw, cx, cy, label, sub_label=None, w=150, h=55):
    x0, y0 = cx - w//2, cy - h//2
    x1, y1 = cx + w//2, cy + h//2
    draw.rectangle([x0, y0, x1, y1], outline=(0, 0, 0), width=2, fill=(250, 250, 255))
    font_tag = get_font(11, bold=False)
    draw_centered_text(draw, cx, cy - 12, "<<external actor>>", font_tag, (80, 80, 80))
    font_main = get_font(13, bold=True)
    draw_centered_text(draw, cx, cy + 8, label, font_main, (0, 0, 0))
    if sub_label:
        font_sub = get_font(10, bold=False)
        draw_centered_text(draw, cx, cy + 22, sub_label, font_sub, (100, 100, 100))
    return (x0, y0, x1, y1)

def draw_centered_text(draw, cx, cy, text, font, fill=(0, 0, 0)):
    lines = text.split('\n')
    line_heights = []
    line_widths = []
    for l in lines:
        bbox = draw.textbbox((0, 0), l, font=font)
        line_widths.append(bbox[2] - bbox[0])
        line_heights.append(bbox[3] - bbox[1])
    total_h = sum(line_heights) + (len(lines) - 1) * 4
    start_y = cy - total_h / 2
    cur_y = start_y
    for i, l in enumerate(lines):
        w = line_widths[i]
        draw.text((cx - w / 2, cur_y), l, font=font, fill=fill)
        cur_y += line_heights[i] + 4

def draw_uc_oval(draw, cx, cy, text, rx=110, ry=24, is_primary=False, fill=(255, 255, 255)):
    outline_color = (0, 51, 136) if is_primary else (0, 0, 0)
    bg_fill = (240, 246, 255) if is_primary else fill
    width = 2 if is_primary else 1
    draw.ellipse((cx - rx, cy - ry, cx + rx, cy + ry), outline=outline_color, width=width, fill=bg_fill)
    font = get_font(12, bold=is_primary)
    text_color = (0, 40, 110) if is_primary else (0, 0, 0)
    draw_centered_text(draw, cx, cy, text, font, text_color)
    return (cx, cy, rx, ry)

def draw_solid_line(draw, x1, y1, x2, y2, color=(0, 0, 0), width=1):
    draw.line((x1, y1, x2, y2), fill=color, width=width)

def draw_dashed_arrow(draw, x1, y1, x2, y2, label=None, color=(70, 70, 70)):
    # Calculate distance and angle
    dx = x2 - x1
    dy = y2 - y1
    dist = math.hypot(dx, dy)
    if dist < 1:
        return
    dash_len = 6
    gap_len = 4
    step = dash_len + gap_len
    num_steps = int(dist // step)
    
    ux = dx / dist
    uy = dy / dist
    
    for i in range(num_steps):
        s_x = x1 + i * step * ux
        s_y = y1 + i * step * uy
        e_x = s_x + dash_len * ux
        e_y = s_y + dash_len * uy
        draw.line((s_x, s_y, e_x, e_y), fill=color, width=1)
        
    # Draw arrow head at (x2, y2)
    arrow_size = 9
    angle = math.atan2(dy, dx)
    p1 = (x2 - arrow_size * math.cos(angle - math.pi / 6), y2 - arrow_size * math.sin(angle - math.pi / 6))
    p2 = (x2 - arrow_size * math.cos(angle + math.pi / 6), y2 - arrow_size * math.sin(angle + math.pi / 6))
    draw.line((x2, y2, p1[0], p1[1]), fill=color, width=1)
    draw.line((x2, y2, p2[0], p2[1]), fill=color, width=1)
    
    # Label
    if label:
        mid_x = (x1 + x2) / 2
        mid_y = (y1 + y2) / 2 - 10
        font = get_font(10, bold=False)
        draw_centered_text(draw, mid_x, mid_y, label, font, (100, 100, 100))

def create_base_canvas(w=1050, h=380, title="Phân hệ Chức năng"):
    img = Image.new("RGB", (w, h), (255, 255, 255))
    draw = ImageDraw.Draw(img)
    # System boundary box
    box_x0 = 170
    box_y0 = 30
    box_x1 = w - 190 if w > 900 else w - 40
    box_y1 = h - 25
    draw.rectangle([box_x0, box_y0, box_x1, box_y1], outline=(60, 60, 60), width=2, fill=(255, 255, 255))
    
    # Header bar of system boundary
    draw.rectangle([box_x0, box_y0, box_x0 + 360, box_y0 + 26], fill=(235, 240, 250), outline=(60, 60, 60), width=1)
    font_title = get_font(12, bold=True)
    draw.text((box_x0 + 10, box_y0 + 5), f"Hệ thống Smart LMS: {title}", font=font_title, fill=(0, 40, 100))
    
    return img, draw, box_x0, box_y0, box_x1, box_y1

# ================= 1. UC GV 01: Quản lý lớp học & Duyệt SV =================
def draw_uc_gv_01():
    img, draw, bx0, by0, bx1, by1 = create_base_canvas(1050, 400, "Quản lý Lớp học & Thành viên")
    # Actor: Giảng viên
    draw_stickman(draw, 85, 180, "Giảng viên", "«ROLE_GIAO_VIEN»")
    
    # Main UC
    m_x, m_y = 350, 180
    draw_uc_oval(draw, m_x, m_y, "Quản lý Lớp học &\nPhê duyệt sinh viên", rx=120, ry=32, is_primary=True)
    draw_solid_line(draw, 125, 180, m_x - 120, m_y, width=2)
    
    # Sub UCs
    sub1 = draw_uc_oval(draw, 680, 85, "Tạo lớp học & Cấp mã mời\n(Class Code 6 ký tự)", rx=125, ry=26)
    sub2 = draw_uc_oval(draw, 680, 150, "Cập nhật thông tin &\nẢnh nền đại diện lớp", rx=120, ry=24)
    sub3 = draw_uc_oval(draw, 680, 225, "Phê duyệt sinh viên\nvào lớp học", rx=120, ry=24)
    sub4 = draw_uc_oval(draw, 680, 305, "Quản lý danh sách &\nLoại bỏ sinh viên khỏi lớp", rx=125, ry=26)
    
    draw_dashed_arrow(draw, m_x + 100, m_y - 20, 680 - 125, 85, "<<include>>")
    draw_dashed_arrow(draw, m_x + 115, m_y - 8, 680 - 120, 150, "<<include>>")
    draw_dashed_arrow(draw, m_x + 115, m_y + 8, 680 - 120, 225, "<<include>>")
    draw_dashed_arrow(draw, m_x + 100, m_y + 20, 680 - 125, 305, "<<extend>>")
    
    img.save("hinh_uc_gv_01_quan_ly_lop.png")
    print("Saved hinh_uc_gv_01_quan_ly_lop.png")

# ================= 2. UC GV 02: Giao bài tập đa lớp =================
def draw_uc_gv_02():
    img, draw, bx0, by0, bx1, by1 = create_base_canvas(1080, 400, "Biên soạn & Giao bài tập đa lớp")
    draw_stickman(draw, 85, 180, "Giảng viên", "«ROLE_GIAO_VIEN»")
    
    m_x, m_y = 350, 180
    draw_uc_oval(draw, m_x, m_y, "Biên soạn &\nGiao bài tập đa lớp", rx=115, ry=32, is_primary=True)
    draw_solid_line(draw, 125, 180, m_x - 115, m_y, width=2)
    
    sub1 = draw_uc_oval(draw, 670, 85, "Soạn đề bài Markdown\n& Tiêu chí Rubric", rx=120, ry=26)
    sub2 = draw_uc_oval(draw, 670, 150, "Cấu hình Hạn nộp\n(Deadline) & Thang điểm", rx=125, ry=24)
    sub3 = draw_uc_oval(draw, 670, 225, "Đính kèm tệp đề bài\n& Tài liệu hướng dẫn", rx=120, ry=24)
    sub4 = draw_uc_oval(draw, 670, 305, "Chọn áp dụng đồng thời\ncho nhiều lớp học", rx=125, ry=26)
    
    draw_dashed_arrow(draw, m_x + 100, m_y - 20, 670 - 120, 85, "<<include>>")
    draw_dashed_arrow(draw, m_x + 110, m_y - 8, 670 - 125, 150, "<<include>>")
    draw_dashed_arrow(draw, m_x + 110, m_y + 8, 670 - 120, 225, "<<include>>")
    draw_dashed_arrow(draw, m_x + 100, m_y + 20, 670 - 125, 305, "<<extend>>")
    
    # External Actor: File Storage
    draw_external_actor(draw, 960, 225, "File Storage", "Dịch vụ tệp tin")
    draw_dashed_arrow(draw, 670 + 120, 225, 960 - 75, 225)
    
    img.save("hinh_uc_gv_02_giao_bai_tap.png")
    print("Saved hinh_uc_gv_02_giao_bai_tap.png")

# ================= 3. UC GV 03: Tiếp nhận & Bóc tách tệp nộp bài =================
def draw_uc_gv_03():
    img, draw, bx0, by0, bx1, by1 = create_base_canvas(1080, 400, "Tiếp nhận & Bóc tách tệp nộp bài")
    draw_stickman(draw, 85, 180, "Giảng viên", "«ROLE_GIAO_VIEN»")
    
    m_x, m_y = 350, 180
    draw_uc_oval(draw, m_x, m_y, "Tiếp nhận &\nBóc tách bài nộp của lớp", rx=120, ry=32, is_primary=True)
    draw_solid_line(draw, 125, 180, m_x - 120, m_y, width=2)
    
    sub1 = draw_uc_oval(draw, 670, 95, "Xem danh sách bài nộp\n& Trạng thái nộp muộn", rx=125, ry=26)
    sub2 = draw_uc_oval(draw, 670, 180, "Tự động giải nén\nTệp mã nguồn .zip", rx=120, ry=24)
    sub3 = draw_uc_oval(draw, 670, 265, "Render cây thư mục &\nCode Viewer tô màu cú pháp", rx=130, ry=26)
    
    draw_dashed_arrow(draw, m_x + 105, m_y - 20, 670 - 125, 95, "<<include>>")
    draw_dashed_arrow(draw, m_x + 120, m_y, 670 - 120, 180, "<<include>>")
    draw_dashed_arrow(draw, m_x + 105, m_y + 20, 670 - 130, 265, "<<include>>")
    
    draw_external_actor(draw, 960, 180, "File Storage", "Giải nén tệp")
    draw_dashed_arrow(draw, 670 + 120, 180, 960 - 75, 180)
    
    img.save("hinh_uc_gv_03_boc_tach_tep.png")
    print("Saved hinh_uc_gv_03_boc_tach_tep.png")

# ================= 4. UC GV 04: Chấm điểm bài nộp & AI Semantic Grading =================
def draw_uc_gv_04():
    img, draw, bx0, by0, bx1, by1 = create_base_canvas(1100, 420, "Chấm điểm bài nộp & AI Semantic Grading")
    draw_stickman(draw, 85, 190, "Giảng viên", "«ROLE_GIAO_VIEN»")
    
    m_x, m_y = 350, 190
    draw_uc_oval(draw, m_x, m_y, "Chấm điểm bài nộp &\nCông bố kết quả", rx=115, ry=32, is_primary=True)
    draw_solid_line(draw, 125, 190, m_x - 115, m_y, width=2)
    
    sub1 = draw_uc_oval(draw, 680, 85, "Nhập điểm số &\nNhận xét thủ công", rx=120, ry=24)
    sub2 = draw_uc_oval(draw, 680, 160, "AI Semantic Grading\n(Gợi ý điểm số & rubric)", rx=125, ry=26, fill=(255, 250, 240))
    sub3 = draw_uc_oval(draw, 680, 235, "Phân tích lỗi sai logic &\nLỗ hổng bảo mật code", rx=125, ry=24)
    sub4 = draw_uc_oval(draw, 680, 310, "Lưu & Công bố điểm số\n(Gửi thông báo đến SV)", rx=120, ry=24)
    
    draw_dashed_arrow(draw, m_x + 100, m_y - 25, 680 - 120, 85, "<<include>>")
    draw_dashed_arrow(draw, m_x + 115, m_y - 8, 680 - 125, 160, "<<extend>>", color=(180, 80, 0))
    draw_dashed_arrow(draw, m_x + 115, m_y + 8, 680 - 125, 235, "<<extend>>")
    draw_dashed_arrow(draw, m_x + 100, m_y + 25, 680 - 120, 310, "<<include>>")
    
    # External Actor: Google Gemini AI
    draw_external_actor(draw, 980, 195, "Google Gemini AI", "gemini-2.5-flash")
    draw_dashed_arrow(draw, 680 + 125, 160, 980 - 75, 185)
    draw_dashed_arrow(draw, 680 + 125, 235, 980 - 75, 205)
    
    img.save("hinh_uc_gv_04_cham_diem_ai.png")
    print("Saved hinh_uc_gv_04_cham_diem_ai.png")

# ================= 5. UC GV 05: Thống kê phổ điểm & Xuất bảng điểm =================
def draw_uc_gv_05():
    img, draw, bx0, by0, bx1, by1 = create_base_canvas(1050, 380, "Thống kê phổ điểm & Báo cáo")
    draw_stickman(draw, 85, 180, "Giảng viên", "«ROLE_GIAO_VIEN»")
    
    m_x, m_y = 350, 180
    draw_uc_oval(draw, m_x, m_y, "Thống kê phổ điểm &\nQuản lý kết quả lớp", rx=115, ry=32, is_primary=True)
    draw_solid_line(draw, 125, 180, m_x - 115, m_y, width=2)
    
    sub1 = draw_uc_oval(draw, 680, 100, "Xem biểu đồ phổ điểm\nphân bố (Cột & Tỷ lệ)", rx=125, ry=26)
    sub2 = draw_uc_oval(draw, 680, 180, "Phân loại sinh viên &\nCảnh báo nguy cơ học tập", rx=125, ry=24)
    sub3 = draw_uc_oval(draw, 680, 260, "Xuất bảng điểm tổng kết\nra tệp Excel (.xlsx)", rx=125, ry=24)
    
    draw_dashed_arrow(draw, m_x + 105, m_y - 20, 680 - 125, 100, "<<include>>")
    draw_dashed_arrow(draw, m_x + 115, m_y, 680 - 125, 180, "<<include>>")
    draw_dashed_arrow(draw, m_x + 105, m_y + 20, 680 - 125, 260, "<<include>>")
    
    img.save("hinh_uc_gv_05_thong_ke_diem.png")
    print("Saved hinh_uc_gv_05_thong_ke_diem.png")

# ================= 6. UC SV 01: Tham gia lớp học & Dashboard cảnh báo =================
def draw_uc_sv_01():
    img, draw, bx0, by0, bx1, by1 = create_base_canvas(1050, 400, "Tham gia lớp học & Dashboard học tập")
    draw_stickman(draw, 85, 180, "Sinh viên", "«ROLE_SINH_VIEN»")
    
    m_x, m_y = 350, 180
    draw_uc_oval(draw, m_x, m_y, "Tham gia lớp học &\nTheo dõi Dashboard cá nhân", rx=125, ry=32, is_primary=True)
    draw_solid_line(draw, 125, 180, m_x - 125, m_y, width=2)
    
    sub1 = draw_uc_oval(draw, 680, 85, "Nhập mã mời Class Code\nđể xin gia nhập lớp", rx=125, ry=24)
    sub2 = draw_uc_oval(draw, 680, 155, "Xem danh sách lớp học\nđang tham gia", rx=120, ry=24)
    sub3 = draw_uc_oval(draw, 680, 230, "Theo dõi Deadline Tracker\n& Tiến độ hoàn thành", rx=125, ry=24)
    sub4 = draw_uc_oval(draw, 680, 305, "Cảnh báo nguy cơ trượt môn\n(Huy hiệu đỏ khi điểm < 6.0)", rx=130, ry=26, fill=(255, 245, 245))
    
    draw_dashed_arrow(draw, m_x + 110, m_y - 22, 680 - 125, 85, "<<include>>")
    draw_dashed_arrow(draw, m_x + 120, m_y - 8, 680 - 120, 155, "<<include>>")
    draw_dashed_arrow(draw, m_x + 120, m_y + 8, 680 - 125, 230, "<<include>>")
    draw_dashed_arrow(draw, m_x + 110, m_y + 22, 680 - 130, 305, "<<extend>>", color=(180, 20, 20))
    
    img.save("hinh_uc_sv_01_tham_gia_lop.png")
    print("Saved hinh_uc_sv_01_tham_gia_lop.png")

# ================= 7. UC SV 02: Nộp bài tập trực tuyến đa định dạng =================
def draw_uc_sv_02():
    img, draw, bx0, by0, bx1, by1 = create_base_canvas(1080, 400, "Nộp bài tập trực tuyến")
    draw_stickman(draw, 85, 180, "Sinh viên", "«ROLE_SINH_VIEN»")
    
    m_x, m_y = 350, 180
    draw_uc_oval(draw, m_x, m_y, "Nộp bài tập trực tuyến\nđa định dạng", rx=115, ry=32, is_primary=True)
    draw_solid_line(draw, 125, 180, m_x - 115, m_y, width=2)
    
    sub1 = draw_uc_oval(draw, 670, 85, "Xem yêu cầu đề bài\n& Tải tài liệu hướng dẫn", rx=120, ry=24)
    sub2 = draw_uc_oval(draw, 670, 155, "Kéo thả tải tệp bài làm\n(.zip, code, <= 50MB)", rx=125, ry=24)
    sub3 = draw_uc_oval(draw, 670, 230, "Xác nhận nộp bài &\nGhi nhận mốc thời gian", rx=120, ry=24)
    sub4 = draw_uc_oval(draw, 670, 305, "Xem lịch sử nộp bài &\nTrạng thái (Đúng hạn/Muộn)", rx=125, ry=24)
    
    draw_dashed_arrow(draw, m_x + 100, m_y - 20, 670 - 120, 85, "<<include>>")
    draw_dashed_arrow(draw, m_x + 115, m_y - 8, 670 - 125, 155, "<<include>>")
    draw_dashed_arrow(draw, m_x + 115, m_y + 8, 670 - 120, 230, "<<include>>")
    draw_dashed_arrow(draw, m_x + 100, m_y + 20, 670 - 125, 305, "<<include>>")
    
    draw_external_actor(draw, 960, 190, "File Storage", "Lưu trữ tệp bài nộp")
    draw_dashed_arrow(draw, 670 + 125, 155, 960 - 75, 180)
    draw_dashed_arrow(draw, 670 + 120, 230, 960 - 75, 200)
    
    img.save("hinh_uc_sv_02_nop_bai_tap.png")
    print("Saved hinh_uc_sv_02_nop_bai_tap.png")

# ================= 8. UC SV 03: Tra cứu kết quả điểm & lỗi sai =================
def draw_uc_sv_03():
    img, draw, bx0, by0, bx1, by1 = create_base_canvas(1050, 380, "Tra cứu kết quả điểm & Lỗi sai")
    draw_stickman(draw, 85, 180, "Sinh viên", "«ROLE_SINH_VIEN»")
    
    m_x, m_y = 350, 180
    draw_uc_oval(draw, m_x, m_y, "Tra cứu kết quả điểm số\n& Phân tích đánh giá", rx=120, ry=32, is_primary=True)
    draw_solid_line(draw, 125, 180, m_x - 120, m_y, width=2)
    
    sub1 = draw_uc_oval(draw, 680, 100, "Xem điểm số chính thức\n& Nhận xét của giảng viên", rx=125, ry=26)
    sub2 = draw_uc_oval(draw, 680, 180, "Xem chi tiết bảng phân tích\nlỗi logic & lỗ hổng code", rx=125, ry=26)
    sub3 = draw_uc_oval(draw, 680, 260, "Theo dõi lịch sử cải thiện\n& Cập nhật điểm Dashboard", rx=125, ry=24)
    
    draw_dashed_arrow(draw, m_x + 105, m_y - 20, 680 - 125, 100, "<<include>>")
    draw_dashed_arrow(draw, m_x + 120, m_y, 680 - 125, 180, "<<include>>")
    draw_dashed_arrow(draw, m_x + 105, m_y + 20, 680 - 125, 260, "<<include>>")
    
    img.save("hinh_uc_sv_03_tra_cuu_diem.png")
    print("Saved hinh_uc_sv_03_tra_cuu_diem.png")

# ================= 9. UC SV 04: Trợ lý Gia sư ảo AI Tutor 24/7 =================
def draw_uc_sv_04():
    img, draw, bx0, by0, bx1, by1 = create_base_canvas(1100, 400, "Trợ lý Gia sư ảo AI Tutor 24/7")
    draw_stickman(draw, 85, 180, "Sinh viên", "«ROLE_SINH_VIEN»")
    
    m_x, m_y = 350, 180
    draw_uc_oval(draw, m_x, m_y, "Tương tác với Trợ lý\nGia sư ảo AI Tutor 24/7", rx=120, ry=32, is_primary=True, fill=(255, 250, 240))
    draw_solid_line(draw, 125, 180, m_x - 120, m_y, width=2)
    
    sub1 = draw_uc_oval(draw, 680, 90, "Hỏi đáp khái niệm lý thuyết\n& Kiến thức học phần", rx=125, ry=24)
    sub2 = draw_uc_oval(draw, 680, 160, "Giải thích lỗi biên dịch code\ntheo gợi mở sư phạm", rx=125, ry=24)
    sub3 = draw_uc_oval(draw, 680, 230, "Gợi ý thuật toán &\nKhông giải hộ bài tập", rx=120, ry=24)
    sub4 = draw_uc_oval(draw, 680, 300, "Lưu trữ lịch sử hội thoại\n(Bảng `lich_su_ai`)", rx=120, ry=24)
    
    draw_dashed_arrow(draw, m_x + 105, m_y - 20, 680 - 125, 90, "<<include>>")
    draw_dashed_arrow(draw, m_x + 118, m_y - 6, 680 - 125, 160, "<<include>>")
    draw_dashed_arrow(draw, m_x + 118, m_y + 6, 680 - 120, 230, "<<include>>")
    draw_dashed_arrow(draw, m_x + 105, m_y + 20, 680 - 120, 300, "<<include>>")
    
    draw_external_actor(draw, 980, 180, "Google Gemini AI", "gemini-2.5-flash")
    draw_dashed_arrow(draw, 680 + 125, 160, 980 - 75, 175)
    draw_dashed_arrow(draw, 680 + 120, 230, 980 - 75, 190)
    
    img.save("hinh_uc_sv_04_ai_tutor.png")
    print("Saved hinh_uc_sv_04_ai_tutor.png")

# ================= 10. UC CHUNG 01: Đăng ký & Đăng nhập xác thực JWT =================
def draw_uc_chung_01():
    img, draw, bx0, by0, bx1, by1 = create_base_canvas(1050, 420, "Đăng ký, Đăng nhập & Xác thực hệ thống")
    draw_stickman(draw, 85, 130, "Người dùng", "«SV / GV / Admin»")
    
    m_x, m_y = 350, 200
    draw_uc_oval(draw, m_x, m_y, "Đăng ký, Đăng nhập &\nXác thực hệ thống", rx=115, ry=32, is_primary=True)
    draw_solid_line(draw, 125, 140, m_x - 115, m_y - 10, width=2)
    
    sub1 = draw_uc_oval(draw, 680, 80, "Đăng ký tài khoản mới\nbằng Email học tập", rx=120, ry=24)
    sub2 = draw_uc_oval(draw, 680, 150, "Đăng nhập xác thực JWT\n(Mã hóa BCrypt)", rx=120, ry=24)
    sub3 = draw_uc_oval(draw, 680, 225, "Phân quyền dựa trên vai trò\n(RBAC: SV, GV, Admin)", rx=125, ry=24)
    sub4 = draw_uc_oval(draw, 680, 300, "Làm mới phiên làm việc\n(Refresh Token)", rx=120, ry=24)
    sub5 = draw_uc_oval(draw, 680, 370, "Đăng xuất tài khoản an toàn\n(Thu hồi Token)", rx=120, ry=24)
    
    draw_dashed_arrow(draw, m_x + 100, m_y - 25, 680 - 120, 80, "<<extend>>")
    draw_dashed_arrow(draw, m_x + 115, m_y - 12, 680 - 120, 150, "<<include>>")
    draw_dashed_arrow(draw, m_x + 115, m_y + 8, 680 - 125, 225, "<<include>>")
    draw_dashed_arrow(draw, m_x + 105, m_y + 20, 680 - 120, 300, "<<include>>")
    draw_dashed_arrow(draw, m_x + 95, m_y + 30, 680 - 120, 370, "<<include>>")
    
    img.save("hinh_uc_chung_01_xac_thuc.png")
    print("Saved hinh_uc_chung_01_xac_thuc.png")

# ================= 11. UC ADMIN 01: Quản trị người dùng & Giám sát Token =================
def draw_uc_admin_01():
    img, draw, bx0, by0, bx1, by1 = create_base_canvas(1080, 400, "Quản trị người dùng & Giám sát tài nguyên")
    draw_stickman(draw, 85, 180, "Quản trị viên", "«ROLE_ADMIN»")
    
    m_x, m_y = 350, 180
    draw_uc_oval(draw, m_x, m_y, "Quản trị hệ thống &\nGiám sát tài nguyên AI", rx=120, ry=32, is_primary=True)
    draw_solid_line(draw, 125, 180, m_x - 120, m_y, width=2)
    
    sub1 = draw_uc_oval(draw, 670, 85, "Quản lý danh sách người dùng\n(Khóa / Kích hoạt / Đổi vai trò)", rx=130, ry=26)
    sub2 = draw_uc_oval(draw, 670, 160, "Hỗ trợ đặt lại mật khẩu\n(Reset Password an toàn)", rx=125, ry=24)
    sub3 = draw_uc_oval(draw, 670, 235, "Giám sát số lượng Token\nGemini API & Chi phí", rx=125, ry=26, fill=(255, 250, 240))
    sub4 = draw_uc_oval(draw, 670, 310, "Xem nhật ký hệ thống\n(Audit Logs & Giám sát lỗi)", rx=125, ry=24)
    
    draw_dashed_arrow(draw, m_x + 105, m_y - 20, 670 - 130, 85, "<<include>>")
    draw_dashed_arrow(draw, m_x + 118, m_y - 6, 670 - 125, 160, "<<include>>")
    draw_dashed_arrow(draw, m_x + 118, m_y + 8, 670 - 125, 235, "<<include>>")
    draw_dashed_arrow(draw, m_x + 105, m_y + 22, 670 - 125, 310, "<<include>>")
    
    draw_external_actor(draw, 960, 235, "Google Gemini AI", "Quota & Token usage")
    draw_dashed_arrow(draw, 670 + 125, 235, 960 - 75, 235)
    
    img.save("hinh_uc_admin_01_quan_tri.png")
    print("Saved hinh_uc_admin_01_quan_tri.png")

if __name__ == "__main__":
    draw_uc_gv_01()
    draw_uc_gv_02()
    draw_uc_gv_03()
    draw_uc_gv_04()
    draw_uc_gv_05()
    draw_uc_sv_01()
    draw_uc_sv_02()
    draw_uc_sv_03()
    draw_uc_sv_04()
    draw_uc_chung_01()
    draw_uc_admin_01()
    print("All 11 individual Use Case diagrams generated successfully!")

