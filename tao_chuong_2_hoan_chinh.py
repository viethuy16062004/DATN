# -*- coding: utf-8 -*-
import os
import docx
from docx.shared import Inches, Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=60, bottom=60, left=80, right=80):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(f'<w:tcMar {nsdecls("w")}><w:top w:w="{top}" w:type="dxa"/><w:bottom w:w="{bottom}" w:type="dxa"/><w:left w:w="{left}" w:type="dxa"/><w:right w:w="{right}" w:type="dxa"/></w:tcMar>')
    tcPr.append(tcMar)

def set_cell_borders(cell):
    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = parse_xml(f'<w:tcBorders {nsdecls("w")}>'
                          f'<w:top w:val="single" w:sz="4" w:space="0" w:color="D3D3D3"/>'
                          f'<w:bottom w:val="single" w:sz="4" w:space="0" w:color="D3D3D3"/>'
                          f'<w:left w:val="none" w:sz="0" w:space="0" w:color="auto"/>'
                          f'<w:right w:val="none" w:sz="0" w:space="0" w:color="auto"/>'
                          f'</w:tcBorders>')
    tcPr.append(tcBorders)

def build_full_chapter_2(output_path):
    doc = docx.Document()

    # Standard A4 Margins
    for section in doc.sections:
        section.page_width = Cm(21.0)
        section.page_height = Cm(29.7)
        section.top_margin = Cm(2.0)
        section.bottom_margin = Cm(2.0)
        section.left_margin = Cm(3.0)
        section.right_margin = Cm(2.0)

    # Base Normal Style: 12pt, Times New Roman, Justified, Single Line Spacing, 0pt space after
    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Times New Roman'
    normal_style.font.size = Pt(12)
    normal_style.font.color.rgb = RGBColor(0x11, 0x11, 0x11)
    normal_style.paragraph_format.line_spacing = 1.0  # Không có khoảng cách dòng (Single)
    normal_style.paragraph_format.space_before = Pt(0)
    normal_style.paragraph_format.space_after = Pt(0)  # Không có khoảng cách đoạn
    normal_style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    def add_chapter_title(text):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(12)
        p.paragraph_format.space_after = Pt(12)
        p.paragraph_format.line_spacing = 1.15
        run = p.add_run(text)
        run.bold = True
        run.font.name = 'Times New Roman'
        run.font.size = Pt(14)
        run.font.color.rgb = RGBColor(0x00, 0x33, 0x88)
        return p

    def add_h2(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(10)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.keep_with_next = True
        p.paragraph_format.line_spacing = 1.0
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        run = p.add_run(text)
        run.bold = True
        run.font.name = 'Times New Roman'
        run.font.size = Pt(13)
        run.font.color.rgb = RGBColor(0x00, 0x33, 0x88)
        return p

    def add_h3(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(7)
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.keep_with_next = True
        p.paragraph_format.line_spacing = 1.0
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        run = p.add_run(text)
        run.bold = True
        run.font.name = 'Times New Roman'
        run.font.size = Pt(12)
        run.font.color.rgb = RGBColor(0x11, 0x44, 0x99)
        return p

    def add_h4(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(4)
        p.paragraph_format.space_after = Pt(1)
        p.paragraph_format.keep_with_next = True
        p.paragraph_format.line_spacing = 1.0
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        run = p.add_run(text)
        run.bold = True
        run.italic = True
        run.font.name = 'Times New Roman'
        run.font.size = Pt(12)
        run.font.color.rgb = RGBColor(0x22, 0x22, 0x22)
        return p

    def add_p(text, bold_prefix="", indent=True):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.0
        p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        if indent:
            p.paragraph_format.first_line_indent = Cm(0.75)
        if bold_prefix:
            r_b = p.add_run(bold_prefix)
            r_b.bold = True
            r_b.font.name = 'Times New Roman'
            r_b.font.size = Pt(12)
        r_t = p.add_run(text)
        r_t.font.name = 'Times New Roman'
        r_t.font.size = Pt(12)
        return p

    def add_bullet(text, bold_prefix=""):
        p = doc.add_paragraph(style='List Bullet')
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.0
        p.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        if bold_prefix:
            r_b = p.add_run(bold_prefix)
            r_b.bold = True
            r_b.font.name = 'Times New Roman'
            r_b.font.size = Pt(12)
        r_t = p.add_run(text)
        r_t.font.name = 'Times New Roman'
        r_t.font.size = Pt(12)
        return p

    def add_image_with_caption(img_path, caption_text, width_inches=5.8):
        if os.path.exists(img_path):
            p_img = doc.add_paragraph()
            p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_img.paragraph_format.space_before = Pt(6)
            p_img.paragraph_format.space_after = Pt(2)
            r_img = p_img.add_run()
            r_img.add_picture(img_path, width=Inches(width_inches))

            p_cap = doc.add_paragraph()
            p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_cap.paragraph_format.space_before = Pt(2)
            p_cap.paragraph_format.space_after = Pt(6)
            r_cap = p_cap.add_run(caption_text)
            r_cap.font.name = 'Times New Roman'
            r_cap.font.size = Pt(11)
            r_cap.italic = True
            r_cap.bold = True
            r_cap.font.color.rgb = RGBColor(0x33, 0x33, 0x33)

    # ================= TITLE =================
    add_chapter_title("CHƯƠNG 2: CƠ SỞ LÝ THUYẾT VÀ CÔNG NGHỆ ÁP DỤNG")

    # ================= 2.1 =================
    add_h2("2.1 Kiến trúc phần mềm và phương pháp luận phát triển")
    
    add_h3("2.1.1 Kiến trúc đa dịch vụ Decoupled 3 tầng (Controller – Service – Repository)")
    add_p("Trong tiến trình phát triển các hệ thống phần mềm doanh nghiệp hiện đại, kiến trúc hệ thống đóng vai trò quyết định đến tính ổn định, độ tin cậy, khả năng mở rộng (Scalability) và chi phí bảo trì lâu dài. Hệ thống Smart LMS / AI Classroom áp dụng mô hình kiến trúc phân tách độc lập (Decoupled Architecture) giữa giao diện phía người dùng (Frontend SPA) và hệ thống máy chủ xử lý dữ liệu (Backend REST API). Hai phân hệ độc lập này giao tiếp với nhau hoàn toàn thông qua giao thức HTTP/HTTPS không trạng thái (Stateless) và định dạng chuẩn trao đổi dữ liệu JSON (JavaScript Object Notation).")
    add_p("Phía máy chủ Backend được tổ chức nghiêm ngặt theo mô hình 3 tầng phân lớp chuẩn công nghiệp (3-Tier Layered Architecture):")
    add_bullet(" đảm nhận vai trò tiếp nhận mọi yêu cầu HTTP (GET, POST, PUT, DELETE) gửi đến từ giao diện Frontend. Tầng này chịu trách nhiệm định tuyến (Routing), kiểm tra tính hợp lệ sơ bộ của dữ liệu đầu vào thông qua các annotation của Bean Validation (@Valid, @NotBlank, @Size, @Min, @Max) trên các đối tượng DTO (Data Transfer Object). Controller tuyệt đối không can thiệp vào logic tính toán nghiệp vụ hay truy vấn cơ sở dữ liệu mà chỉ ủy quyền cho tầng Service, sau đó đóng gói kết quả phản hồi theo chuẩn cấu trúc JSON thống nhất.", bold_prefix="• Tầng Controller (Presentation / API Layer):")
    add_bullet(" là trung tâm điều phối toàn bộ nghiệp vụ của hệ thống quản lý học tập. Tầng này hiện thực hóa các quy tắc nghiệp vụ phức tạp: băm mật khẩu bảo mật, kiểm tra quyền hạn thao tác, sinh mã lớp học ngẫu nhiên duy nhất, phân bổ giao bài tập đồng thời cho nhiều lớp học, trích xuất tệp tin nộp bài (.docx, .xlsx, .zip), xây dựng ngữ cảnh prompt và điều phối việc giao tiếp với dịch vụ AI Gemini để lấy gợi ý chấm điểm theo rubric.", bold_prefix="• Tầng Service (Business Logic Layer):")
    add_bullet(" chịu trách nhiệm trực tiếp trong việc kết nối, truy vấn và ghi dữ liệu vào hệ quản trị CSDL MySQL. Sử dụng thư viện Spring Data JPA, tầng này trừu tượng hóa toàn bộ các câu lệnh SQL thông qua các Java Interface. Các thao tác chuẩn CRUD và phân trang dữ liệu được framework tự động sinh mã nguồn thực thi, loại bỏ hoàn toàn các đoạn mã SQL thuần rườm rà và ngăn chặn triệt để lỗ hổng tấn công SQL Injection.", bold_prefix="• Tầng Repository (Data Access Layer):")
    add_p("Mô hình kiến trúc phân tách Decoupled mang lại lợi ích to lớn: giúp đội ngũ phát triển Frontend và Backend làm việc song song dựa trên hợp đồng API rõ ràng; mã nguồn được module hóa cao, dễ viết unit test; đồng thời máy chủ Backend có thể dễ dàng nhân bản (Scale-out) trên các container Docker khi lượng truy cập tăng cao.")

    # Image 2.1
    add_image_with_caption('kien_truc_decoupled_don_gian.png', 'Hình 2.1: Sơ đồ kiến trúc đa dịch vụ Decoupled 3 tầng của hệ thống Smart LMS', width_inches=5.6)

    add_h3("2.1.2 Quy trình phát triển phần mềm Agile/Scrum")
    add_p("Để đảm bảo sản phẩm phần mềm bám sát yêu cầu nghiệp vụ thực tiễn và thích ứng kịp thời với các phản hồi sư phạm, đồ án áp dụng phương pháp luận phát triển phần mềm linh hoạt Agile theo khung làm việc Scrum với 5 chu kỳ Sprint cụ thể:")
    add_bullet(" Khảo sát nghiệp vụ đào tạo; thiết kế lược đồ thực thể liên kết (ERD); thiết lập cấu trúc khung dự án Backend và Frontend; cấu hình Docker Compose môi trường phát triển; hoàn thiện phân hệ Đăng ký, Đăng nhập, Quản lý tài khoản bảo mật bằng Spring Security và JWT.", bold_prefix="• Sprint 1 - Khởi tạo nền tảng, Kiến trúc & Xác thực:")
    add_bullet(" Xây dựng toàn diện nghiệp vụ tạo lớp, cấp mã lớp, kiểm duyệt sinh viên vào lớp; xây dựng giao diện giao bài tập đa lớp tích hợp bộ lọc tìm kiếm nhanh và trình soạn thảo Markdown trực quan.", bold_prefix="• Sprint 2 - Quản lý Lớp học & Giao bài tập Đa lớp:")
    add_bullet(" Xây dựng module nộp bài trực tuyến đa định dạng; phát triển dịch vụ DichVuTepTin giải nén mã nguồn .zip và bóc tách tài liệu .docx, .xlsx; tích hợp Google Gemini API xây dựng Trợ lý Gia sư AI 24/7 (AI Tutor) hỗ trợ giải đáp bài học và review mã nguồn.", bold_prefix="• Sprint 3 - Nộp bài, Bóc tách Tệp tin & Trợ lý Gia sư AI:")
    add_bullet(" Hoàn thiện cơ chế AI Semantic Grading đọc hiểu mã nguồn thực tế để đề xuất điểm số và nhận xét lỗi sai cho Giảng viên; phát triển tính năng Trợ lý AI Phân tích học lực toàn lớp; xây dựng Dashboard Lộ trình hoạt động AI hôm nay cho Sinh viên với cảnh báo nguy cơ trượt môn (< 6.0 điểm).", bold_prefix="• Sprint 4 - AI Semantic Grading & Lộ trình Cứu điểm:")
    add_bullet(" Kiểm thử chức năng toàn diện; kiểm thử API với Postman; tối ưu hóa truy vấn CSDL và bộ nhớ đệm; hoàn thiện kịch bản chạy một lệnh docker-compose up; hoàn thành báo cáo toàn văn và bảo vệ đồ án tốt nghiệp.", bold_prefix="• Sprint 5 - Kiểm thử Toàn diện, Đóng gói Docker & Hoàn thiện:")

    # Image 2.2
    add_image_with_caption('quy_trinh_agilescrum_du_an.png', 'Hình 2.2: Sơ đồ quy trình phát triển phần mềm Agile/Scrum qua 5 chu kỳ Sprint của dự án', width_inches=6.0)

    # ================= 2.2 =================
    add_h2("2.2 Công nghệ nền tảng phía Máy chủ (Backend)")

    add_h3("2.2.1 Ngôn ngữ Java 21 và Framework Spring Boot 3.2.x")
    add_p("Java 21 là phiên bản hỗ trợ dài hạn (LTS) mới nhất của ngôn ngữ Java, cung cấp hiệu năng vượt trội và hàng loạt tính năng hiện đại phục vụ các hệ thống máy chủ chịu tải cao. Trong đó, công nghệ Virtual Threads (Project Loom) cung cấp các luồng ảo siêu nhẹ do JVM quản lý thay vì ánh xạ trực tiếp 1-1 với luồng hệ điều hành, cho phép máy chủ xử lý hàng chục nghìn kết nối đồng thời với mức tiêu hao bộ nhớ rất thấp, đặc biệt tối ưu cho các tác vụ vào/ra (I/O Bound) như truy vấn CSDL và gọi API sang dịch vụ AI. Ngoài ra, Record Classes giúp định nghĩa các đối tượng truyền dữ liệu (DTO) bất biến chỉ với một dòng mã, cùng Pattern Matching giúp mã nguồn xử lý logic trở nên sáng rõ và an toàn tuyệt đối trước lỗi NullPointerException.")
    add_p("Framework Spring Boot 3.2.x được xây dựng trên nền tảng Spring Framework 6, hoạt động theo triết lý 'Convention over Configuration'. Spring Boot tự động cấu hình các thành phần cơ sở (Auto-Configuration), tích hợp máy chủ nhúng Tomcat hiệu năng cao, cung cấp cơ chế Dependency Injection (IoC/DI) mạnh mẽ giúp module hóa ứng dụng và tách biệt hoàn toàn sự phụ thuộc giữa các tầng nghiệp vụ.")

    add_h3("2.2.2 Cơ chế xác thực và phân quyền RBAC với Spring Security 6 & JWT")
    add_p("Hệ thống triển khai giải pháp xác thực không trạng thái (Stateless Authentication) dựa trên tiêu chuẩn JSON Web Token (JWT - RFC 7519) kết hợp với Spring Security 6:")
    add_p("Quy trình xác thực diễn ra như sau: Khi người dùng đăng nhập bằng Email và Mật khẩu, máy chủ sẽ băm và đối chiếu mật khẩu bằng thuật toán an toàn BCryptPasswordEncoder. Nếu hợp lệ, hệ thống tạo ra một chuỗi JWT mang chữ ký điện tử an toàn (sử dụng thuật toán HMAC-SHA256) chứa thông tin định danh và vai trò của người dùng. Chuỗi token gồm 3 phần: Header (chứa thuật toán mã hóa), Payload (chứa thông tin User ID, Email, vai trò role, thời điểm phát hành iat và thời hạn hết hạn exp 24 giờ), và Signature (chữ ký số tạo từ khóa bí mật JWT_SECRET).")
    
    # Image 2.3: JWT Flow
    add_image_with_caption('so_do_xac_thuc_jwt.png', 'Hình 2.3: Sơ đồ tuần tự xác thực không trạng thái Stateless JWT & Phân quyền RBAC', width_inches=5.8)

    add_p("Hệ thống phân định rạch ròi quyền hạn giữa 3 vai trò (Role-Based Access Control – RBAC):")
    add_bullet(" có quyền đăng ký lớp học, xem nội dung bài tập, nộp bài trực tuyến, xem điểm và lời phê chi tiết của giảng viên, tương tác hỏi đáp với Trợ lý Gia sư AI 24/7 và theo dõi Lộ trình học tập cứu điểm của cá nhân.", bold_prefix="• Vai trò Sinh viên (SINH_VIEN):")
    add_bullet(" có quyền tạo và quản lý lớp học, cấp mã lớp, duyệt sinh viên, giao bài tập đa lớp, chấm điểm bài nộp với sự trợ giúp của AI Semantic Grading và xem thống kê phổ điểm lớp học.", bold_prefix="• Vai trò Giảng viên (GIANG_VIEN):")
    add_bullet(" có quyền quản trị toàn bộ người dùng hệ thống (kích hoạt, khóa tài khoản, phân quyền), quản lý danh mục tất cả lớp học trong trường và giám sát nhật ký gọi AI cùng lượng token tiêu thụ.", bold_prefix="• Vai trò Quản trị viên (ADMIN):")
    add_p("Mọi yêu cầu HTTP gửi đến các endpoint bảo vệ đều phải đi qua bộ lọc BoLocJwt (kế thừa OncePerRequestFilter) để giải mã token, xác thực tính hợp lệ và nạp đối tượng SecurityContextHolder trước khi chuyển đến Controller xử lý.")

    # Table 2.1: RBAC Matrix
    add_p("Bảng 2.1 dưới đây tổng hợp ma trận phân quyền chi tiết giữa các vai trò trong hệ thống:", indent=False)
    t_rbac = doc.add_table(rows=8, cols=4)
    t_rbac.alignment = WD_TABLE_ALIGNMENT.CENTER
    t_rbac.autofit = False
    headers_rbac = ["Nhóm chức năng nghiệp vụ", "Sinh viên", "Giảng viên", "Quản trị viên (Admin)"]
    widths_rbac = [Cm(6.0), Cm(3.2), Cm(3.2), Cm(3.6)]
    for c_i, h_txt in enumerate(headers_rbac):
        cell = t_rbac.cell(0, c_i)
        cell.width = widths_rbac[c_i]
        set_cell_background(cell, "E6F0FA")
        set_cell_margins(cell, top=50, bottom=50, left=70, right=70)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.line_spacing = 1.0
        r = p.add_run(h_txt)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(11)
        r.bold = True

    data_rbac = [
        ("Đăng nhập, Đăng ký, Cập nhật hồ sơ cá nhân", "Cho phép", "Cho phép", "Cho phép"),
        ("Tạo lớp học, cấp mã lớp, duyệt sinh viên", "Không có quyền", "Toàn quyền", "Toàn quyền"),
        ("Giao bài tập đồng thời cho nhiều lớp học", "Không có quyền", "Toàn quyền", "Xem & Quản trị"),
        ("Nộp bài tập trực tuyến (code, docx, zip)", "Toàn quyền", "Xem bài nộp", "Xem bài nộp"),
        ("Chấm điểm bài nộp & Sử dụng AI Semantic Grading", "Chỉ xem điểm & Lời phê", "Toàn quyền chấm", "Xem điểm số"),
        ("Sử dụng Trợ lý AI Tutor 24/7 & Lộ trình cứu điểm", "Toàn quyền", "Xem thống kê lớp", "Giám sát nhật ký"),
        ("Quản lý tài khoản, danh mục lớp & Giám sát Token", "Không có quyền", "Không có quyền", "Toàn quyền")
    ]
    for r_i, r_data in enumerate(data_rbac):
        row = t_rbac.rows[r_i + 1]
        for c_i, val in enumerate(r_data):
            cell = row.cells[c_i]
            cell.width = widths_rbac[c_i]
            set_cell_margins(cell, top=40, bottom=40, left=70, right=70)
            set_cell_borders(cell)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if c_i > 0 else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.line_spacing = 1.0
            r = p.add_run(val)
            r.font.name = 'Times New Roman'
            r.font.size = Pt(11)
            if c_i == 0:
                r.bold = True

    add_h3("2.2.3 Quản lý dữ liệu với Spring Data JPA, Hibernate và xử lý giao dịch (@Transactional)")
    add_p("Hibernate ORM đóng vai trò cầu nối ánh xạ tự động giữa các đối tượng Java Entity (NguoiDung, LopHoc, BaiTap, BaiNop, ChamDiem,...) với các bảng tương ứng trong CSDL MySQL. Toàn bộ các thao tác dữ liệu phức tạp liên quan đến nhiều bảng được quản lý chặt chẽ thông qua annotation @Transactional, đảm bảo tính chất ACID (Atomicity, Consistency, Isolation, Durability). Khi Giảng viên giao bài tập đồng thời cho nhiều lớp học, hệ thống tạo bản ghi bài tập và thông báo tương ứng cho toàn bộ sinh viên trong một giao dịch duy nhất; nếu một lớp phát sinh lỗi, toàn bộ thao tác sẽ được Rollback tự động để bảo toàn tính toàn vẹn dữ liệu.")

    add_h3("2.2.4 Kỹ thuật bóc tách và trích xuất dữ liệu tệp tin đa định dạng")
    add_p("Để cung cấp ngữ cảnh bài làm thực tế cho AI phân tích lỗi sai, Backend xây dựng dịch vụ chuyên trách DichVuTepTin có khả năng đọc hiểu tự động nhiều định dạng tệp tin bài nộp:")
    add_bullet(" bản chất tệp Word là một kho nén XML. Dịch vụ sử dụng ZipInputStream để tìm và bóc tách trực tiếp luồng văn bản từ tệp word/document.xml qua các thẻ <w:t>, đạt tốc độ xử lý dưới 100ms mà không làm tốn tài nguyên RAM.", bold_prefix="• Tệp tài liệu Word (.docx):")
    add_bullet(" đọc trực tiếp bảng tra cứu chuỗi ký tự xl/sharedStrings.xml và dữ liệu bảng tính xl/worksheets/sheet1.xml để trích xuất số liệu và công thức tính toán.", bold_prefix="• Tệp bảng tính Excel (.xlsx):")
    add_bullet(" tự động giải nén trong bộ nhớ đệm, lọc bỏ các thư mục nhị phân thừa (.git, node_modules, target, bin), quét đệ quy và trích xuất nội dung toàn bộ các tệp mã nguồn (.java, .js, .jsx, .py, .cpp, .html, .css,...) kèm theo cấu trúc cây thư mục dự án để gửi sang AI phân tích.", bold_prefix="• Tệp nén mã nguồn lập trình (.zip):")

    # ================= 2.3 =================
    add_h2("2.3 Công nghệ giao diện phía Người dùng (Frontend SPA)")

    add_h3("2.3.1 Nền tảng Web SPA với React 19, Vite và Tailwind CSS")
    add_p("Giao diện người dùng được xây dựng theo mô hình ứng dụng đơn trang (Single-Page Application - SPA) dựa trên thư viện React 19 từ Meta. Toàn bộ giao diện được tổ chức theo kiến trúc thành phần (Component-Driven UI), tận dụng Virtual DOM tối ưu hiệu năng hiển thị và các React Hooks hiện đại (useState quản lý trạng thái cục bộ, useEffect đồng bộ dữ liệu API, useMemo tối ưu hóa bộ lọc tìm kiếm lớp học theo thời gian thực).")
    add_p("Công cụ đóng gói Vite tận dụng Native ES Modules của trình duyệt hiện đại, mang lại tốc độ khởi động máy chủ phát triển gần như tức thì và cơ chế Hot Module Replacement (HMR) cập nhật giao diện trong tích tắc. Framework Tailwind CSS theo trường phái Utility-First cho phép xây dựng giao diện nhất quán, linh hoạt, hỗ trợ thiết kế giao diện đáp ứng (Responsive Design) hoàn hảo trên mọi kích thước màn hình.")

    add_h3("2.3.2 Quản lý điều hướng React Router v6 và luồng dữ liệu HTTP với Axios")
    add_p("React Router v6 quản lý định tuyến phía máy khách (Client-side Routing) mượt mà không cần tải lại toàn bộ trang web. Hệ thống thiết lập các bộ định tuyến bảo vệ (ProtectedRoute) kiểm tra quyền hạn trước khi render trang tương ứng.")
    add_p("Thư viện Axios được cấu hình tập trung với cơ chế Interceptors: Request Interceptor tự động gắn kèm chuỗi Bearer Token vào header Authorization của mọi yêu cầu; trong khi Response Interceptor tự động bắt các lỗi HTTP 401 hoặc 403 để xóa phiên đăng nhập và chuyển hướng người dùng về trang đăng nhập một cách an toàn.")

    add_h3("2.3.3 Trực quan hóa dữ liệu học tập với Recharts và thiết kế giao diện tối giản")
    add_p("Thư viện Recharts dựa trên chuẩn đồ họa vector SVG được tích hợp để trực quan hóa dữ liệu học tập phức tạp: vẽ biểu đồ phân bố phổ điểm cả lớp và biểu đồ tiến độ hoàn thành bài tập của sinh viên. Toàn bộ giao diện được thiết kế theo phong cách tối giản (Minimalism), lược bỏ các đoạn văn bản dài dòng, tối ưu cỡ chữ dễ đọc (text-sm, text-base) và sử dụng component NoiDungBaiTapCard hỗ trợ hiển thị đẹp mắt cả văn bản thường lẫn cú pháp Markdown có tô màu cú pháp mã nguồn.")

    # ================= 2.4 =================
    add_h2("2.4 Cơ sở dữ liệu và Đóng gói Triển khai")

    add_h3("2.4.1 Hệ quản trị cơ sở dữ liệu quan hệ MySQL 8.0 chuẩn hóa 3NF")
    add_p("Cơ sở dữ liệu được xây dựng trên nền tảng MySQL 8.0 với bảng mã đa ngôn ngữ utf8mb4_unicode_ci, thiết kế chuẩn hóa Dạng chuẩn 3 (3NF) gồm 10 bảng quan hệ cốt lõi:")

    # Table 2.2: Database
    table_db = doc.add_table(rows=11, cols=3)
    table_db.alignment = WD_TABLE_ALIGNMENT.CENTER
    table_db.autofit = False
    
    headers_db = ["Tên bảng CSDL", "Ý nghĩa nghiệp vụ", "Các trường dữ liệu chính"]
    widths_db = [Cm(3.8), Cm(4.5), Cm(7.7)]
    for c_idx, h_text in enumerate(headers_db):
        cell = table_db.cell(0, c_idx)
        cell.width = widths_db[c_idx]
        set_cell_background(cell, "E6F0FA")
        set_cell_margins(cell, top=50, bottom=50, left=70, right=70)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.line_spacing = 1.0
        r = p.add_run(h_text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(11)
        r.bold = True

    data_db = [
        ("nguoi_dung", "Lưu thông tin tài khoản", "id, email, mat_khau, ho_ten, vai_tro, so_dien_thoai, anh_dai_dien, ngay_tao"),
        ("lop_hoc", "Lưu thông tin lớp học", "id, ten_lop, ma_lop, mo_ta, giang_vien_id, cho_phep_vao_bang_ma, ngay_tao"),
        ("thanh_vien_lop", "Quản lý thành viên lớp", "id, lop_hoc_id, sinh_vien_id, ngay_tham_gia, trang_thai"),
        ("bai_tap", "Lưu đề bài thực hành", "id, lop_hoc_id, tieu_de, noi_dung, han_nop, diem_toi_da, tep_dinh_kem"),
        ("bai_nop", "Lưu bài làm sinh viên", "id, bai_tap_id, sinh_vien_id, noi_dung, tep_dinh_kem, ngay_nop, trang_thai"),
        ("cham_diem", "Lưu kết quả đánh giá", "id, bai_nop_id, giang_vien_id, diem_so, nhan_xet, chi_tiet_tieu_chi, ngay_cham"),
        ("thong_bao", "Lưu thông báo hệ thống", "id, nguoi_dung_id, tieu_de, noi_dung, loai_thong_bao, da_doc, ngay_tao"),
        ("tien_do", "Theo dõi tiến độ học tập", "id, sinh_vien_id, bai_tap_id, trang_thai, ngay_cap_nhat"),
        ("lich_su_ai", "Nhật ký gọi dịch vụ AI", "id, nguoi_dung_id, loai_hanh_dong, yeu_cau, phan_hoi, thoi_gian_goi, token_su_dung"),
        ("sinh_vien_giao_vien", "Danh sách sinh viên phụ trách", "id, giang_vien_id, sinh_vien_id, ghi_chu, ngay_tao")
    ]
    for r_idx, row_data in enumerate(data_db):
        row = table_db.rows[r_idx + 1]
        for c_idx, val in enumerate(row_data):
            cell = row.cells[c_idx]
            cell.width = widths_db[c_idx]
            set_cell_margins(cell, top=40, bottom=40, left=70, right=70)
            set_cell_borders(cell)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if c_idx == 0 else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.line_spacing = 1.0
            r = p.add_run(val)
            r.font.name = 'Times New Roman'
            r.font.size = Pt(11)
            if c_idx == 0:
                r.bold = True

    add_h3("2.4.2 Đóng gói và điều phối dịch vụ với Docker và Docker Compose")
    add_p("Hệ thống áp dụng công nghệ ảo hóa đóng gói container bằng Docker để xóa bỏ sự sai lệch môi trường phát triển và sản xuất. Ứng dụng xây dựng Multi-stage Dockerfile cho Frontend (biên dịch bằng Node.js và phục vụ qua máy chủ Nginx Alpine dung lượng dưới 25MB) và Backend (biên dịch bằng Maven và chạy trên Eclipse Temurin JRE 21 tối giản). Tệp điều phối docker-compose.yml khởi chạy đồng bộ 4 container (MySQL Database, Backend API, Frontend Web, AI Gateway) trong một mạng nội bộ cô lập an toàn chỉ với một câu lệnh duy nhất: docker compose up -d.")

    # ================= 2.5 =================
    add_h2("2.5 Tích hợp Trí tuệ Nhân tạo Tạo sinh (Generative AI)")

    add_h3("2.5.1 Tổng quan về mô hình ngôn ngữ lớn Google Gemini (Gemini 2.0 / 1.5 Flash)")
    add_p("Hệ thống tích hợp nền tảng Google Gemini API, sử dụng dòng mô hình Gemini 2.0 Flash (kèm cơ chế dự phòng tự động chuyển sang gemini-1.5-flash khi gặp sự cố). Dòng mô hình Flash được tối ưu hóa đặc biệt cho các tác vụ thời gian thực với độ trễ phản hồi cực thấp (dưới 2 giây), chi phí tính toán kinh tế và cửa sổ ngữ cảnh khổng lồ hơn 1 triệu tokens, cho phép đưa trọn vẹn toàn bộ mã nguồn của một đồ án phức tạp vào ngữ cảnh phân tích mà không bị cắt tỉa dữ liệu. Khả năng đa phương thức và đọc hiểu mã nguồn vượt trội của Gemini giúp phân tích cú pháp, giải thuật và phát hiện lỗi logic với độ chính xác cao.")

    add_h3("2.5.2 Kỹ thuật Prompt Engineering và ràng buộc JSON Structured Output")
    add_p("Hệ thống áp dụng kỹ thuật thiết kế câu lệnh gợi ý (Prompt Engineering) chuyên sâu: định hình vai trò hệ thống (System Prompt) là Giảng viên hướng dẫn thực hành giàu kinh nghiệm sư phạm và Chuyên gia đánh giá mã nguồn; kết hợp kỹ thuật Few-shot Prompting (cung cấp các cặp ví dụ chấm mẫu chuẩn) và Chain-of-Thought (buộc AI phải lập luận phân tích lỗi trước khi kết luận điểm số).")
    add_p("Đặc biệt, hệ thống sử dụng cơ chế ràng buộc đầu ra cấu trúc chuẩn (Structured JSON Output) qua cấu hình response_mime_type: 'application/json' kết hợp định nghĩa JSON Schema nghiêm ngặt. Điều này đảm bảo AI luôn trả về chuỗi JSON chuẩn chứa đầy đủ các trường: điểm số gợi ý, điểm chi tiết theo tiêu chí rubric, danh sách lỗi sai cụ thể và lời phê sư phạm để Backend ánh xạ trực tiếp thành các Java DTO an toàn.")

    # Table 2.3: JSON Schema
    add_p("Bảng 2.3 mô tả chi tiết cấu trúc JSON Structured Output mà AI trả về phục vụ việc chấm điểm:", indent=False)
    t_json = doc.add_table(rows=6, cols=3)
    t_json.alignment = WD_TABLE_ALIGNMENT.CENTER
    t_json.autofit = False
    headers_json = ["Trường dữ liệu JSON", "Kiểu dữ liệu", "Ý nghĩa và Mục đích sử dụng"]
    widths_json = [Cm(4.0), Cm(3.2), Cm(8.8)]
    for c_i, h_txt in enumerate(headers_json):
        cell = t_json.cell(0, c_i)
        cell.width = widths_json[c_i]
        set_cell_background(cell, "E6F0FA")
        set_cell_margins(cell, top=50, bottom=50, left=70, right=70)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.line_spacing = 1.0
        r = p.add_run(h_txt)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(11)
        r.bold = True

    data_json = [
        ("diemSo", "Double / Float", "Điểm số tổng kết đề xuất cho sinh viên theo thang điểm bài tập (ví dụ 8.0/10.0)."),
        ("nhanXet", "String (Văn bản)", "Lời phê sư phạm tổng quát chỉ rõ ưu điểm và những điểm cần khắc phục của sinh viên."),
        ("chiTietTieuChi", "Array of Objects", "Mảng phân rã điểm theo từng tiêu chí Rubric: tên tiêu chí, điểm đạt được, điểm tối đa."),
        ("loiSaiCuThe", "Array of Strings", "Danh sách các lỗi sai cụ thể được AI phát hiện trực tiếp trong mã nguồn bài nộp."),
        ("keHoachHocTap", "Array of Strings", "Gợi ý các bước tự học và tài liệu cần xem lại để khắc phục các lỗi sai vừa mắc phải.")
    ]
    for r_i, r_data in enumerate(data_json):
        row = t_json.rows[r_i + 1]
        for c_i, val in enumerate(r_data):
            cell = row.cells[c_i]
            cell.width = widths_json[c_i]
            set_cell_margins(cell, top=40, bottom=40, left=70, right=70)
            set_cell_borders(cell)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if c_i == 1 else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.line_spacing = 1.0
            r = p.add_run(val)
            r.font.name = 'Times New Roman'
            r.font.size = Pt(11)
            if c_i == 0:
                r.bold = True

    add_h3("2.5.3 Cơ chế AI Semantic Grading phân tích bài nộp và mã nguồn thực tế")
    add_p("Khác biệt với các công cụ kiểm tra tự động truyền thống chỉ so khớp chuỗi đơn giản, hệ thống triển khai cơ chế đánh giá ngữ nghĩa chuyên sâu (Semantic Evaluation): Khi sinh viên nộp bài (file văn bản, tệp .docx, hoặc kho mã nguồn .zip), Backend tự động giải nén và trích xuất nội dung code thực tế. Dịch vụ AI đối chiếu toàn bộ mã nguồn của sinh viên với đề bài và thang điểm Rubric để phát hiện các lỗi sai chân thực: kiểm tra cài đặt đủ hàm chức năng, kiểm tra việc xử lý ngoại lệ try-catch khi kết nối CSDL hoặc đọc file, kiểm tra validate dữ liệu đầu vào (null, rỗng, số âm) và kiểm tra chuẩn đặt tên biến CamelCase theo quy ước Clean Code. AI tự động đề xuất điểm số và tạo lời phê sư phạm chỉ rõ tên hàm, tên tệp tin bị thiếu sót để Giảng viên kiểm tra và phê duyệt nhanh chóng.")

    # Image 2.4: AI Semantic Grading Flow
    add_image_with_caption('so_do_ai_semantic_grading.png', 'Hình 2.4: Sơ đồ quy trình đánh giá ngữ nghĩa AI Semantic Grading từ mã nguồn thực tế', width_inches=5.8)

    add_h3("2.5.4 Trợ lý AI Phân tích Lớp học và Đánh giá Học lực")
    add_p("Trợ lý AI Phân tích Lớp học (Class Analytics) hỗ trợ Giảng viên nắm bắt bức tranh toàn cảnh về tình hình học tập của toàn bộ sinh viên: AI tổng hợp phổ điểm, phân tích tỷ lệ sinh viên hoàn thành bài tập, phát hiện các nhóm kiến thức mà nhiều sinh viên gặp khó khăn và đề xuất những điều chỉnh sư phạm phù hợp giúp nâng cao chất lượng đào tạo.")

    add_h3("2.5.5 Trợ lý Gia sư AI 24/7 và Lộ trình học tập cứu điểm cá nhân hóa")
    add_p("Hộp thoại Trợ lý Gia sư AI 24/7 (AI Tutor) hoạt động theo triết lý sư phạm gợi mở: giải thích các khái niệm lý thuyết trừu tượng bằng ví dụ trực quan, hướng dẫn phương pháp giải bài tập từng bước và hỗ trợ sinh viên gỡ lỗi (Debug) bằng cách phân tích nguyên nhân sai sót thay vì giải hộ toàn bộ bài tập.")
    add_p("Hệ thống chạy thuật toán theo dõi định kỳ tiến độ của sinh viên: Khi phát hiện sinh viên có bài tập bị điểm kém (dưới 6.0 điểm) hoặc có bài tập sắp đến hạn chót (Deadline trong 24h - 48h), hệ thống tự động kích hoạt trạng thái 'Cảnh báo nguy cơ trượt môn'. AI tự động sinh ra Lộ trình hoạt động AI hôm nay (AI Daily Roadmap) phân chia thành 3 ca học cụ thể trong ngày (Ca học 1, Ca học 2, Ca học 3) kèm theo các mục tiêu nhỏ cần hoàn thành, cung cấp kế hoạch bứt phá điểm số cá nhân hóa giúp sinh viên kịp thời lấp đầy lỗ hổng kiến thức và vượt qua môn học an toàn.")

    doc.save(output_path)
    print(f"Successfully generated definitive Chapter 2 document at: {output_path}")

if __name__ == '__main__':
    build_full_chapter_2(r"c:\Users\DELL\OneDrive\Máy tính\DATN\quanlyhoctap\CHUONG_2_CO_SO_LY_THUYET_HOAN_CHINH.docx")

