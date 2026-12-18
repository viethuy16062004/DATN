# -*- coding: utf-8 -*-
"""
Tạo các hình ảnh sơ đồ minh họa kỹ thuật cho Chương 4 bằng PIL (300 DPI, màu sắc chuẩn Design System).
"""
from PIL import Image, ImageDraw, ImageFont
import os

def get_font(size, bold=False):
    font_candidates = [
        "C:/Windows/Fonts/arialbd.ttf" if bold else "C:/Windows/Fonts/arial.ttf",
        "C:/Windows/Fonts/timesbd.ttf" if bold else "C:/Windows/Fonts/times.ttf",
        "C:/Windows/Fonts/segoeuib.ttf" if bold else "C:/Windows/Fonts/segoeui.ttf"
    ]
    for p in font_candidates:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def tao_hinh_trien_khai_cloud():
    w, h = 1800, 1050
    im = Image.new('RGB', (w, h), '#FFFFFF')
    draw = ImageDraw.Draw(im)

    font_title = get_font(34, bold=True)
    font_box_title = get_font(24, bold=True)
    font_sub = get_font(19, bold=False)
    font_badge = get_font(18, bold=True)

    # Cloud boundary
    draw.rounded_rectangle([40, 30, w - 40, h - 30], radius=25, outline='#2563EB', width=4, fill='#F8FAFC')
    draw.text((w // 2, 75), "KIẾN TRÚC TRIỂN KHAI HẠ TẦNG CLOUD (RAILWAY, CLOUDINARY & GEMINI AI)", fill='#1E40AF', font=font_title, anchor='mm')

    boxes = [
        {"x1": 80, "y1": 150, "x2": 520, "y2": 480, "title": "CLIENT APPLICATION", "sub": "Web: React 18 + Vite (HTTPS)\nMobile: Expo Android APK\nState: Context API + Axios\nUI: Tailwind CSS 3.4", "bg": "#EFF6FF", "bc": "#3B82F6", "tc": "#1D4ED8", "badge": "FRONTEND & MOBILE"},
        {"x1": 660, "y1": 150, "x2": 1140, "y2": 480, "title": "SPRING BOOT BACKEND", "sub": "Spring Boot 3.2.5 (Java 21)\nSpring Security + JWT (RBAC)\nREST API Controllers\nRailway Cloud Container", "bg": "#ECFDF5", "bc": "#10B981", "tc": "#047857", "badge": "CORE BACKEND (PORT 8080)"},
        {"x1": 1280, "y1": 150, "x2": 1720, "y2": 480, "title": "AI GATEWAY SERVICE", "sub": "Node.js / Express Proxy\nBảo mật GEMINI_API_KEY\nChống nghẽn & Rate Limiting\nRailway Node Service (5000)", "bg": "#FEF3C7", "bc": "#F59E0B", "tc": "#B45309", "badge": "AI GATEWAY PROXY"},
        {"x1": 80, "y1": 600, "x2": 520, "y2": 930, "title": "CLOUDINARY CDN MEDIA", "sub": "Lưu trữ tệp đa phương tiện:\n- Đề bài & Bài nộp sinh viên\n- Avatar đại diện người dùng\n- Ảnh bìa không gian lớp học", "bg": "#FFEDD5", "bc": "#F97316", "tc": "#C2410C", "badge": "STORAGE CLOUD"},
        {"x1": 660, "y1": 600, "x2": 1140, "y2": 930, "title": "MYSQL 8.0 CLOUD DB", "sub": "Railway Managed Database\nChuẩn hóa 3NF (10 bảng thực thể)\nAuto Backup & SSL Connection\nChỉ mục tối ưu hiệu năng", "bg": "#F5F3FF", "bc": "#8B5CF6", "tc": "#6D28D9", "badge": "RELATIONAL DATABASE"},
        {"x1": 1280, "y1": 600, "x2": 1720, "y2": 930, "title": "GOOGLE GEMINI AI API", "sub": "Gemini 1.5 / 3.8 Flash LLM\n- Chấm điểm Semantic Grading\n- Phân tích lỗ hổng kiến thức\n- Trợ lý Gia sư ảo AI Tutor 24/7", "bg": "#FEE2E2", "bc": "#EF4444", "tc": "#B91C1C", "badge": "GOOGLE GENAI ENGINE"}
    ]

    for b in boxes:
        draw.rounded_rectangle([b["x1"], b["y1"], b["x2"], b["y2"]], radius=16, fill=b["bg"], outline=b["bc"], width=3)
        draw.rounded_rectangle([b["x1"] + 20, b["y1"] + 20, b["x2"] - 20, b["y1"] + 60], radius=8, fill=b["bc"])
        draw.text(((b["x1"] + b["x2"]) // 2, b["y1"] + 40), b["badge"], fill='#FFFFFF', font=font_badge, anchor='mm')
        draw.text(((b["x1"] + b["x2"]) // 2, b["y1"] + 95), b["title"], fill=b["tc"], font=font_box_title, anchor='mm')
        lines = b["sub"].split('\n')
        curr_y = b["y1"] + 145
        for l in lines:
            draw.text((b["x1"] + 30, curr_y), l, fill='#1E293B', font=font_sub)
            curr_y += 36

    # Arrows
    def draw_arrow(x1, y1, x2, y2, label=""):
        draw.line([x1, y1, x2, y2], fill='#475569', width=4)
        if x1 < x2:
            draw.polygon([(x2, y2), (x2 - 14, y2 - 7), (x2 - 14, y2 + 7)], fill='#475569')
        elif x1 > x2:
            draw.polygon([(x2, y2), (x2 + 14, y2 - 7), (x2 + 14, y2 + 7)], fill='#475569')
        elif y1 < y2:
            draw.polygon([(x2, y2), (x2 - 7, y2 - 14), (x2 + 7, y2 - 14)], fill='#475569')
        if label:
            mx, my = (x1 + x2) // 2, (y1 + y2) // 2
            draw.text((mx, my - 16), label, fill='#0F172A', font=font_badge, anchor='mm')

    # Connections
    draw_arrow(520, 315, 660, 315, "REST API (JWT)")
    draw_arrow(1140, 315, 1280, 315, "Internal HTTP")
    draw_arrow(900, 480, 900, 600, "JPA / JDBC SSL")
    draw_arrow(300, 480, 300, 600, "Upload / View URL")
    draw_arrow(1500, 480, 1500, 600, "REST API Gemini")

    im.save("hinh_4_15_trien_khai_cloud.png", quality=100)
    print("Tao thanh cong hinh_4_15_trien_khai_cloud.png")

def tao_hinh_danh_gia_ai():
    w, h = 1600, 900
    im = Image.new('RGB', (w, h), '#FFFFFF')
    draw = ImageDraw.Draw(im)

    font_title = get_font(30, bold=True)
    font_axis = get_font(20, bold=True)
    font_cat = get_font(18, bold=True)
    font_val = get_font(18, bold=True)
    font_legend = get_font(19, bold=False)

    draw.text((w // 2, 50), "BIỂU ĐỒ ĐÁNH GIÁ CHẤT LƯỢNG CHẤM ĐIỂM AI VÀ HỎI ĐÁP GIA SƯ ẢO (100 MẪU)", fill='#0F172A', font=font_title, anchor='mm')

    # Chart Area
    ox, oy = 140, 750
    chart_w, chart_h = 1350, 560
    draw.line([ox, oy, ox + chart_w, oy], fill='#334155', width=3)
    draw.line([ox, oy, ox, oy - chart_h], fill='#334155', width=3)

    # Grid & Y ticks (50% to 100%)
    for pct in range(50, 101, 10):
        y_pos = oy - int((pct - 50) / 50 * chart_h)
        draw.line([ox, y_pos, ox + chart_w, y_pos], fill='#E2E8F0', width=1)
        draw.text((ox - 20, y_pos), f"{pct}%", fill='#64748B', font=font_axis, anchor='rm')

    cats = [
        "Đúng cú pháp\n& cấu trúc code",
        "Đầy đủ ý theo\nRubric biểu điểm",
        "Phát hiện chính xác\nlỗ hổng logic",
        "Lời nhận xét sư phạm\ngợi mở Socratic",
        "Thời gian phản hồi\n(< 2.5 giây)"
    ]
    val_gemini = [95.2, 91.8, 88.5, 93.4, 96.5]
    val_rule = [81.0, 76.5, 69.0, 73.2, 70.0]

    bar_w = 75
    gap = 260
    start_x = ox + 90

    for i in range(len(cats)):
        cx = start_x + i * gap
        # Gemini bar
        h_gemini = int((val_gemini[i] - 50) / 50 * chart_h)
        draw.rounded_rectangle([cx, oy - h_gemini, cx + bar_w, oy], radius=6, fill='#2563EB')
        draw.text((cx + bar_w // 2, oy - h_gemini - 14), f"{val_gemini[i]}%", fill='#1D4ED8', font=font_val, anchor='mm')

        # Baseline bar
        h_rule = int((val_rule[i] - 50) / 50 * chart_h)
        draw.rounded_rectangle([cx + bar_w + 15, oy - h_rule, cx + 2 * bar_w + 15, oy], radius=6, fill='#94A3B8')
        draw.text((cx + bar_w + 15 + bar_w // 2, oy - h_rule - 14), f"{val_rule[i]}%", fill='#475569', font=font_val, anchor='mm')

        # Category labels
        lines = cats[i].split('\n')
        draw.text((cx + bar_w + 5, oy + 28), lines[0], fill='#0F172A', font=font_cat, anchor='mm')
        if len(lines) > 1:
            draw.text((cx + bar_w + 5, oy + 54), lines[1], fill='#0F172A', font=font_cat, anchor='mm')

    # Legend
    draw.rounded_rectangle([920, 110, 1480, 175], radius=10, fill='#F8FAFC', outline='#CBD5E1', width=2)
    draw.rectangle([940, 130, 975, 155], fill='#2563EB')
    draw.text((990, 142), "Google Gemini AI Flash (Hệ thống đề xuất)", fill='#0F172A', font=font_legend, anchor='lm')
    draw.rectangle([1260, 130, 1295, 155], fill='#94A3B8')
    draw.text((1310, 142), "Baseline luật cứng", fill='#0F172A', font=font_legend, anchor='lm')

    im.save("hinh_4_16_danh_gia_ai.png", quality=100)
    print("Tao thanh cong hinh_4_16_danh_gia_ai.png")

if __name__ == "__main__":
    tao_hinh_trien_khai_cloud()
    tao_hinh_danh_gia_ai()

