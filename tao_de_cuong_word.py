# -*- coding: utf-8 -*-
import docx
from docx.shared import Inches, Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def create_element(name):
    return OxmlElement(name)

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(f'<w:tcMar {nsdecls("w")}><w:top w:w="{top}" w:type="dxa"/><w:bottom w:w="{bottom}" w:type="dxa"/><w:left w:w="{left}" w:type="dxa"/><w:right w:w="{right}" w:type="dxa"/></w:tcMar>')
    tcPr.append(tcMar)

def set_cell_borders(cell, top=None, bottom=None, left=None, right=None):
    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = parse_xml(f'<w:tcBorders {nsdecls("w")}>'
                          f'<w:top w:val="{top or "single"}" w:sz="4" w:space="0" w:color="D3D3D3"/>'
                          f'<w:bottom w:val="{bottom or "single"}" w:sz="4" w:space="0" w:color="D3D3D3"/>'
                          f'<w:left w:val="{left or "none"}" w:sz="0" w:space="0" w:color="auto"/>'
                          f'<w:right w:val="{right or "none"}" w:sz="0" w:space="0" w:color="auto"/>'
                          f'</w:tcBorders>')
    tcPr.append(tcBorders)

def build_docx(output_path):
    doc = docx.Document()
    
    # Page setup: A4, standard thesis margins (Left 3cm, Right 2cm, Top 2cm, Bottom 2cm)
    for section in doc.sections:
        section.page_width = Cm(21.0)
        section.page_height = Cm(29.7)
        section.top_margin = Cm(2.0)
        section.bottom_margin = Cm(2.0)
        section.left_margin = Cm(3.0)
        section.right_margin = Cm(2.0)

    # Styles
    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Times New Roman'
    normal_style.font.size = Pt(13)
    normal_style.font.color.rgb = RGBColor(0x22, 0x22, 0x22)
    normal_style.paragraph_format.line_spacing = 1.3
    normal_style.paragraph_format.space_after = Pt(4)
    normal_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    # Helper functions for adding content
    def add_title(text, font_size=16, bold=True, color_rgb=(0, 0x33, 0x66), align=WD_ALIGN_PARAGRAPH.CENTER, space_before=12, space_after=6):
        p = doc.add_paragraph()
        p.alignment = align
        p.paragraph_format.space_before = Pt(space_before)
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.line_spacing = 1.2
        run = p.add_run(text)
        run.bold = bold
        run.font.name = 'Times New Roman'
        run.font.size = Pt(font_size)
        run.font.color.rgb = RGBColor(*color_rgb)
        return p

    def add_h1(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.bold = True
        run.font.name = 'Times New Roman'
        run.font.size = Pt(14)
        run.font.color.rgb = RGBColor(0x00, 0x33, 0x88)
        return p

    def add_h2(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(10)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.bold = True
        run.font.name = 'Times New Roman'
        run.font.size = Pt(13)
        run.font.color.rgb = RGBColor(0x11, 0x44, 0x99)
        return p

    def add_h3(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(6)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.bold = True
        run.italic = True
        run.font.name = 'Times New Roman'
        run.font.size = Pt(13)
        run.font.color.rgb = RGBColor(0x22, 0x22, 0x22)
        return p

    def add_body(text, bold_prefix="", italic=False, space_after=4):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.line_spacing = 1.3
        p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        if bold_prefix:
            r_bold = p.add_run(bold_prefix)
            r_bold.bold = True
            r_bold.font.name = 'Times New Roman'
            r_bold.font.size = Pt(13)
        if text:
            r_text = p.add_run(text)
            r_text.italic = italic
            r_text.font.name = 'Times New Roman'
            r_text.font.size = Pt(13)
        return p

    def add_bullet(text, bold_prefix=""):
        p = doc.add_paragraph(style='List Bullet')
        p.paragraph_format.space_before = Pt(1)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.line_spacing = 1.25
        p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        if bold_prefix:
            r_bold = p.add_run(bold_prefix)
            r_bold.bold = True
            r_bold.font.name = 'Times New Roman'
            r_bold.font.size = Pt(13)
        r_text = p.add_run(text)
        r_text.font.name = 'Times New Roman'
        r_text.font.size = Pt(13)
        return p

    # ================= COVER PAGE =================
    add_title("TRƯỜNG ĐẠI HỌC KIẾN TRÚC ĐÀ NẴNG", font_size=14, bold=True, color_rgb=(0, 0, 0), space_before=10, space_after=2)
    add_title("KHOA CÔNG NGHỆ THÔNG TIN", font_size=14, bold=True, color_rgb=(0, 0, 0), space_before=0, space_after=50)

    # Decorative Line / Space
    add_title("ĐỀ CƯƠNG ĐỒ ÁN TỐT NGHIỆP", font_size=18, bold=True, color_rgb=(0x99, 0x00, 0x00), space_before=20, space_after=10)
    add_title("ĐỀ TÀI: XÂY DỰNG HỆ THỐNG QUẢN LÝ HỌC TẬP THÔNG MINH ỨNG DỤNG AI", font_size=15, bold=True, color_rgb=(0x00, 0x33, 0x88), space_before=0, space_after=100)

    # Info box / table
    info_table = doc.add_table(rows=5, cols=2)
    info_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    info_table.autofit = False
    
    info_data = [
        ("Người hướng dẫn khoa học:", "ThS. Nguyễn Thị Xuân Thủy"),
        ("Sinh viên thực hiện:", "Trần Việt Huy"),
        ("Mã số sinh viên:", "2251220239"),
        ("Lớp:", "22CT5"),
        ("Khóa:", "2022")
    ]
    for row_idx, (label, val) in enumerate(info_data):
        row = info_table.rows[row_idx]
        cell_lbl, cell_val = row.cells[0], row.cells[1]
        cell_lbl.width = Cm(6.5)
        cell_val.width = Cm(8.0)
        
        p0 = cell_lbl.paragraphs[0]
        p0.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p0.paragraph_format.line_spacing = 1.3
        r0 = p0.add_run(label)
        r0.font.name = 'Times New Roman'
        r0.font.size = Pt(13)
        r0.bold = True
        
        p1 = cell_val.paragraphs[0]
        p1.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p1.paragraph_format.line_spacing = 1.3
        r1 = p1.add_run(val)
        r1.font.name = 'Times New Roman'
        r1.font.size = Pt(13)
        r1.bold = (row_idx in [0, 1])

    add_title("Đà Nẵng, năm 2026", font_size=13, bold=True, color_rgb=(0, 0, 0), space_before=110, space_after=0)
    doc.add_page_break()

    # ================= TABLE OF CONTENTS =================
    add_title("MỤC LỤC", font_size=16, bold=True, color_rgb=(0x00, 0x33, 0x88), space_before=10, space_after=14)
    toc_items = [
        ("1. GIỚI THIỆU TỔNG QUAN", "1"),
        ("2. MỤC TIÊU ĐỀ TÀI", "2"),
        ("    2.1. Mục tiêu tổng quát", "2"),
        ("    2.2. Mục tiêu cụ thể", "2"),
        ("    2.3. Ý nghĩa thực tiễn và Phạm vi ứng dụng của sản phẩm", "4"),
        ("3. ĐỐI TƯỢNG, PHẠM VI NGHIÊN CỨU", "5"),
        ("    3.1. Đối tượng nghiên cứu", "5"),
        ("    3.2. Phạm vi nghiên cứu", "5"),
        ("    3.3. Phương pháp nghiên cứu", "6"),
        ("4. NỘI DUNG NGHIÊN CỨU", "7"),
        ("5. KẾT QUẢ DỰ KIẾN CỦA ĐỒ ÁN", "11"),
        ("    5.1. Sản phẩm phần mềm và Mã nguồn (Software Deliverables)", "11"),
        ("    5.2. Các Phân hệ Chức năng Vận hành Thực tế", "12"),
        ("    5.3. Hồ sơ Tài liệu Kỹ thuật (Documentation)", "13"),
        ("6. KẾ HOẠCH THỰC HIỆN", "14"),
        ("7. TÀI LIỆU THAM KHẢO", "18")
    ]
    for title_text, page_num in toc_items:
        p = doc.add_paragraph()
        p.paragraph_format.line_spacing = 1.25
        p.paragraph_format.space_after = Pt(2)
        r1 = p.add_run(title_text)
        r1.font.name = 'Times New Roman'
        r1.font.size = Pt(12)
        if not title_text.startswith("    "):
            r1.bold = True
        # Leader dots
        dots_count = max(5, 75 - len(title_text))
        r2 = p.add_run(" " + "." * dots_count + " " + page_num)
        r2.font.name = 'Times New Roman'
        r2.font.size = Pt(11)

    doc.add_page_break()

    # ================= 1. GIỚI THIỆU TỔNG QUAN =================
    add_h1("1. GIỚI THIỆU TỔNG QUAN")
    add_body("Trong bối cảnh cuộc cách mạng công nghiệp lần thứ tư và làn sóng chuyển đổi số đang diễn ra sâu rộng trên phạm vi toàn cầu, lĩnh vực giáo dục đại học cũng không nằm ngoài xu thế đó. Mô hình giảng dạy truyền thống, vốn dựa chủ yếu vào tương tác trực tiếp trên giảng đường, đang dần được bổ sung và thay thế bởi các phương thức giáo dục số hiện đại (Digital Learning/E-Learning). Trong tiến trình chuyển dịch này, các hệ thống Quản lý Học tập (Learning Management System – LMS) đã khẳng định vai trò là hạ tầng công nghệ cốt lõi, không thể thiếu của phần lớn các trường đại học và cơ sở giáo dục trên thế giới.")
    add_body("Tuy nhiên, quá trình khảo sát thực tế và phân tích chuyên sâu các nền tảng LMS phổ biến hiện nay như Moodle, Blackboard hay Google Classroom cho thấy các hệ thống này, dù đã được triển khai rộng rãi, vẫn còn tồn tại một số hạn chế mang tính cố hữu, ảnh hưởng trực tiếp đến chất lượng và hiệu quả của cả công tác giảng dạy lẫn học tập:")
    add_bullet(" phần lớn các hệ thống LMS hiện tại chủ yếu đóng vai trò là “kho lưu trữ” tài liệu, slide bài giảng và là nơi tiếp nhận bài nộp đơn thuần mà chưa xây dựng được cơ chế chủ động thúc đẩy, hướng dẫn sinh viên tự học hay nhắc nhở thông minh dựa trên tiến độ thực tế của người học.", bold_prefix="• Tính thụ động và thiếu tương tác hai chiều:")
    add_bullet(" mỗi sinh viên có xuất phát điểm, năng lực tiếp thu và quỹ thời gian khác nhau, song hầu hết các hệ thống chỉ cung cấp một lộ trình học tập cào bằng cho toàn bộ lớp học. Sinh viên có học lực yếu dễ rơi vào tình trạng hổng kiến thức và nguy cơ trượt môn, trong khi sinh viên khá giỏi lại không được gợi ý mở rộng tiềm năng.", bold_prefix="• Thiếu tính cá nhân hóa (Personalization):")
    add_bullet(" giảng viên thường xuyên mất rất nhiều thời gian để xây dựng đề bài thực hành kèm thang điểm Rubric chi tiết, đồng thời phải chấm thủ công hàng trăm bài tập lập trình/báo cáo với các lỗi sai lặp lại, dẫn đến việc phản hồi nhận xét cho sinh viên bị chậm trễ hoặc chỉ dừng lại ở mức cho điểm số mà thiếu đi lời phê mang tính sư phạm.", bold_prefix="• Gánh nặng quá tải trong công tác biên soạn đề và chấm bài của Giảng viên:")
    add_bullet(" sinh viên gặp vướng mắc lý thuyết hay lỗi lập trình ngoài giờ lên lớp thường không có người trợ giúp kịp thời; trong khi đó giảng viên thiếu công cụ AI tổng hợp để phát hiện sớm các lỗ hổng kiến thức chung của cả lớp trước khi kỳ thi diễn ra.", bold_prefix="• Sự quá tải trong giải đáp thắc mắc và thiếu công cụ phân tích sớm:")
    add_body("Trước những hạn chế nêu trên, sự phát triển bùng nổ của Trí tuệ Nhân tạo (AI), đặc biệt là các Mô hình Ngôn ngữ Lớn thế hệ mới (Large Language Models – LLMs) như Google Gemini, đã mở ra cơ hội mang tính đột phá để tái định hình toàn diện trải nghiệm dạy và học. Việc tích hợp AI vào hệ thống LMS cho phép hiện thực hóa mô hình “Gia sư AI học tập 24/7” đồng hành cùng sinh viên, cung cấp lộ trình cứu điểm cá nhân hóa, đồng thời hỗ trợ đắc lực cho giảng viên trong việc tự động biên soạn đề bài thực hành chuẩn mực và phân tích mã nguồn/tài liệu bài nộp để gợi ý chấm điểm chính xác dựa trên lỗi sai thực tế.")
    add_body("Xuất phát từ nhu cầu thực tiễn cấp thiết đó, đề tài “Xây dựng hệ thống quản lý học tập thông minh ứng dụng AI (Smart LMS)” được lựa chọn thực hiện với mục tiêu xây dựng một giải pháp phần mềm hoàn chỉnh và hiện đại, kết hợp giữa kiến trúc đa dịch vụ (Multi-Service Architecture) sử dụng Spring Boot 3, Java 21, React 19, Tailwind CSS và năng lực xử lý ngôn ngữ tự nhiên của Trí tuệ Nhân tạo Google Gemini, nhằm giải quyết triệt để những khó khăn của cả sinh viên và giảng viên trong môi trường giáo dục đại học.")

    # ================= 2. MỤC TIÊU ĐỀ TÀI =================
    add_h1("2. MỤC TIÊU ĐỀ TÀI")
    add_h2("2.1. Mục tiêu tổng quát")
    add_body("Nghiên cứu, thiết kế và phát triển hoàn chỉnh Hệ thống Quản lý Học tập Thông minh Ứng dụng Trí tuệ Nhân tạo (Smart LMS / AI Classroom) kết nối tương tác toàn diện giữa Giảng viên và Sinh viên; ứng dụng AI thế hệ mới để hỗ trợ giảng viên trong công tác quản lý lớp học, soạn đề, chấm điểm, phân tích học lực; đồng thời cung cấp cho sinh viên không gian học tập số trực quan với trợ lý AI gia sư 24/7 và lộ trình học tập cá nhân hóa.")

    add_h2("2.2. Mục tiêu cụ thể bao gồm:")
    add_body("a) Xây dựng kiến trúc hệ thống đa dịch vụ hiện đại, tối ưu hiệu năng:", bold_prefix="")
    add_bullet("Thiết kế và triển khai kiến trúc Multi-services độc lập: Giao diện Web SPA tương tác cao (React 19, Vite, Tailwind CSS, Lucide Icons, Recharts), Hệ thống máy chủ xử lý dữ liệu và bảo mật tập trung (Spring Boot 3.2.x, Java 21, Spring Security, JWT, Spring Data JPA) và Cổng dịch vụ Trí tuệ Nhân tạo (Node.js/Express AI Gateway kết hợp dịch vụ tích hợp Google Gemini API trực tiếp từ Backend), kết nối cơ sở dữ liệu quan hệ MySQL 8.0, đóng gói và triển khai đồng bộ qua Docker Compose.")

    add_body("b) Phát triển phân hệ Quản lý Lớp học và Giảng dạy dành cho Giảng viên (Teacher Portal):", bold_prefix="")
    add_bullet(" tạo lớp học, cấp mã lớp tự động, thiết lập cơ chế kiểm soát bảo mật vào lớp (chỉ cho phép sinh viên được mời qua email hoặc tham gia qua mã lớp), quản lý danh sách thành viên và kiểm duyệt sinh viên.", bold_prefix="• Quản lý Lớp học Chuyên nghiệp:")
    add_bullet(" giao bài tập đồng thời cho một hoặc nhiều lớp học với thanh tìm kiếm và lọc lớp trực quan; tích hợp AI tự động biên soạn đề bài theo chủ đề và độ khó kèm thang điểm Rubric; hỗ trợ soạn thảo định dạng Markdown kết hợp bộ công cụ chèn nhanh và chế độ xem trước trực quan.", bold_prefix="• Giao bài tập Đa lớp & AI Soạn đề Tự động:")
    add_bullet(" tiếp nhận bài nộp đa dạng (văn bản, tệp .docx, .xlsx, kho mã nguồn .zip, plain text); trích xuất nội dung tự động để AI phân tích đối chiếu với yêu cầu đề bài; phát hiện lỗi sai thực tế (thiếu validate, thiếu try-catch, lỗi logic, cấu trúc code) và gợi ý điểm số, bảng Rubric cùng lời phê sư phạm giúp giảng viên chấm bài nhanh chóng và chuẩn xác.", bold_prefix="• Chấm điểm Thông minh ứng dụng AI Semantic Grading:")
    add_bullet(" tổng hợp kết quả học tập của toàn lớp, thống kê phổ điểm, chỉ ra các lỗ hổng kiến thức chung và đưa ra khuyến nghị phương pháp giảng dạy phù hợp.", bold_prefix="• Trợ lý AI Phân tích Lớp học:")

    add_body("c) Phát triển phân hệ Không gian Học tập Cá nhân hóa dành cho Sinh viên (Student Portal):", bold_prefix="")
    add_bullet(" tham gia lớp bằng mã lớp hoặc qua lời mời email/thông báo; tích hợp hộp thoại xem trước thông tin lớp học (giảng viên, mô tả, số lượng bài tập) trước khi xác nhận vào lớp.", bold_prefix="• Tham gia Lớp học An toàn:")
    add_bullet(" theo dõi danh sách bài tập theo trạng thái (chưa nộp, đã nộp, quá hạn); nộp bài linh hoạt bằng văn bản, file tài liệu hoặc mã nguồn lập trình; xem kết quả chấm điểm và lời phê chi tiết của giảng viên.", bold_prefix="• Quản lý Bài tập & Nộp bài Trực tuyến:")
    add_bullet(" tự động phân tích kết quả học tập và các bài tập sắp hết hạn để phân chia ca học theo khung giờ, kích hoạt cơ chế cảnh báo nguy cơ trượt môn (< 6.0 điểm) và cung cấp kế hoạch bứt phá điểm số cá nhân hóa.", bold_prefix="• Lộ trình Hoạt động AI Hôm nay (AI Daily Roadmap):")
    add_bullet(" hộp thoại trò chuyện trực tiếp với AI; giải đáp các thắc mắc lý thuyết, giải thích thuật ngữ, hướng dẫn phương pháp giải bài tập và hỗ trợ phân tích, phát hiện lỗi cú pháp trong mã nguồn lập trình.", bold_prefix="• Trợ lý Gia sư AI (AI Tutor 24/7):")
    add_bullet(" trực quan hóa điểm số, tỷ lệ hoàn thành bài tập và biểu đồ năng suất học tập.", bold_prefix="• Theo dõi Tiến độ Học tập Cá nhân:")

    add_body("d) Xây dựng phân hệ Quản trị Hệ thống (Admin Portal):", bold_prefix="")
    add_bullet("Cung cấp giao diện quản trị viên giúp quản lý tài khoản người dùng (Sinh viên, Giảng viên, Admin), quản lý toàn bộ các lớp học trên hệ thống, giám sát nhật ký hoạt động AI (AI Logs, lượng token tiêu thụ) và thống kê hoạt động toàn trường.")

    add_h2("2.3. Ý nghĩa thực tiễn và Phạm vi ứng dụng của sản phẩm")
    add_h3("Ý nghĩa về mặt học thuật và công nghệ")
    add_bullet("Giúp sinh viên làm chủ quy trình phát triển một sản phẩm phần mềm Full-stack hoàn chỉnh theo chuẩn doanh nghiệp; làm chủ các công nghệ web tiên tiến (Spring Boot 3, Java 21, React 19, Tailwind CSS) và kỹ thuật tích hợp Trí tuệ Nhân tạo Tạo sinh (Generative AI, Prompt Engineering, Semantic Analysis, Structured Output JSON).")
    add_bullet("Đóng góp một mô hình mẫu về việc ứng dụng AI vào hệ thống LMS theo hướng thiết thực: hỗ trợ cả quy trình giảng dạy của giáo viên lẫn tự học của sinh viên.")

    add_h3("Ý nghĩa thực tiễn đối với người học (Sinh viên)")
    add_bullet("Có trợ lý ảo đồng hành 24/7 giải tỏa vướng mắc học tập và sửa lỗi lập trình ngay lập tức.")
    add_bullet("Xóa bỏ tình trạng quên deadline và thụ động nhờ có Lộ trình hoạt động AI hôm nay và cảnh báo cứu điểm kịp thời.")
    add_bullet("Nâng cao rõ rệt kết quả học tập và điểm số thông qua các nhận xét chi tiết sau mỗi bài nộp.")

    add_h3("Ý nghĩa thực tiễn đối với Giảng viên")
    add_bullet("Tiết kiệm 60–70% thời gian biên soạn đề bài thực hành và rubric đánh giá nhờ AI.")
    add_bullet("Giảm tải áp lực chấm bài lớn nhờ cơ chế AI đọc hiểu bài làm thực tế, phát hiện lỗi sai cụ thể và đề xuất điểm số công tâm.")
    add_bullet("Nắm bắt tức thì bức tranh học lực của lớp học để kịp thời bồi dưỡng sinh viên yếu kém.")

    add_h3("Phạm vi ứng dụng của sản phẩm")
    add_bullet("Phục vụ trực tiếp cho công tác đào tạo, quản lý lớp học và giảng dạy tại các trường Đại học, Cao đẳng (đặc biệt phù hợp với các chuyên ngành Công nghệ Thông tin, Kỹ thuật Phần mềm, Hệ thống Thông tin...).")
    add_bullet("Ứng dụng triển khai cho các trường THPT, trung tâm đào tạo lập trình, bồi dưỡng kỹ năng số có nhu cầu quản lý lớp học trực tuyến thông minh.")

    # ================= 3. ĐỐI TƯỢNG, PHẠM VI NGHIÊN CỨU =================
    add_h1("3. ĐỐI TƯỢNG, PHẠM VI NGHIÊN CỨU")
    add_h2("3.1. Đối tượng nghiên cứu")
    add_body("Đề tài tập trung nghiên cứu các đối tượng chính sau:")
    add_bullet("Mô hình nghiệp vụ và quy trình vận hành của Hệ thống Quản lý Học tập (LMS) trong trường đại học: quản lý lớp học, phân phối bài tập, nộp bài, chấm điểm và đánh giá năng lực.")
    add_bullet("Công nghệ Trí tuệ Nhân tạo Tạo sinh (Generative AI), Mô hình Ngôn ngữ Lớn (LLMs), cơ chế giao tiếp API với Google Gemini và các kỹ thuật Prompt Engineering chuyên sâu (Zero-shot, Few-shot, Role-prompting, Chain-of-Thought, Structured JSON Output).")
    add_bullet("Kỹ thuật trích xuất văn bản và phân tích tệp tin tài liệu (.docx, .xlsx, tệp nén .zip, source code) phục vụ kiểm tra bài tập tự động.")
    add_bullet("Kiến trúc phần mềm phân tán đa dịch vụ (Multi-Service Architecture), mô hình MVC, RESTful API và cơ chế giao tiếp an toàn qua HTTP/JSON.")
    add_bullet("Công nghệ Frontend hiện đại: Single-Page Application (SPA) với React 19, Tailwind CSS, Lucide Icons và thư viện trực quan hóa dữ liệu Recharts.")
    add_bullet("Công nghệ Backend chuyên nghiệp: Spring Boot 3.2.x, Java 21, Spring Security, JWT (JSON Web Token), Spring Data JPA/Hibernate, bảo mật phân quyền RBAC.")
    add_bullet("Hệ quản trị cơ sở dữ liệu quan hệ MySQL 8.0, thiết kế lược đồ chuẩn hóa 3NF và tối ưu chỉ mục truy vấn.")

    add_h2("3.2. Phạm vi nghiên cứu")
    add_body("a) Phạm vi đối tượng người dùng: Hệ thống nghiên cứu và xây dựng phục vụ ba nhóm tác nhân chính: Giảng viên (Teacher), Sinh viên (Student) và Quản trị viên (Admin); trong đó chú trọng tối ưu trải nghiệm tương tác dạy và học giữa Giảng viên và Sinh viên dưới sự trợ giúp của AI.")
    add_body("b) Phạm vi chức năng và nghiệp vụ: Quản lý xác thực và phân quyền tài khoản (RBAC); Quản lý lớp học, cơ chế mời và tham gia lớp học có kiểm duyệt; Quản lý bài tập (biên soạn thủ công hoặc qua AI, giao bài tập cho nhiều lớp, nộp bài trực tuyến đa định dạng); Chấm điểm bài tập (chấm điểm thủ công kết hợp AI Semantic Grading phân tích nội dung/code thực tế); Lộ trình học tập AI hôm nay; Trợ lý AI gia sư học tập 24/7; Phân tích thống kê lớp học và năng suất học tập; Quản trị người dùng, quản lý lớp học và giám sát tài nguyên AI.")
    add_body("c) Phạm vi công nghệ và kỹ thuật: Xây dựng giải pháp Full-stack hoàn chỉnh: Frontend (React 19 + Vite), Backend RESTful API (Spring Boot 3), AI Service kết nối Google Gemini API và Cơ sở dữ liệu MySQL 8.0. Toàn bộ giải pháp được cấu hình chạy đồng bộ qua Docker Compose.")
    add_body("d) Phạm vi giới hạn (Limitations): Đề tài không đặt mục tiêu huấn luyện lại (Pre-training/Fine-tuning) toàn bộ mô hình LLM từ đầu do đòi hỏi tài nguyên tính toán siêu máy tính. Thay vào đó, đề tài khai thác tối đa sức mạnh của Google Gemini API qua kỹ thuật Prompt Engineering nâng cao, kết hợp thuật toán tiền xử lý mã nguồn/tệp tin tại Backend để đạt độ chính xác tối ưu.")

    add_h2("3.3. Phương pháp nghiên cứu")
    add_bullet(" nghiên cứu tài liệu chính thống của Spring Boot, React, Tailwind CSS, Google Generative AI SDK, cũng như các tài liệu khoa học về AI trong giáo dục (AIED).", bold_prefix="• Phương pháp nghiên cứu lý thuyết và tài liệu (Literature Review):")
    add_bullet(" xây dựng biểu đồ Use Case, Class Diagram, ERD, Sequence Diagram và Activity Diagram cho các quy trình trọng yếu (tạo lớp, giao bài tập, nộp bài, chấm điểm AI, chat gia sư AI).", bold_prefix="• Phương pháp phân tích và thiết kế hệ thống hướng đối tượng (OOAD/UML):")
    add_bullet(" chia nhỏ quy trình phát triển thành các Sprint rõ ràng, kiểm thử liên tục (Continuous Testing) sau mỗi phân hệ chức năng.", bold_prefix="• Phương pháp phát triển phần mềm linh hoạt (Agile/Scrum):")
    add_bullet(" xây dựng kịch bản thử nghiệm thực tế với dữ liệu mẫu lớp học, các bài tập lập trình đa dạng; kiểm thử API qua Swagger/Postman; đánh giá chất lượng phản hồi và độ chính xác của các gợi ý chấm điểm AI.", bold_prefix="• Phương pháp thực nghiệm và đánh giá chất lượng (Empirical & Testing):")

    # ================= 4. NỘI DUNG NGHIÊN CỨU =================
    add_h1("4. NỘI DUNG NGHIÊN CỨU")
    add_body("Các chương mục dự kiến của tài liệu khóa luận tốt nghiệp:")
    
    sections_ch = [
        ("Chương 1: Giới thiệu tổng quan", [
            "1.1. Đặt vấn đề và Lý do chọn đề tài",
            "    1.1.1. Bối cảnh chuyển đổi số giáo dục đại học và sự phát triển của hệ thống LMS",
            "    1.1.2. Thực trạng và hạn chế của các hệ thống LMS truyền thống đối với Giảng viên và Sinh viên",
            "1.2. Tình hình nghiên cứu trong và ngoài nước",
            "    1.2.1. Khảo sát các nền tảng LMS quốc tế (Moodle, Blackboard, Google Classroom, Canvas)",
            "    1.2.2. Khảo sát các nền tảng LMS và EdTech trong nước",
            "    1.2.3. Xu hướng tích hợp Generative AI vào giáo dục và tính cấp thiết của đề tài",
            "1.3. Mục tiêu của đề tài (Mục tiêu tổng quát và Mục tiêu cụ thể)",
            "1.4. Đối tượng và Phạm vi nghiên cứu (Tác nhân Giảng viên, Sinh viên, Quản trị viên; Môi trường ứng dụng và Giới hạn đề tài)"
        ]),
        ("Chương 2: Cơ sở lý thuyết và công nghệ áp dụng", [
            "2.1. Kiến trúc phần mềm và Quy trình phát triển (Kiến trúc đa dịch vụ Multi-Services, Quy trình Agile/Scrum)",
            "2.2. Công nghệ máy chủ phía Backend (Java 21, Spring Boot 3.2.x, Spring Security, JWT, Spring Data JPA, Xử lý tệp docx/xlsx/zip)",
            "2.3. Công nghệ giao diện phía Frontend (React 19, Vite, React Router v6, Axios, Tailwind CSS, Lucide Icons, Recharts)",
            "2.4. Hệ quản trị Cơ sở dữ liệu MySQL (Chuẩn hóa 3NF, Ràng buộc toàn vẹn, Đánh chỉ mục Index)",
            "2.5. Tích hợp Trí tuệ Nhân tạo (Google Gemini API, Prompt Engineering, Structured JSON Output, AI Semantic Grading)",
            "2.6. Đóng gói và Triển khai hệ thống (Docker Containerization, Multi-stage build, Docker Compose)"
        ]),
        ("Chương 3: Phân tích và thiết kế hệ thống", [
            "3.1. Đặc tả yêu cầu phần mềm (SRS: Yêu cầu Chức năng cho Giảng viên, Sinh viên, Admin; Yêu cầu Phi chức năng)",
            "3.2. Mô hình hóa hệ thống bằng UML (Biểu đồ Use Case tổng quan & phân hệ, Activity Diagram, Sequence Diagram)",
            "3.3. Thiết kế Cơ sở dữ liệu quan hệ MySQL (Sơ đồ ERD, Chi tiết cấu trúc 10 bảng dữ liệu, Khóa chính, Khóa ngoại, Chỉ mục)",
            "3.4. Thiết kế Module Backend và RESTful API (Controllers, Services, Repositories, Danh mục đặc tả API Endpoints)",
            "3.5. Thiết kế Giao diện Người dùng UI/UX (Bố cục giao diện, Màn hình Giảng viên, Sinh viên, Quản trị viên)"
        ]),
        ("Chương 4: Cài đặt, triển khai và đánh giá kết quả", [
            "4.1. Triển khai mã nguồn hệ thống (Cấu trúc thư mục ai-classroom-backend, ai-classroom-frontend, ai-gateway)",
            "4.2. Kết quả giao diện và Vận hành các Phân hệ Thực tế:",
            "    4.2.1. Phân hệ Giảng viên: Danh sách lớp, Tạo lớp, Giao bài tập đa lớp (AI soạn đề), Chấm điểm AI Semantic Grading, AI Phân tích lớp",
            "    4.2.2. Phân hệ Sinh viên: Dashboard Lộ trình hoạt động AI hôm nay, Chi tiết bài tập & Nộp bài, Kết quả chấm điểm, Trợ lý AI Tutor 24/7",
            "    4.2.3. Phân hệ Quản trị Admin: Dashboard thống kê, Quản lý người dùng, Quản lý lớp học, Giám sát nhật ký gọi AI",
            "    4.2.4. Phân hệ Thông báo hệ thống: Mời vào lớp, Bài tập mới, Kết quả điểm số",
            "4.3. Đóng gói và Triển khai Hệ thống (Docker Compose, cấu hình biến môi trường và tối ưu hóa bộ nhớ)",
            "4.4. Kiểm thử và Đánh giá hệ thống (Functional Testing, API Testing qua Swagger/Postman, Đánh giá chất lượng gợi ý AI)"
        ]),
        ("Chương 5: Kết luận và hướng phát triển", [
            "5.1. Kết luận (Kết quả đạt được về mặt học thuật và công nghệ; Ý nghĩa ứng dụng của sản phẩm)",
            "5.2. Hạn chế của hệ thống (Phụ thuộc kết nối Internet gọi Gemini API; Chưa hỗ trợ thi trắc nghiệm webcam)",
            "5.3. Hướng phát triển trong tương lai (Phát triển Mobile App với React Native; Tích hợp RAG học sâu giáo trình riêng)"
        ])
    ]
    for ch_title, ch_items in sections_ch:
        add_h2(ch_title)
        for item in ch_items:
            add_bullet(item)

    # ================= 5. KẾT QUẢ DỰ KIẾN CỦA ĐỒ ÁN =================
    add_h1("5. KẾT QUẢ DỰ KIẾN CỦA ĐỒ ÁN")
    add_h2("5.1. Sản phẩm phần mềm và Mã nguồn (Software Deliverables)")
    add_body("Toàn bộ mã nguồn của hệ thống được tổ chức chuyên nghiệp, phân tách rõ ràng theo kiến trúc Multi-Service và quản lý phiên bản qua Git:")

    # Table 1: Deliverables
    t1 = doc.add_table(rows=6, cols=4)
    t1.alignment = WD_TABLE_ALIGNMENT.CENTER
    t1.autofit = False
    
    t1_headers = ["STT", "Thành phần (Component)", "Công nghệ sử dụng", "Mô tả bàn giao"]
    t1_widths = [Cm(1.2), Cm(4.0), Cm(4.5), Cm(6.5)]
    
    for c_idx, h_text in enumerate(t1_headers):
        cell = t1.cell(0, c_idx)
        cell.width = t1_widths[c_idx]
        set_cell_background(cell, "E6F0FA")
        set_cell_margins(cell, top=120, bottom=120, left=150, right=150)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(h_text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(11)
        r.bold = True

    t1_data = [
        ("1", "Frontend Web Application", "React 19, Vite, Tailwind CSS, Lucide React, Recharts", "Giao diện người dùng SPA hoàn chỉnh, gồm đầy đủ các màn hình chuyên biệt cho Giảng viên, Sinh viên và Quản trị viên Admin."),
        ("2", "Backend API Server", "Spring Boot 3.2.x, Java 21, Spring Security, JWT, Spring Data JPA", "Hệ thống RESTful API hoàn chỉnh xử lý logic xác thực, quản lý lớp, bài tập, nộp bài, chấm điểm, thông báo và trích xuất file."),
        ("3", "AI Service & Gateway", "Google Gemini API (2.0/1.5 Flash), Node.js/Express & Spring Boot Service", "Module AI xử lý prompt chuyên sâu: AI Soạn đề bài tập, AI Semantic Grading chấm bài theo code thật, AI Lộ trình học tập, AI Tutor 24/7."),
        ("4", "Database Schema & Seeds", "MySQL 8.0, Unicode UTF-8", "Script khởi tạo toàn bộ 10 bảng dữ liệu quan hệ, ràng buộc khóa ngoại, chỉ mục Index và bộ dữ liệu mẫu (Seed Data) sẵn sàng chạy ngay."),
        ("5", "Docker Deployment", "Docker, Docker Compose", "File cấu hình docker-compose.yml và Dockerfile tối ưu, cho phép khởi động toàn bộ Frontend, Backend, AI Gateway và MySQL chỉ với một lệnh duy nhất.")
    ]
    for r_idx, row_data in enumerate(t1_data):
        row = t1.rows[r_idx + 1]
        for c_idx, val in enumerate(row_data):
            cell = row.cells[c_idx]
            cell.width = t1_widths[c_idx]
            set_cell_margins(cell, top=100, bottom=100, left=150, right=150)
            set_cell_borders(cell)
            p = cell.paragraphs[0]
            p.paragraph_format.line_spacing = 1.15
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if c_idx == 0 else WD_ALIGN_PARAGRAPH.LEFT
            r = p.add_run(val)
            r.font.name = 'Times New Roman'
            r.font.size = Pt(11)
            if c_idx == 1:
                r.bold = True

    add_body("", space_after=6)
    add_h2("5.2. Các Phân hệ Chức năng Vận hành Thực tế")

    # Table 2: Functional Modules
    t2 = doc.add_table(rows=10, cols=3)
    t2.alignment = WD_TABLE_ALIGNMENT.CENTER
    t2.autofit = False
    
    t2_headers = ["STT", "Phân hệ chức năng", "Chi tiết chức năng nghiệp vụ vận hành thực tế"]
    t2_widths = [Cm(1.2), Cm(4.8), Cm(10.2)]
    
    for c_idx, h_text in enumerate(t2_headers):
        cell = t2.cell(0, c_idx)
        cell.width = t2_widths[c_idx]
        set_cell_background(cell, "E6F0FA")
        set_cell_margins(cell, top=120, bottom=120, left=150, right=150)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(h_text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(11)
        r.bold = True

    t2_data = [
        ("1", "Xác thực & Phân quyền (Auth & RBAC)", "Đăng ký, đăng nhập an toàn bằng JWT, mã hóa mật khẩu BCrypt, quản lý hồ sơ cá nhân, phân quyền nghiêm ngặt theo 3 vai trò: Sinh viên, Giảng viên, Quản trị viên."),
        ("2", "Quản lý Lớp học & Thành viên (Classes & Members)", "Giảng viên tạo lớp học, sinh mã lớp tự động, cấu hình quyền tham gia (mã lớp hoặc chỉ qua email mời), mời sinh viên qua email, duyệt danh sách thành viên; Sinh viên tham gia lớp có hộp thoại xác nhận xem thông tin lớp trước khi vào."),
        ("3", "Giao bài tập & AI Soạn đề (Assignments & AI Generator)", "Giảng viên giao bài tập cho một hoặc nhiều lớp cùng lúc với thanh tìm kiếm/lọc lớp; tích hợp công cụ AI soạn đề tự động theo chủ đề & độ khó; hỗ trợ Markdown và xem trước giao diện trực quan; đính kèm tệp tài liệu/mã nguồn."),
        ("4", "Nộp bài tập & Trích xuất File (Submissions & Parsing)", "Sinh viên nộp bài trực tuyến qua văn bản, file đính kèm, tệp .docx, .xlsx, kho mã nguồn .zip; hệ thống tự động lưu trữ và giải nén phục vụ chấm bài."),
        ("5", "Chấm điểm & AI Semantic Grading", "Giảng viên chấm điểm bài nộp; hệ thống tự động kích hoạt AI đọc hiểu mã nguồn/tệp bài nộp thực tế, phát hiện lỗi sai cụ thể (thiếu validate, try-catch, clean code) và đề xuất điểm số, rubric cùng lời phê sư phạm; sinh viên xem điểm và lời phê chi tiết."),
        ("6", "Lộ trình Hoạt động AI Hôm nay (AI Daily Roadmap)", "Sinh viên theo dõi lộ trình phân chia ca học trong ngày; AI tự động kích hoạt cảnh báo nguy cơ trượt môn (< 6.0 điểm) và cung cấp kế hoạch bứt phá điểm số cá nhân hóa."),
        ("7", "Trợ lý Gia sư AI (AI Tutor 24/7)", "Hộp thoại chat AI tương tác thời gian thực; giải đáp thắc mắc lý thuyết, hướng dẫn giải bài tập từng bước và hỗ trợ sinh viên CNTT phân tích, sửa lỗi mã nguồn lập trình."),
        ("8", "Trợ lý AI Phân tích Lớp học (Class Analytics)", "AI tổng hợp phổ điểm toàn lớp, phân tích tỷ lệ hoàn thành, phát hiện nhóm sinh viên cần hỗ trợ và đề xuất phương án cải thiện cho giảng viên."),
        ("9", "Trung tâm Thông báo & Quản trị Hệ thống", "Gửi thông báo tự động (mời vào lớp, bài tập mới, có kết quả chấm điểm); trang Admin Dashboard quản lý người dùng, quản lý lớp học và giám sát nhật ký gọi AI.")
    ]
    for r_idx, row_data in enumerate(t2_data):
        row = t2.rows[r_idx + 1]
        for c_idx, val in enumerate(row_data):
            cell = row.cells[c_idx]
            cell.width = t2_widths[c_idx]
            set_cell_margins(cell, top=100, bottom=100, left=150, right=150)
            set_cell_borders(cell)
            p = cell.paragraphs[0]
            p.paragraph_format.line_spacing = 1.15
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if c_idx == 0 else WD_ALIGN_PARAGRAPH.LEFT
            r = p.add_run(val)
            r.font.name = 'Times New Roman'
            r.font.size = Pt(11)
            if c_idx == 1:
                r.bold = True

    add_body("", space_after=6)
    add_h2("5.3. Hồ sơ Tài liệu Kỹ thuật (Documentation)")
    add_bullet(" trình bày chi tiết, chuẩn quy định học thuật từ cơ sở lý thuyết, phân tích thiết kế hệ thống, cài đặt thử nghiệm đến kết luận.", bold_prefix="• Báo cáo Toàn văn Đồ án Tốt nghiệp (Final Thesis Report):")
    add_bullet(" chi tiết hóa toàn bộ các Use Case, yêu cầu chức năng và phi chức năng của cả ba tác nhân Giảng viên, Sinh viên, Quản trị viên.", bold_prefix="• Tài liệu Đặc tả Yêu cầu Phần mềm (SRS):")
    add_bullet(" sơ đồ kiến trúc, sơ đồ lớp UML, sơ đồ tuần tự, từ điển dữ liệu mô tả chi tiết 10 bảng MySQL và mối quan hệ.", bold_prefix="• Tài liệu Thiết kế Kiến trúc & Cơ sở Dữ liệu (ADD & Data Dictionary):")
    add_bullet(" danh mục toàn bộ các RESTful API Endpoints (Request/Response JSON, mã trạng thái) qua Swagger/Postman Collection.", bold_prefix="• Tài liệu Đặc tả API (API Documentation):")
    add_bullet(" hướng dẫn khởi chạy hệ thống bằng Docker Compose và tài liệu hướng dẫn thao tác từng tính năng cho Giảng viên và Sinh viên.", bold_prefix="• Tài liệu Hướng dẫn Cài đặt & Sử dụng (User Manual & Deployment Guide):")

    # ================= 6. KẾ HOẠCH THỰC HIỆN =================
    add_h1("6. KẾ HOẠCH THỰC HIỆN")
    add_body("Kế hoạch thực hiện đồ án tốt nghiệp được tổ chức theo mô hình Agile/Scrum trong 12 tuần:")

    add_h2("Giai đoạn 1: Khảo sát, Phân tích Yêu cầu, Thiết kế Kiến trúc & Khởi tạo Nền tảng (Tuần 1 - Tuần 3)")
    add_bullet(" khảo sát nhu cầu của Giảng viên và Sinh viên; nghiên cứu React 19, Spring Boot 3, Java 21, Gemini API; xây dựng SRS và bảo vệ đề cương đồ án.", bold_prefix="• Tuần 1: Khảo sát thực trạng, Nghiên cứu công nghệ và Lập đặc tả yêu cầu (SRS) -")
    add_bullet(" thiết kế kiến trúc phân tán Multi-services; xây dựng bộ biểu đồ UML (Use Case, Class, Sequence, Activity Diagram); thiết kế ERD chuẩn hóa 3NF gồm 10 bảng dữ liệu; viết script init.sql.", bold_prefix="• Tuần 2: Thiết kế Kiến trúc Tổng thể, Mô hình hóa Hệ thống và Thiết kế Cơ sở Dữ liệu -")
    add_bullet(" tạo Dockerfile, docker-compose.yml; Backend cấu hình Spring Security 6, JWT Stateless, mã hóa BCrypt; Frontend xây dựng trang Đăng nhập, Đăng ký, Hồ sơ cá nhân.", bold_prefix="• Tuần 3: Khởi tạo Hạ tầng Dự án, Docker hóa và Module Xác thực (Auth & RBAC) -")

    add_h2("Giai đoạn 2: Phát triển các Phân hệ Quản lý Lớp học, Bài tập & Nộp bài (Tuần 4 - Tuần 6)")
    add_bullet(" Backend API CRUD lớp học, sinh mã lớp, mời qua email, duyệt thành viên; Frontend Trang danh sách lớp, Tạo lớp học, Modal xem thông tin lớp trước khi xác nhận tham gia.", bold_prefix="• Tuần 4: Xây dựng Phân hệ Quản lý Lớp học & Thành viên -")
    add_bullet(" Backend API Giao bài tập đa lớp, quản lý bài tập theo trạng thái, API nộp bài; Frontend Giao diện Giao bài tập (tìm kiếm & lọc lớp, Markdown editor, đính kèm file), Trang bài tập của Sinh viên.", bold_prefix="• Tuần 5: Xây dựng Phân hệ Giao bài tập Đa lớp & Nộp bài Trực tuyến -")
    add_bullet(" Backend dịch vụ trích xuất văn bản từ docx, xlsx, zip source code; xây dựng hệ thống thông báo sự kiện (mời vào lớp, bài tập mới, có điểm); Frontend Notification Center.", bold_prefix="• Tuần 6: Xây dựng Bộ trích xuất Tệp tin & Phân hệ Thông báo Hệ thống -")

    add_h2("Giai đoạn 3: Tích hợp Trí tuệ Nhân tạo (AI) & Phân hệ Quản trị Admin (Tuần 7 - Tuần 9)")
    add_bullet(" kết nối Google Gemini API; phát triển tính năng AI Soạn đề tự động trong trang Giao bài tập; xây dựng Trợ lý AI học tập 24/7 (AI Tutor) giải đáp thắc mắc và review code.", bold_prefix="• Tuần 7: Tích hợp Trợ lý Gia sư AI (AI Tutor 24/7) & AI Soạn đề Tự động -")
    add_bullet(" Backend dịch vụ AI Semantic Grading đọc hiểu mã nguồn/bài nộp thật, phát hiện lỗi sai, gợi ý điểm & nhận xét; Frontend Giao diện Chấm điểm cho Giảng viên; Dashboard Sinh viên với Lộ trình AI hôm nay.", bold_prefix="• Tuần 8: Xây dựng Cơ chế Chấm điểm AI Semantic Grading & Lộ trình Hoạt động AI Hôm nay -")
    add_bullet(" phát triển Trợ lý AI Phân tích Lớp học; Admin Portal hoàn thiện Dashboard, Quản lý người dùng, Quản lý lớp học và Giám sát nhật ký gọi AI.", bold_prefix="• Tuần 9: Xây dựng AI Phân tích Lớp học & Hoàn thiện Phân hệ Quản trị Admin -")

    add_h2("Giai đoạn 4: Kiểm thử Toàn diện, Đóng gói, Viết Báo cáo & Bảo vệ Đồ án (Tuần 10 - Tuần 12)")
    add_bullet(" kiểm thử chức năng toàn diện (Functional Testing) trên cả 3 vai trò Giảng viên, Sinh viên, Admin; kiểm thử giao diện Responsive; rà soát bảo mật JWT và API Key.", bold_prefix="• Tuần 10: Kiểm thử Toàn diện Hệ thống, Tối ưu Hiệu năng & Rà soát Bảo mật -")
    add_bullet(" tối ưu hóa Dockerfile và kịch bản docker-compose up; hoàn thiện bộ hồ sơ kỹ thuật (SRS, ADD, Data Dictionary, API Doc); hoàn thành bản thảo Báo cáo Đồ án Tốt nghiệp.", bold_prefix="• Tuần 11: Đóng gói Triển khai Docker Compose & Hoàn thiện Bộ Hồ sơ Kỹ thuật -")
    add_bullet(" rà soát, đóng quyển Báo cáo Đồ án Tốt nghiệp; thiết kế Slide thuyết trình trực quan; quay video demo sản phẩm; bảo vệ chính thức trước Hội đồng chấm thi.", bold_prefix="• Tuần 12: Hoàn thiện Báo cáo Toàn văn, Thiết kế Slide Thuyết trình & Bảo vệ Đồ án -")

    # ================= 7. TÀI LIỆU THAM KHẢO =================
    add_h1("7. TÀI LIỆU THAM KHẢO")
    add_h2("Tiếng Việt")
    add_bullet("[1] Bộ Giáo dục & Đào tạo (2021), Quy định về lập và trình bày báo cáo khóa luận, đồ án tốt nghiệp, NXB Giáo dục Việt Nam, Hà Nội.")
    add_bullet("[2] Cộng đồng Scrum Việt Nam (2024), Cẩm nang Scrum thực chiến cho nhóm phát triển phần mềm, Truy cập: https://scrumviet.org/")
    add_bullet("[3] Nguyễn Văn A (2023), Lập trình ứng dụng Web chuyên nghiệp với Java Spring Boot 3, NXB Thông tin và Truyền thông, Hà Nội.")
    add_bullet("[4] Phạm Hữu Lộc (2022), Thực hành thiết kế và tối ưu hóa Cơ sở dữ liệu quan hệ MySQL, NXB Thống kê, TP. Hồ Chí Minh.")
    add_bullet("[5] Viblo.asia (2024), Kinh nghiệm triển khai bảo mật Spring Security 6, JWT và phân quyền RBAC, Truy cập: https://viblo.asia/")

    add_h2("Tiếng Anh")
    add_bullet("[6] Auth0 by Okta (2023), \"JSON Web Token (JWT) Architecture & Security Best Practices\", Available: https://jwt.io/introduction")
    add_bullet("[7] Docker Inc. (2024), \"Docker Containerization and Cloud Deployment Best Practices\", Docker Official Documentation, Available: https://docs.docker.com/")
    add_bullet("[8] Google for Developers (2024), \"Gemini API Documentation - Integrating Generative AI into Web Applications\", Available: https://ai.google.dev/docs")
    add_bullet("[9] Meta Open Source (2024), \"React 19 Documentation - Building Modern User Interfaces\", Available: https://react.dev/")
    add_bullet("[10] Oracle Corporation (2024), \"MySQL 8.0 Reference Manual - Query Optimization and Database Security\", Available: https://dev.mysql.com/doc/refman/8.0/en/")
    add_bullet("[11] Spring Framework (2024), \"Spring Boot 3.x and Spring Security 6 Reference Documentation\", VMware, Inc. Available: https://spring.io/projects/spring-boot")
    add_bullet("[12] Tailwind Labs (2024), \"Tailwind CSS Documentation - Utility-First CSS Framework for Responsive Web\", Available: https://tailwindcss.com/docs")

    # ================= SIGNATURE SECTION =================
    add_body("", space_after=30)
    sig_table = doc.add_table(rows=2, cols=2)
    sig_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    sig_table.autofit = False

    sig_widths = [Cm(8.0), Cm(8.0)]
    for r in sig_table.rows:
        for idx, w in enumerate(sig_widths):
            r.cells[idx].width = w

    c0 = sig_table.cell(0, 0)
    p0 = c0.paragraphs[0]
    p0.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r0 = p0.add_run("XÁC NHẬN CỦA GIÁO VIÊN HƯỚNG DẪN")
    r0.bold = True
    r0.font.name = 'Times New Roman'
    r0.font.size = Pt(12)

    c1 = sig_table.cell(0, 1)
    p1 = c1.paragraphs[0]
    p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r1 = p1.add_run("SINH VIÊN THỰC HIỆN")
    r1.bold = True
    r1.font.name = 'Times New Roman'
    r1.font.size = Pt(12)

    c2 = sig_table.cell(1, 0)
    p2 = c2.paragraphs[0]
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r2 = p2.add_run("\n\n\n\n(Ký và ghi rõ họ tên)")
    r2.italic = True
    r2.font.name = 'Times New Roman'
    r2.font.size = Pt(11)

    c3 = sig_table.cell(1, 1)
    p3 = c3.paragraphs[0]
    p3.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r3 = p3.add_run("\n\n\n\n(Ký và ghi rõ họ tên)")
    r3.italic = True
    r3.font.name = 'Times New Roman'
    r3.font.size = Pt(11)

    doc.save(output_path)
    print(f"Successfully generated Word document at: {output_path}")

if __name__ == '__main__':
    build_docx('c:/Users/DELL/OneDrive/Máy tính/DATN/quanlyhoctap/DECUONG_DATN_AI_CLASSROOM.docx')
