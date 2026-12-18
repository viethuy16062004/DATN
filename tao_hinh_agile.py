# -*- coding: utf-8 -*-
import os
from PIL import Image, ImageDraw, ImageFont

def draw_rounded_rectangle(draw, xy, corner_radius, fill=None, outline=None, width=2):
    draw.rounded_rectangle(xy, radius=corner_radius, fill=fill, outline=outline, width=width)

def draw_arrow(draw, start, end, color=(0, 102, 204), width=3, arrow_size=12):
    import math
    x0, y0 = start
    x1, y1 = end
    draw.line([(x0, y0), (x1, y1)], fill=color, width=width)
    angle = math.atan2(y1 - y0, x1 - x0)
    p1 = (x1 - arrow_size * math.cos(angle - math.pi / 6), y1 - arrow_size * math.sin(angle - math.pi / 6))
    p2 = (x1 - arrow_size * math.cos(angle + math.pi / 6), y1 - arrow_size * math.sin(angle + math.pi / 6))
    draw.polygon([(x1, y1), p1, p2], fill=color)

def generate_agile_diagram(output_path):
    W, H = 1800, 1050
    img = Image.new("RGB", (W, H), (252, 254, 255))
    draw = ImageDraw.Draw(img)

    font_path = r"C:\Windows\Fonts\segoeui.ttf"
    font_bold_path = r"C:\Windows\Fonts\segoeuib.ttf"
    
    f_title = ImageFont.truetype(font_bold_path, 32)
    f_sub = ImageFont.truetype(font_path, 18)
    f_sprint_num = ImageFont.truetype(font_bold_path, 22)
    f_sprint_title = ImageFont.truetype(font_bold_path, 16)
    f_item = ImageFont.truetype(font_path, 14)
    f_badge = ImageFont.truetype(font_bold_path, 13)
    f_bottom = ImageFont.truetype(font_bold_path, 15)

    # Header Box
    draw_rounded_rectangle(draw, (50, 25, W - 50, 115), corner_radius=16, fill=(240, 246, 255), outline=(190, 215, 250), width=2)
    draw.text((W // 2, 55), "QUY TRÌNH PHÁT TRIỂN PHẦN MỀM AGILE / SCRUM", fill=(0, 51, 136), font=f_title, anchor="mm")
    draw.text((W // 2, 92), "Hệ sinh thái 5 chu kỳ Sprint phát triển phần mềm - Hệ thống Quản lý Học tập Thông minh (Smart LMS)", fill=(80, 105, 135), font=f_sub, anchor="mm")

    sprints = [
        {
            "num": "SPRINT 1",
            "name": "Khởi Tạo Nền Tảng\nKiến Trúc & Xác Thực",
            "theme_color": (0, 85, 204),
            "bg_color": (245, 250, 255),
            "border_color": (170, 205, 245),
            "items": [
                "Khảo sát nghiệp vụ đào tạo thực tế",
                "Thiết kế CSDL quan hệ 3NF (ERD)",
                "Thiết lập khung Spring Boot 3 & React 19",
                "Cấu hình môi trường Docker Compose",
                "Phân hệ Đăng ký, Đăng nhập (JWT & RBAC)"
            ],
            "output": "Đầu ra: Nền tảng Core + Module Auth"
        },
        {
            "num": "SPRINT 2",
            "name": "Quản Lý Lớp Học &\nGiao Bài Tập Đa Lớp",
            "theme_color": (0, 120, 160),
            "bg_color": (242, 252, 255),
            "border_color": (160, 220, 240),
            "items": [
                "Nghiệp vụ tạo lớp, cấp mã lớp tự động",
                "Cơ chế mời qua email & duyệt thành viên",
                "Giao bài tập đồng thời cho nhiều lớp học",
                "Thanh tìm kiếm nhanh & lọc trạng thái lớp",
                "Trình soạn thảo bài tập hỗ trợ Markdown"
            ],
            "output": "Đầu ra: Phân hệ Lớp học & Giao bài"
        },
        {
            "num": "SPRINT 3",
            "name": "Nộp Bài, Bóc Tách File\n& Trợ Lý Gia Sư AI",
            "theme_color": (150, 70, 0),
            "bg_color": (255, 250, 243),
            "border_color": (240, 200, 150),
            "items": [
                "Module nộp bài trực tuyến đa định dạng",
                "Bóc tách văn bản .docx & bảng tính .xlsx",
                "Giải nén tự động kho mã nguồn .zip",
                "Tích hợp kết nối Google Gemini API",
                "Trợ lý Gia sư AI 24/7 (Tutor & Code Review)"
            ],
            "output": "Đầu ra: Nộp bài, Bóc tách tệp & AI Tutor"
        },
        {
            "num": "SPRINT 4",
            "name": "AI Semantic Grading\n& Lộ Trình Cứu Điểm",
            "theme_color": (120, 30, 180),
            "bg_color": (253, 245, 255),
            "border_color": (220, 175, 245),
            "items": [
                "AI Semantic Grading đọc hiểu code thật",
                "Phát hiện lỗi sai cụ thể & sinh lời phê",
                "Đề xuất điểm số & Rubric theo tiêu chí",
                "AI Phân tích học lực & phổ điểm lớp học",
                "Lộ trình học tập AI hôm nay (Cảnh báo < 6.0đ)"
            ],
            "output": "Đầu ra: Bộ tính năng Trí tuệ Nhân tạo cốt lõi"
        },
        {
            "num": "SPRINT 5",
            "name": "Kiểm Thử Toàn Diện\nĐóng Gói & Hoàn Thiện",
            "theme_color": (0, 130, 70),
            "bg_color": (245, 253, 248),
            "border_color": (165, 225, 195),
            "items": [
                "Kiểm thử chức năng toàn diện (E2E)",
                "Kiểm thử hiệu năng API với Postman",
                "Tối ưu truy vấn MySQL & Connection Pool",
                "Đóng gói 1 lệnh chạy qua Docker Compose",
                "Hoàn thành báo cáo toàn văn & Bảo vệ đồ án"
            ],
            "output": "Đầu ra: Sản phẩm hoàn chỉnh & Triển khai"
        }
    ]

    card_w = 310
    card_gap = 32
    start_x = 55
    y_top = 160
    y_bottom = 850

    for idx, sp in enumerate(sprints):
        x0 = start_x + idx * (card_w + card_gap)
        x1 = x0 + card_w
        
        draw_rounded_rectangle(draw, (x0, y_top, x1, y_bottom), corner_radius=18, fill=sp["bg_color"], outline=sp["border_color"], width=2)
        
        draw_rounded_rectangle(draw, (x0 + 15, y_top + 15, x1 - 15, y_top + 65), corner_radius=10, fill=sp["theme_color"])
        draw.text(((x0 + x1) // 2, y_top + 40), sp["num"], fill=(255, 255, 255), font=f_sprint_num, anchor="mm")
        
        names = sp["name"].split("\n")
        draw.text(((x0 + x1) // 2, y_top + 95), names[0], fill=sp["theme_color"], font=f_sprint_title, anchor="mm")
        if len(names) > 1:
            draw.text(((x0 + x1) // 2, y_top + 120), names[1], fill=sp["theme_color"], font=f_sprint_title, anchor="mm")

        draw.line([(x0 + 20, y_top + 145), (x1 - 20, y_top + 145)], fill=sp["border_color"], width=1)

        curr_y = y_top + 165
        for item in sp["items"]:
            draw.ellipse([x0 + 20, curr_y + 4, x0 + 28, curr_y + 12], fill=sp["theme_color"])
            if len(item) > 38:
                parts = item.split(" ", 4)
                line1 = " ".join(parts[:4])
                line2 = " ".join(parts[4:])
                draw.text((x0 + 35, curr_y), line1, fill=(45, 55, 70), font=f_item)
                curr_y += 22
                draw.text((x0 + 35, curr_y), line2, fill=(45, 55, 70), font=f_item)
                curr_y += 34
            else:
                draw.text((x0 + 35, curr_y), item, fill=(45, 55, 70), font=f_item)
                curr_y += 44

        draw_rounded_rectangle(draw, (x0 + 12, y_bottom - 75, x1 - 12, y_bottom - 18), corner_radius=10, fill=(255, 255, 255), outline=sp["theme_color"], width=1)
        draw.text(((x0 + x1) // 2, y_bottom - 47), sp["output"], fill=sp["theme_color"], font=f_badge, anchor="mm")

        if idx < len(sprints) - 1:
            ax0 = x1 + 4
            ax1 = x1 + card_gap - 4
            ay = (y_top + y_bottom) // 2 - 40
            draw_arrow(draw, (ax0, ay), (ax1, ay), color=(0, 102, 204), width=3, arrow_size=10)

    # Bottom bar
    bar_y0, bar_y1 = 890, 995
    draw_rounded_rectangle(draw, (50, bar_y0, W - 50, bar_y1), corner_radius=16, fill=(243, 247, 253), outline=(180, 205, 235), width=2)
    draw.text((W // 2, bar_y0 + 35), "VÒNG LẶP CẢI TIẾN LIÊN TỤC (CONTINUOUS TESTING & FEEDBACK LOOP)", fill=(0, 60, 150), font=f_bottom, anchor="mm")
    draw.text((W // 2, bar_y0 + 70), "Mỗi Sprint đều bao gồm đầy đủ các pha: Lập kế hoạch (Plan) ➔ Phát triển (Build) ➔ Kiểm thử (Test) ➔ Đánh giá (Review) & Cải tiến", fill=(75, 95, 120), font=f_sub, anchor="mm")

    img.save(output_path, "PNG", dpi=(300, 300))
    print(f"Successfully generated updated Agile diagram at: {output_path}")

if __name__ == '__main__':
    generate_agile_diagram(r"c:\Users\DELL\OneDrive\Máy tính\DATN\quanlyhoctap\quy_trinh_agilescrum_du_an.png")
