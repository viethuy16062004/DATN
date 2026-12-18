# -*- coding: utf-8 -*-
import os
from PIL import Image, ImageDraw, ImageFont

def draw_rounded_rectangle(draw, xy, corner_radius, fill=None, outline=None, width=1):
    x0, y0, x1, y1 = xy
    draw.rounded_rectangle([x0, y0, x1, y1], radius=corner_radius, fill=fill, outline=outline, width=width)

def draw_arrow(draw, start, end, color=(70, 80, 95), width=3, arrow_size=10, bidirectional=False):
    x0, y0 = start
    x1, y1 = end
    draw.line([(x0, y0), (x1, y1)], fill=color, width=width)
    import math
    angle = math.atan2(y1 - y0, x1 - x0)
    
    # Arrowhead at end
    p1 = (x1 - arrow_size * math.cos(angle - math.pi / 6), y1 - arrow_size * math.sin(angle - math.pi / 6))
    p2 = (x1 - arrow_size * math.cos(angle + math.pi / 6), y1 - arrow_size * math.sin(angle + math.pi / 6))
    draw.polygon([(x1, y1), p1, p2], fill=color)

    if bidirectional:
        # Arrowhead at start
        angle_start = math.atan2(y0 - y1, x0 - x1)
        p1_s = (x0 - arrow_size * math.cos(angle_start - math.pi / 6), y0 - arrow_size * math.sin(angle_start - math.pi / 6))
        p2_s = (x0 - arrow_size * math.cos(angle_start + math.pi / 6), y0 - arrow_size * math.sin(angle_start + math.pi / 6))
        draw.polygon([(x0, y0), p1_s, p2_s], fill=color)

def generate_diagram(output_path):
    # Canvas dimensions: 1800 x 1350 for crisp high-resolution presentation
    W, H = 1800, 1350
    img = Image.new("RGB", (W, H), (250, 252, 255))
    draw = ImageDraw.Draw(img)

    # Fonts
    font_path = r"C:\Windows\Fonts\segoeui.ttf"
    font_bold_path = r"C:\Windows\Fonts\segoeuib.ttf"
    
    f_title = ImageFont.truetype(font_bold_path, 34)
    f_subtitle = ImageFont.truetype(font_path, 20)
    f_section = ImageFont.truetype(font_bold_path, 22)
    f_block_title = ImageFont.truetype(font_bold_path, 18)
    f_text = ImageFont.truetype(font_path, 15)
    f_text_bold = ImageFont.truetype(font_bold_path, 15)
    f_badge = ImageFont.truetype(font_bold_path, 13)

    # Header Box
    draw_rounded_rectangle(draw, (50, 30, W - 50, 110), corner_radius=16, fill=(240, 246, 255), outline=(190, 215, 250), width=2)
    draw.text((W // 2, 55), "KIẾN TRÚC ĐA DỊCH VỤ PHÂN TÁCH (DECOUPLED 3 TẦNG)", fill=(0, 51, 136), font=f_title, anchor="mm")
    draw.text((W // 2, 90), "Hệ thống Quản lý Học tập Thông minh Ứng dụng AI (Smart LMS / AI Classroom)", fill=(90, 110, 140), font=f_subtitle, anchor="mm")

    # ================= 1. FRONTEND TIER (TOP) =================
    fe_y0, fe_y1 = 150, 330
    draw_rounded_rectangle(draw, (50, fe_y0, W - 50, fe_y1), corner_radius=20, fill=(255, 255, 255), outline=(200, 220, 245), width=2)
    # Header tag
    draw_rounded_rectangle(draw, (70, fe_y0 - 15, 420, fe_y0 + 20), corner_radius=8, fill=(0, 85, 204))
    draw.text((245, fe_y0 + 2), "1. TẦNG TRÌNH DIỄN (FRONTEND SPA)", fill=(255, 255, 255), font=f_section, anchor="mm")

    # 3 User Sub-boxes
    roles = [
        ("GIAO DIỆN GIẢNG VIÊN", ["Quản lý lớp học, cấp mã lớp, mời email", "Giao bài tập đa lớp + AI Soạn đề", "Chấm điểm bài nộp + AI Semantic Grading", "AI Phân tích học lực & phổ điểm lớp"], (235, 243, 255), (0, 70, 180)),
        ("GIAO DIỆN SINH VIÊN", ["Xem chi tiết bài tập & nộp bài (code/file)", "Lộ trình hoạt động AI hôm nay (Ca học)", "Cảnh báo nguy cơ trượt môn (< 6.0 điểm)", "Trợ lý Gia sư AI 24/7 (AI Tutor & Code Review)"], (235, 250, 245), (10, 140, 90)),
        ("GIAO DIỆN QUẢN TRỊ VIÊN (ADMIN)", ["Dashboard thống kê tổng thể toàn trường", "Quản lý người dùng (Sinh viên, Giảng viên)", "Quản lý danh mục lớp học hệ thống", "Giám sát nhật ký AI Token tiêu thụ"], (248, 240, 255), (120, 40, 180))
    ]
    box_w = 520
    for i, (title, items, bg_col, text_col) in enumerate(roles):
        bx0 = 80 + i * (box_w + 40)
        bx1 = bx0 + box_w
        draw_rounded_rectangle(draw, (bx0, fe_y0 + 40, bx1, fe_y1 - 25), corner_radius=14, fill=bg_col, outline=text_col, width=1)
        draw.text((bx0 + 20, fe_y0 + 65), title, fill=text_col, font=f_block_title)
        for j, item in enumerate(items):
            draw.text((bx0 + 25, fe_y0 + 95 + j * 24), f"• {item}", fill=(50, 60, 75), font=f_text)

    # Tag bottom
    draw.text((W // 2, fe_y1 - 10), "Công nghệ: React 19 • Vite • Tailwind CSS • Lucide Icons • Recharts • Single-Page Application (SPA)", fill=(120, 135, 155), font=f_badge, anchor="mm")

    # ================= COMMUNICATION PROTOCOL BAR =================
    comm_y = 375
    draw_rounded_rectangle(draw, (300, comm_y - 25, W - 300, comm_y + 25), corner_radius=12, fill=(245, 247, 250), outline=(180, 195, 215), width=2)
    draw.text((W // 2, comm_y), "GIAO THỨC TRUYỀN THÔNG: RESTful API (HTTP / HTTPS) • ĐỊNH DẠNG JSON • BẢO MẬT STATELESS JWT BEARER TOKEN", fill=(40, 60, 90), font=f_text_bold, anchor="mm")

    # Connector arrows between FE and Protocol Bar
    draw_arrow(draw, (400, fe_y1 + 2), (400, comm_y - 25), color=(0, 102, 204), width=3, bidirectional=True)
    draw_arrow(draw, (W // 2, fe_y1 + 2), (W // 2, comm_y - 25), color=(0, 102, 204), width=3, bidirectional=True)
    draw_arrow(draw, (W - 400, fe_y1 + 2), (W - 400, comm_y - 25), color=(0, 102, 204), width=3, bidirectional=True)

    # Connector arrows between Protocol Bar and Backend
    be_y0, be_y1 = 445, 1060
    draw_arrow(draw, (400, comm_y + 25), (400, be_y0 - 2), color=(0, 102, 204), width=3, bidirectional=True)
    draw_arrow(draw, (W // 2, comm_y + 25), (W // 2, be_y0 - 2), color=(0, 102, 204), width=3, bidirectional=True)
    draw_arrow(draw, (W - 400, comm_y + 25), (W - 400, be_y0 - 2), color=(0, 102, 204), width=3, bidirectional=True)

    # ================= 2. BACKEND 3-TIER (CENTER) =================
    draw_rounded_rectangle(draw, (50, be_y0, W - 50, be_y1), corner_radius=20, fill=(255, 255, 255), outline=(170, 195, 235), width=2)
    # Header tag
    draw_rounded_rectangle(draw, (70, be_y0 - 15, 540, be_y0 + 20), corner_radius=8, fill=(0, 51, 136))
    draw.text((305, be_y0 + 2), "2. TẦNG MÁY CHỦ XỬ LÝ (BACKEND REST API)", fill=(255, 255, 255), font=f_section, anchor="mm")

    # --- TIER 1: CONTROLLER LAYER ---
    c_y0, c_y1 = be_y0 + 40, be_y0 + 205
    draw_rounded_rectangle(draw, (80, c_y0, W - 80, c_y1), corner_radius=14, fill=(245, 250, 255), outline=(180, 210, 245), width=2)
    draw.text((105, c_y0 + 25), "2.1. CONTROLLER LAYER (Presentation / API Endpoint Layer)", fill=(0, 51, 136), font=f_block_title)
    draw.text((105, c_y0 + 50), "Nhiệm vụ: Định tuyến REST Endpoints, Xác thực JWT (BoLocJwt), Kiểm tra tính hợp lệ DTO Validation (@Valid), Xử lý lỗi toàn cục", fill=(90, 105, 125), font=f_text)

    ctrl_boxes = [
        ("DieuKhienXacThuc\n/api/xac-thuc (Login, Register)"),
        ("DieuKhienLopHoc\n/api/lop-hoc (CRUD, Mã lớp)"),
        ("DieuKhienBaiTap\n/api/bai-tap (Giao đa lớp, AI)"),
        ("DieuKhienChamDiem\n/api/cham-diem (Rubric, AI)"),
        ("DieuKhienAi\n/api/ai (Chat, Soạn đề, Lộ trình)"),
        ("DieuKhienQuanTri\n/api/quan-tri (Users, System)")
    ]
    cb_w = 250
    for idx, cname in enumerate(ctrl_boxes):
        cbx0 = 100 + idx * (cb_w + 22)
        cbx1 = cbx0 + cb_w
        draw_rounded_rectangle(draw, (cbx0, c_y0 + 75, cbx1, c_y1 - 18), corner_radius=10, fill=(255, 255, 255), outline=(190, 210, 235), width=1)
        lines = cname.split("\n")
        draw.text((cbx0 + 12, c_y0 + 92), lines[0], fill=(0, 60, 140), font=f_text_bold)
        draw.text((cbx0 + 12, c_y0 + 115), lines[1], fill=(110, 125, 145), font=f_badge)

    # Arrow Down to Service
    s_y0, s_y1 = c_y1 + 45, c_y1 + 235
    for arrow_x in [300, 600, 900, 1200, 1500]:
        draw_arrow(draw, (arrow_x, c_y1), (arrow_x, s_y0), color=(0, 85, 180), width=3, bidirectional=True)

    # --- TIER 2: SERVICE LAYER ---
    draw_rounded_rectangle(draw, (80, s_y0, W - 80, s_y1), corner_radius=14, fill=(253, 250, 245), outline=(230, 200, 160), width=2)
    draw.text((105, s_y0 + 25), "2.2. SERVICE LAYER (Business Logic & Core Processing)", fill=(160, 70, 0), font=f_block_title)
    draw.text((105, s_y0 + 50), "Nhiệm vụ: Xử lý nghiệp vụ logic, Quản lý giao dịch ACID (@Transactional), Điều phối AI, Bóc tách tệp tin (.docx, .xlsx, zip code)", fill=(110, 95, 80), font=f_text)

    srv_boxes = [
        ("DichVuXacThuc\nBCrypt, JWT Provider"),
        ("DichVuLopHoc\nCấp mã lớp, Mời email"),
        ("DichVuBaiTap\nĐiều phối giao đa lớp"),
        ("DichVuTepTin\nZipStream, Đọc docx/xlsx"),
        ("DichVuChamDiem\nAI Semantic Grading"),
        ("DichVuAi\nPrompt Engine, Gemini API")
    ]
    for idx, sname in enumerate(srv_boxes):
        sbx0 = 100 + idx * (cb_w + 22)
        sbx1 = sbx0 + cb_w
        draw_rounded_rectangle(draw, (sbx0, s_y0 + 75, sbx1, s_y1 - 18), corner_radius=10, fill=(255, 255, 255), outline=(225, 190, 150), width=1)
        lines = sname.split("\n")
        draw.text((sbx0 + 12, s_y0 + 92), lines[0], fill=(160, 60, 0), font=f_text_bold)
        draw.text((sbx0 + 12, s_y0 + 115), lines[1], fill=(120, 100, 85), font=f_badge)

    # Arrow Down to Repository
    r_y0, r_y1 = s_y1 + 45, s_y1 + 185
    for arrow_x in [300, 600, 900, 1200, 1500]:
        draw_arrow(draw, (arrow_x, s_y1), (arrow_x, r_y0), color=(0, 120, 70), width=3, bidirectional=True)

    # --- TIER 3: REPOSITORY LAYER ---
    draw_rounded_rectangle(draw, (80, r_y0, W - 80, r_y1), corner_radius=14, fill=(245, 253, 248), outline=(180, 225, 200), width=2)
    draw.text((105, r_y0 + 25), "2.3. REPOSITORY LAYER (Data Access Layer - Spring Data JPA & Hibernate ORM)", fill=(0, 120, 60), font=f_block_title)
    draw.text((105, r_y0 + 50), "Nhiệm vụ: Trừu tượng hóa truy vấn CSDL, Ánh xạ đối tượng Java Entity (ORM), Cache tầng 1/tầng 2, Chống SQL Injection tuyệt đối", fill=(80, 110, 95), font=f_text)

    repo_boxes = [
        ("NguoiDungRepository\nSpring Data JPA"),
        ("LopHocRepository\nThanhVienLopRepo"),
        ("BaiTapRepository\nTienDoRepository"),
        ("BaiNopRepository\nUpload File Record"),
        ("ChamDiemRepository\nRubric & Scores"),
        ("LichSuAiRepository\nAI Token & Log Tracking")
    ]
    for idx, rname in enumerate(repo_boxes):
        rbx0 = 100 + idx * (cb_w + 22)
        rbx1 = rbx0 + cb_w
        draw_rounded_rectangle(draw, (rbx0, r_y0 + 75, rbx1, r_y1 - 18), corner_radius=10, fill=(255, 255, 255), outline=(175, 215, 190), width=1)
        lines = rname.split("\n")
        draw.text((rbx0 + 12, r_y0 + 92), lines[0], fill=(0, 110, 50), font=f_text_bold)
        draw.text((rbx0 + 12, r_y0 + 115), lines[1], fill=(100, 125, 110), font=f_badge)

    # ================= 3. DATABASE & AI GATEWAY (BOTTOM) =================
    bot_y0, bot_y1 = 1110, 1300
    
    # Left Bottom: MySQL Database
    db_x0, db_x1 = 50, 950
    draw_rounded_rectangle(draw, (db_x0, bot_y0, db_x1, bot_y1), corner_radius=18, fill=(255, 255, 255), outline=(160, 190, 230), width=2)
    draw_rounded_rectangle(draw, (db_x0 + 20, bot_y0 - 15, db_x0 + 440, bot_y0 + 20), corner_radius=8, fill=(0, 80, 160))
    draw.text((db_x0 + 230, bot_y0 + 2), "3. CƠ SỞ DỮ LIỆU QUAN HỆ (MYSQL 8.0)", fill=(255, 255, 255), font=f_block_title, anchor="mm")
    
    db_tables_text = [
        "• Lược đồ chuẩn hóa 3NF: nguoi_dung, lop_hoc, thanh_vien_lop, bai_tap, bai_nop, cham_diem, thong_bao, tien_do, lich_su_ai",
        "• Bảng mã ký tự đa ngôn ngữ: utf8mb4_unicode_ci (Hỗ trợ tiếng Việt tuyệt đối, lưu trữ toàn vẹn dữ liệu)",
        "• Chỉ mục Index tối ưu hóa truy vấn, Quản lý toàn vẹn khóa ngoại (FK), Kết nối Connection Pool HikariCP"
    ]
    for k, dbt in enumerate(db_tables_text):
        draw.text((db_x0 + 25, bot_y0 + 40 + k * 35), dbt, fill=(40, 55, 75), font=f_text)

    # Right Bottom: Generative AI Services
    ai_x0, ai_x1 = 1000, W - 50
    draw_rounded_rectangle(draw, (ai_x0, bot_y0, ai_x1, bot_y1), corner_radius=18, fill=(255, 255, 255), outline=(210, 170, 240), width=2)
    draw_rounded_rectangle(draw, (ai_x0 + 20, bot_y0 - 15, ai_x0 + 490, bot_y0 + 20), corner_radius=8, fill=(120, 30, 180))
    draw.text((ai_x0 + 255, bot_y0 + 2), "4. DỊCH VỤ TRÍ TUỆ NHÂN TẠO (GOOGLE GEMINI AI)", fill=(255, 255, 255), font=f_block_title, anchor="mm")

    ai_features_text = [
        "• Mô hình xử lý: Google Gemini 2.0 Flash / 1.5 Flash (Độ trễ < 2s, Cửa sổ ngữ cảnh 1 triệu tokens)",
        "• AI Soạn đề bài tập: Tự sinh tiêu đề, mục tiêu, yêu cầu, test cases và Rubric thang điểm chuẩn",
        "• AI Semantic Grading: Đọc hiểu code/tệp nộp thật, phát hiện lỗi sai cụ thể, gợi ý điểm & lời phê sư phạm",
        "• Trợ lý Gia sư AI 24/7 (AI Tutor) & Lộ trình học tập cứu điểm cá nhân hóa (Cảnh báo điểm < 6.0)"
    ]
    for k, ait in enumerate(ai_features_text):
        draw.text((ai_x0 + 25, bot_y0 + 35 + k * 30), ait, fill=(60, 40, 80), font=f_text)

    # Connecting Arrows from Backend to DB and AI
    # From Repository to DB
    draw_arrow(draw, (500, be_y1), (500, bot_y0), color=(0, 100, 180), width=4, bidirectional=True)
    draw.text((515, (be_y1 + bot_y0) // 2), "JDBC / SQL (Queries & Transactions)", fill=(0, 70, 140), font=f_badge, anchor="lm")

    # From Service Layer to AI Service
    draw_arrow(draw, (1400, be_y1), (1400, bot_y0), color=(140, 40, 200), width=4, bidirectional=True)
    draw.text((1415, (be_y1 + bot_y0) // 2), "REST API / JSON (Structured Prompt & Code Context)", fill=(120, 30, 170), font=f_badge, anchor="lm")

    img.save(output_path, "PNG", dpi=(300, 300))
    print(f"Successfully generated architecture diagram at: {output_path}")

if __name__ == '__main__':
    generate_diagram(r"c:\Users\DELL\OneDrive\Máy tính\DATN\quanlyhoctap\kien_truc_he_thong_decoupled.png")

