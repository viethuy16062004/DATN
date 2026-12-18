# -*- coding: utf-8 -*-
"""
Script to update section 3.3 in tao_chuong_3_word.py with 10 tables matching 100%
the uploaded ERD image (media_1795360368704_d58d92d3.jpg) and the table layout
from reference image (media_1795360413764_1fcea0a2.png).
"""

with open("tao_chuong_3_word.py", "r", encoding="utf-8") as f:
    content = f.read()

# 1. Update TOC lines if needed
old_toc = """    add_toc_line(2, "3.3 Thiết kế cơ sở dữ liệu (Database Design)", is_bold=True)
    add_toc_line(3, "3.3.1 Lược đồ thực thể liên kết (ERD)")
    add_toc_line(3, "3.3.2 Mô tả chi tiết các bảng dữ liệu (Data Dictionary)")"""

new_toc = """    add_toc_line(2, "3.3 Thiết kế cơ sở dữ liệu (Database Design)", is_bold=True)
    add_toc_line(3, "3.3.1 Lược đồ thực thể liên kết (ERD)")
    add_toc_line(3, "3.3.2 Mô tả chi tiết các bảng dữ liệu (Data Dictionary)")
    add_toc_line(4, "      3.3.2.1 Bảng dữ liệu người dùng (nguoi_dung)")
    add_toc_line(4, "      3.3.2.2 Bảng dữ liệu lớp học (lop_hoc)")
    add_toc_line(4, "      3.3.2.3 Bảng dữ liệu thành viên lớp (thanh_vien_lop)")
    add_toc_line(4, "      3.3.2.4 Bảng dữ liệu sinh viên - giảng viên (sinh_vien_giao_vien)")
    add_toc_line(4, "      3.3.2.5 Bảng dữ liệu bài tập (bai_tap)")
    add_toc_line(4, "      3.3.2.6 Bảng dữ liệu bài nộp (bai_nop)")
    add_toc_line(4, "      3.3.2.7 Bảng dữ liệu chấm điểm (cham_diem)")
    add_toc_line(4, "      3.3.2.8 Bảng dữ liệu tiến độ học tập (tien_do)")
    add_toc_line(4, "      3.3.2.9 Bảng dữ liệu thông báo hệ thống (thong_bao)")
    add_toc_line(4, "      3.3.2.10 Bảng dữ liệu lịch sử tương tác AI (lich_su_ai)")"""

if old_toc in content:
    content = content.replace(old_toc, new_toc, 1)

# 2. Add helper function add_db_table_standard
db_func_def = '''    def set_cell_black_borders(cell):
        tcPr = cell._tc.get_or_add_tcPr()
        tcBorders = parse_xml(f'<w:tcBorders {nsdecls("w")}>'
                              f'<w:top w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
                              f'<w:bottom w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
                              f'<w:left w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
                              f'<w:right w:val="single" w:sz="4" w:space="0" w:color="000000"/>'
                              f'</w:tcBorders>')
        tcPr.append(tcBorders)

    def add_db_table_standard(rows_data, caption_text):
        """
        Tạo bảng đặc tả cấu trúc dữ liệu theo đúng chuẩn format mẫu (media_1795360413764_1fcea0a2.png):
        4 cột: Tên trường | Kiểu dữ liệu | Mô tả | Khóa
        Tiêu đề bảng căn giữa phía trên.
        """
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_before = Pt(8)
        p_cap.paragraph_format.space_after = Pt(3)
        run_cap = p_cap.add_run(caption_text)
        run_cap.bold = True
        run_cap.font.name = 'Times New Roman'
        run_cap.font.size = Pt(11)
        run_cap.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

        headers = ["Tên trường", "Kiểu dữ liệu", "Mô tả", "Khóa"]
        col_widths = [Cm(3.2), Cm(3.3), Cm(7.8), Cm(1.7)]

        table = doc.add_table(rows=len(rows_data) + 1, cols=4)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        table.autofit = False

        # Header Row
        hdr_cells = table.rows[0].cells
        for i, header_text in enumerate(headers):
            hdr_cells[i].text = header_text
            hdr_cells[i].width = col_widths[i]
            set_cell_background(hdr_cells[i], "F2F2F2")
            set_cell_margins(hdr_cells[i], top=65, bottom=65, left=75, right=75)
            set_cell_black_borders(hdr_cells[i])
            for p in hdr_cells[i].paragraphs:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p.paragraph_format.line_spacing = 1.0
                p.paragraph_format.space_before = Pt(0)
                p.paragraph_format.space_after = Pt(0)
                for run in p.runs:
                    run.font.name = 'Times New Roman'
                    run.font.size = Pt(11)
                    run.bold = True
                    run.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

        # Data Rows
        for r_idx, row_values in enumerate(rows_data):
            row_cells = table.rows[r_idx + 1].cells
            for c_idx in range(4):
                val = row_values[c_idx]
                row_cells[c_idx].text = val
                row_cells[c_idx].width = col_widths[c_idx]
                set_cell_margins(row_cells[c_idx], top=55, bottom=55, left=75, right=75)
                set_cell_black_borders(row_cells[c_idx])
                for p in row_cells[c_idx].paragraphs:
                    p.paragraph_format.line_spacing = 1.05
                    p.paragraph_format.space_before = Pt(0)
                    p.paragraph_format.space_after = Pt(0)
                    if c_idx == 0:
                        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                        for run in p.runs:
                            run.font.name = 'Times New Roman'
                            run.font.size = Pt(10.5)
                            run.bold = True
                            run.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
                    elif c_idx == 1:
                        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                        for run in p.runs:
                            run.font.name = 'Times New Roman'
                            run.font.size = Pt(10)
                            run.font.color.rgb = RGBColor(0x11, 0x18, 0x27)
                    elif c_idx == 2:
                        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
                        for run in p.runs:
                            run.font.name = 'Times New Roman'
                            run.font.size = Pt(10)
                            run.font.color.rgb = RGBColor(0x11, 0x18, 0x27)
                    elif c_idx == 3:
                        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                        for run in p.runs:
                            run.font.name = 'Times New Roman'
                            run.font.size = Pt(10.5)
                            run.bold = True
                            run.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

        p_spacer = doc.add_paragraph()
        p_spacer.paragraph_format.space_before = Pt(0)
        p_spacer.paragraph_format.space_after = Pt(5)
'''

# 3. New Section 3.3 and Section 3.4 Content
new_sec_3_3_and_3_4 = '''    # ================= 3.3 THIẾT KẾ CƠ SỞ DỮ LIỆU =================
    add_h2("3.3 Thiết kế cơ sở dữ liệu (Database Design)")
    add_body_p("Cơ sở dữ liệu của hệ thống Quản lý học tập thông minh Smart LMS được xây dựng trên hệ quản trị cơ sở dữ liệu quan hệ MySQL 8.0, tuân thủ nghiêm ngặt các nguyên tắc chuẩn hóa dữ liệu mức 3 (Third Normal Form - 3NF). Thiết kế loại bỏ hoàn toàn các dị thường dư thừa dữ liệu (Redundancy Anomalies), ngăn ngừa các lỗi bất nhất khi chèn, sửa hoặc xóa dữ liệu, đồng thời đảm bảo tính toàn vẹn tham chiếu thông qua hệ thống khóa chính (PK) và khóa ngoại (FK) chặt chẽ. Hệ thống bảng được tối ưu hóa chỉ mục (Indexes) trên các trường thường xuyên tra cứu như email, mã lớp, mã bài nộp nhằm đáp ứng tải truy cập đồng thời lớn và phục vụ các bài toán truy vấn phân tích học tập.")

    # 3.3.1 LƯỢC ĐỒ THỰC THỂ LIÊN KẾT (ERD)
    add_h3("3.3.1 Lược đồ thực thể liên kết (ERD)")
    add_body_p("Lược đồ thực thể liên kết (Entity Relationship Diagram - ERD) của hệ thống bao gồm chính xác 10 bảng thực thể cốt lõi, phản ánh toàn diện các luồng nghiệp vụ giảng dạy, học tập và tương tác AI:")
    add_bullet_p("Quan hệ 1 - N giữa `nguoi_dung` (Giảng viên) và `lop_hoc`: ", "Một tài khoản người dùng có vai trò GIAO_VIEN có thể khởi tạo và quản trị nhiều lớp học trong từng học kỳ thông qua khóa ngoại `giao_vien_id`.")
    add_bullet_p("Quan hệ N - N giữa `nguoi_dung` (Sinh viên) và `lop_hoc`: ", "Được phân rã qua bảng trung gian `thanh_vien_lop` với hai khóa ngoại `sinh_vien_id` và `lop_hoc_id`, phản ánh một sinh viên có thể tham gia nhiều lớp học và mỗi lớp học tập hợp nhiều sinh viên.")
    add_bullet_p("Quan hệ N - N quản lý chuyên môn giữa `nguoi_dung` (Giảng viên) và `nguoi_dung` (Sinh viên): ", "Được thiết lập thông qua bảng `sinh_vien_giao_vien` với hai khóa ngoại `giao_vien_id` và `sinh_vien_id`, phục vụ việc giảng viên theo dõi, ghi chú chuyên môn cá nhân hóa cho từng sinh viên.")
    add_bullet_p("Quan hệ 1 - N giữa `lop_hoc` và `bai_tap`: ", "Trong một không gian lớp học, giảng viên có thể công bố nhiều bài tập theo tiến trình tuần học qua khóa ngoại `lop_hoc_id`.")
    add_bullet_p("Quan hệ 1 - N giữa `bai_tap` và `bai_nop`: ", "Mỗi đề bài tập được giao sẽ nhận về nhiều bài làm nộp lên từ các sinh viên thuộc lớp thông qua khóa ngoại `bai_tap_id`.")
    add_bullet_p("Quan hệ 1 - N giữa `nguoi_dung` (Sinh viên) và `bai_nop`: ", "Một sinh viên có thể thực hiện nộp nhiều bài tập khác nhau trong suốt khóa học thông qua khóa ngoại `sinh_vien_id`.")
    add_bullet_p("Quan hệ 1 - 1 giữa `bai_nop` và `cham_diem`: ", "Mỗi bài nộp của sinh viên có duy nhất một kết quả chấm điểm chính thức do giảng viên phê duyệt. Mối quan hệ được ràng buộc chặt chẽ qua khóa ngoại `bai_nop_id` kết hợp ràng buộc UNIQUE.")
    add_bullet_p("Quan hệ 1 - N giữa `nguoi_dung` (Giảng viên) và `cham_diem`: ", "Một giảng viên có thể thực hiện chấm điểm và công bố nhận xét cho nhiều bài làm của sinh viên qua khóa ngoại `giao_vien_id`.")
    add_bullet_p("Quan hệ liên kết tổng hợp giữa (`sinh_vien_id`, `lop_hoc_id`) và `tien_do`: ", "Mỗi sinh viên trong một lớp học cụ thể sở hữu một bản ghi theo dõi tiến độ duy nhất qua bảng `tien_do`, tự động cập nhật tổng bài tập, bài đã nộp, bài đã chấm, điểm trung bình và tỷ lệ hoàn thành.")
    add_bullet_p("Quan hệ 1 - N giữa `nguoi_dung` và `thong_bao`: ", "Một người dùng nhận về nhiều thông báo trong hòm thư cá nhân liên quan đến bài tập mới, kết quả điểm số hoặc nhắc nhở qua khóa ngoại `nguoi_nhan_id`.")
    add_bullet_p("Quan hệ 1 - N giữa `nguoi_dung` và `lich_su_ai`: ", "Mỗi người dùng lưu vết toàn bộ các phiên tương tác, hội thoại hỏi đáp và phản hồi phân tích từ trợ lý trí tuệ nhân tạo Gemini AI qua khóa ngoại `nguoi_dung_id`.")

    add_figure("hinh_3_22_erd_co_so_du_lieu.png", "Hình 3.22: Lược đồ thực thể liên kết (ERD) cơ sở dữ liệu Smart LMS", width_inch=6.3)

    # 3.3.2 MÔ TẢ CHI TIẾT CÁC BẢNG DỮ LIỆU
    add_h3("3.3.2 Mô tả chi tiết các bảng dữ liệu (Data Dictionary)")
    add_body_p("Phần này trình bày từ điển dữ liệu (Data Dictionary) chi tiết của toàn bộ 10 bảng thực thể trong hệ thống, bao gồm tên trường, kiểu dữ liệu, ngữ nghĩa nghiệp vụ và các ràng buộc khóa (PK: Khóa chính, FK: Khóa ngoại, UK: Khóa duy nhất).")

    # 3.3.2.1 Bảng nguoi_dung
    add_h4("3.3.2.1 Bảng dữ liệu người dùng (nguoi_dung)")
    add_body_p("Bảng `nguoi_dung` lưu trữ thông tin tài khoản, danh tính cá nhân và quyền hạn truy cập của toàn bộ các đối tượng người dùng tham gia vào hệ thống (Quản trị viên, Giảng viên, Sinh viên).")
    rows_nguoi_dung = [
        ["id", "BIGINT", "Khóa chính tài khoản người dùng, tự động tăng", "PK"],
        ["email", "VARCHAR(150)", "Địa chỉ email duy nhất dùng để đăng nhập và nhận thông báo hệ thống", "UK"],
        ["mat_khau", "VARCHAR(255)", "Mật khẩu tài khoản đã được mã hóa an toàn bằng thuật toán BCrypt", ""],
        ["ho_ten", "VARCHAR(100)", "Họ và tên đầy đủ của người dùng (Sinh viên, Giảng viên, Quản trị viên)", ""],
        ["so_dien_thoai", "VARCHAR(20)", "Số điện thoại liên hệ cá nhân của người dùng", ""],
        ["vai_tro", "ENUM(...)", "Vai trò phân quyền hệ thống: 'ADMIN', 'GIAO_VIEN', 'SINH_VIEN'", ""],
        ["anh_dai_dien", "VARCHAR(255)", "Đường dẫn URL ảnh đại diện cá nhân lưu trữ trên hệ thống", ""],
        ["ngay_tao", "DATETIME", "Thời điểm tạo tài khoản người dùng trên hệ thống", ""],
        ["ngay_cap_nhat", "DATETIME", "Thời điểm cập nhật thông tin tài khoản gần nhất", ""],
        ["gioi_tinh", "VARCHAR(20)", "Giới tính người dùng: 'NAM', 'NU', 'KHAC'", ""]
    ]
    add_db_table_standard(rows_nguoi_dung, "Bảng 3.26 Mô tả dữ liệu bảng nguoi_dung")

    # 3.3.2.2 Bảng lop_hoc
    add_h4("3.3.2.2 Bảng dữ liệu lớp học (lop_hoc)")
    add_body_p("Bảng `lop_hoc` quản lý thông tin các không gian học tập trực tuyến do giảng viên phụ trách, bao gồm mã mời tham gia, ảnh bìa và cấu hình tự do tham gia.")
    rows_lop_hoc = [
        ["id", "BIGINT", "Khóa chính lớp học, tự động tăng", "PK"],
        ["ten_lop", "VARCHAR(200)", "Tên lớp học hoặc học phần đào tạo do giảng viên thiết lập", ""],
        ["mo_ta", "TEXT", "Mô tả chi tiết mục tiêu môn học, đề cương và yêu cầu giảng dạy", ""],
        ["ma_lop", "VARCHAR(50)", "Mã tham gia lớp học duy nhất gồm chuỗi ký tự ngẫu nhiên", "UK"],
        ["anh_bia", "VARCHAR(255)", "Đường dẫn ảnh bìa đại diện trang trí không gian lớp học", ""],
        ["giao_vien_id", "BIGINT", "Khóa ngoại tham chiếu đến giảng viên quản lý (nguoi_dung.id)", "FK"],
        ["ngay_tao", "DATETIME", "Thời điểm khởi tạo lớp học", ""],
        ["ngay_cap_nhat", "DATETIME", "Thời điểm cập nhật thông tin lớp học gần nhất", ""],
        ["cho_phep_ma_lop", "BIT(1)", "Trạng thái cho phép sinh viên tự tham gia qua mã lớp (1: Bật, 0: Khóa)", ""]
    ]
    add_db_table_standard(rows_lop_hoc, "Bảng 3.27 Mô tả dữ liệu bảng lop_hoc")

    # 3.3.2.3 Bảng thanh_vien_lop
    add_h4("3.3.2.3 Bảng dữ liệu thành viên lớp (thanh_vien_lop)")
    add_body_p("Bảng `thanh_vien_lop` đóng vai trò thực thể liên kết phân rã quan hệ N - N giữa sinh viên và lớp học, lưu trữ danh sách và thời điểm sinh viên tham gia lớp.")
    rows_thanh_vien_lop = [
        ["id", "BIGINT", "Khóa chính bản ghi thành viên lớp học, tự động tăng", "PK"],
        ["lop_hoc_id", "BIGINT", "Khóa ngoại tham chiếu đến lớp học tham gia (lop_hoc.id)", "FK"],
        ["sinh_vien_id", "BIGINT", "Khóa ngoại tham chiếu đến tài khoản sinh viên (nguoi_dung.id)", "FK"],
        ["ngay_tham_gia", "DATETIME", "Thời điểm sinh viên chính thức gia nhập vào danh sách lớp", ""]
    ]
    add_db_table_standard(rows_thanh_vien_lop, "Bảng 3.28 Mô tả dữ liệu bảng thanh_vien_lop")

    # 3.3.2.4 Bảng sinh_vien_giao_vien
    add_h4("3.3.2.4 Bảng dữ liệu quan hệ sinh viên - giảng viên (sinh_vien_giao_vien)")
    add_body_p("Bảng `sinh_vien_giao_vien` lưu trữ mối quan hệ sư phạm trực tiếp giữa giảng viên và từng sinh viên cụ thể, phục vụ việc giảng viên ghi chú, theo dõi riêng tiến độ học tập và năng lực cá nhân.")
    rows_sinh_vien_giao_vien = [
        ["id", "BIGINT", "Khóa chính bản ghi liên kết sinh viên - giảng viên, tự động tăng", "PK"],
        ["ghi_chu", "VARCHAR(255)", "Ghi chú chuyên môn của giảng viên về tình hình học tập của sinh viên", ""],
        ["ngay_tao", "DATETIME(6)", "Thời điểm ghi nhận mối liên kết sư phạm giữa giảng viên và sinh viên", ""],
        ["giao_vien_id", "BIGINT", "Khóa ngoại tham chiếu đến tài khoản giảng viên phụ trách (nguoi_dung.id)", "FK"],
        ["sinh_vien_id", "BIGINT", "Khóa ngoại tham chiếu đến tài khoản sinh viên được theo dõi (nguoi_dung.id)", "FK"]
    ]
    add_db_table_standard(rows_sinh_vien_giao_vien, "Bảng 3.29 Mô tả dữ liệu bảng sinh_vien_giao_vien")

    # 3.3.2.5 Bảng bai_tap
    add_h4("3.3.2.5 Bảng dữ liệu bài tập (bai_tap)")
    add_body_p("Bảng `bai_tap` quản lý các đề bài tập, nhiệm vụ học tập do giảng viên tạo ra trong từng lớp học, bao gồm nội dung đề bài, hạn chót nộp bài, thang điểm tối đa và tài liệu đính kèm.")
    rows_bai_tap = [
        ["id", "BIGINT", "Khóa chính bài tập, tự động tăng", "PK"],
        ["lop_hoc_id", "BIGINT", "Khóa ngoại tham chiếu đến lớp học được giao bài tập (lop_hoc.id)", "FK"],
        ["tieu_de", "VARCHAR(255)", "Tiêu đề nhiệm vụ hoặc bài tập cần thực hiện", ""],
        ["noi_dung", "LONGTEXT", "Nội dung yêu cầu bài tập chi tiết, cấu trúc đề bài và rubric đánh giá", ""],
        ["han_nop", "DATETIME", "Thời hạn chót tiếp nhận bài nộp của sinh viên", ""],
        ["diem_toi_da", "DOUBLE", "Thang điểm tối đa của bài tập (mặc định chuẩn 10.0 điểm)", ""],
        ["tep_dinh_kem", "VARCHAR(255)", "Đường dẫn tệp tài liệu, đề bài hoặc tập tin hướng dẫn đính kèm", ""],
        ["ngay_tao", "DATETIME", "Thời điểm giảng viên đăng tải bài tập lên hệ thống", ""],
        ["ngay_cap_nhat", "DATETIME", "Thời điểm cập nhật nội dung bài tập gần nhất", ""]
    ]
    add_db_table_standard(rows_bai_tap, "Bảng 3.30 Mô tả dữ liệu bảng bai_tap")

    # 3.3.2.6 Bảng bai_nop
    add_h4("3.3.2.6 Bảng dữ liệu bài nộp (bai_nop)")
    add_body_p("Bảng `bai_nop` lưu trữ thông tin các bài làm nộp về từ sinh viên cho từng bài tập, ghi nhận nội dung văn bản, tệp đính kèm nộp bài, thời điểm nộp và trạng thái nộp bài.")
    rows_bai_nop = [
        ["id", "BIGINT", "Khóa chính bản ghi nộp bài, tự động tăng", "PK"],
        ["bai_tap_id", "BIGINT", "Khóa ngoại tham chiếu đến bài tập tương ứng (bai_tap.id)", "FK"],
        ["sinh_vien_id", "BIGINT", "Khóa ngoại tham chiếu đến tài khoản sinh viên nộp bài (nguoi_dung.id)", "FK"],
        ["noi_dung", "LONGTEXT", "Nội dung bài làm trực tiếp bằng văn bản hoặc mã nguồn của sinh viên", ""],
        ["tep_nop", "VARCHAR(255)", "Đường dẫn tệp bài tập sinh viên tải lên hệ thống (PDF, ZIP, DOCX...)", ""],
        ["trang_thai", "ENUM(...)", "Trạng thái bài nộp: 'DA_NOP', 'NOP_MUON', 'DA_CHAM'", ""],
        ["ngay_nop", "DATETIME", "Thời điểm sinh viên xác nhận nộp bài vào hệ thống", ""]
    ]
    add_db_table_standard(rows_bai_nop, "Bảng 3.31 Mô tả dữ liệu bảng bai_nop")

    # 3.3.2.7 Bảng cham_diem
    add_h4("3.3.2.7 Bảng dữ liệu chấm điểm (cham_diem)")
    add_body_p("Bảng `cham_diem` lưu trữ kết quả đánh giá chính thức của bài nộp sau khi giảng viên xem xét, bao gồm điểm số, nhận xét sư phạm, chi tiết tiêu chí Rubric, phân tích năng lực và kế hoạch học tập cá nhân hóa do AI gợi ý.")
    rows_cham_diem = [
        ["id", "BIGINT", "Khóa chính bản ghi kết quả chấm điểm, tự động tăng", "PK"],
        ["bai_nop_id", "BIGINT", "Khóa ngoại tham chiếu duy nhất đến bài nộp tương ứng (bai_nop.id)", "FK, UK"],
        ["giao_vien_id", "BIGINT", "Khóa ngoại tham chiếu đến giảng viên thực hiện chấm điểm (nguoi_dung.id)", "FK"],
        ["diem_so", "DOUBLE", "Điểm số chính thức sau khi giảng viên ký duyệt (thang điểm 10.0)", ""],
        ["nhan_xet", "TEXT", "Lời nhận xét sư phạm tổng thể của giảng viên dành cho bài làm", ""],
        ["ngay_cham", "DATETIME", "Thời điểm hoàn tất và công bố kết quả chấm điểm cho sinh viên", ""],
        ["chi_tiet_tieu_chi", "TEXT", "Chi tiết phân rã điểm số và nhận xét theo từng tiêu chí trong Rubric", ""],
        ["danh_gia_nang_luc", "TEXT", "Phân tích thế mạnh và lỗ hổng kiến thức do AI hỗ trợ tổng hợp", ""],
        ["ke_hoach_hoc_tap", "LONGTEXT", "Lộ trình ôn tập và bài tập bổ trợ cá nhân hóa do AI khuyến nghị", ""]
    ]
    add_db_table_standard(rows_cham_diem, "Bảng 3.32 Mô tả dữ liệu bảng cham_diem")

    # 3.3.2.8 Bảng tien_do
    add_h4("3.3.2.8 Bảng dữ liệu tiến độ học tập (tien_do)")
    add_body_p("Bảng `tien_do` lưu trữ các chỉ số tổng hợp theo thời gian thực về quá trình học tập của từng sinh viên trong mỗi lớp học, hỗ trợ giảng viên phát hiện kịp thời sinh viên có nguy cơ học lực yếu.")
    rows_tien_do = [
        ["id", "BIGINT", "Khóa chính bản ghi tiến độ học tập, tự động tăng", "PK"],
        ["sinh_vien_id", "BIGINT", "Khóa ngoại tham chiếu đến tài khoản sinh viên (nguoi_dung.id)", "FK"],
        ["lop_hoc_id", "BIGINT", "Khóa ngoại tham chiếu đến lớp học được theo dõi (lop_hoc.id)", "FK"],
        ["tong_bai_tap", "INT", "Tổng số lượng bài tập hiện có được giao trong lớp học", ""],
        ["so_bai_da_nop", "INT", "Số lượng bài tập mà sinh viên đã nộp lên hệ thống", ""],
        ["so_bai_da_cham", "INT", "Số lượng bài tập của sinh viên đã được chấm điểm hoàn tất", ""],
        ["diem_trung_binh", "DOUBLE", "Điểm trung bình tích lũy hiện tại của sinh viên trong môn học", ""],
        ["phan_tram_hoan_thanh", "DOUBLE", "Tỷ lệ hoàn thành khối lượng bài tập của sinh viên (%)", ""],
        ["ngay_cap_nhat", "DATETIME", "Thời điểm hệ thống tự động tính toán lại chỉ số tiến độ gần nhất", ""]
    ]
    add_db_table_standard(rows_tien_do, "Bảng 3.33 Mô tả dữ liệu bảng tien_do")

    # 3.3.2.9 Bảng thong_bao
    add_h4("3.3.2.9 Bảng dữ liệu thông báo hệ thống (thong_bao)")
    add_body_p("Bảng `thong_bao` lưu trữ toàn bộ các thông báo sự kiện tự động gửi đến người dùng (bài tập mới được giao, bài tập có điểm, thông báo nhắc nhở hạn nộp hoặc thông báo từ quản trị viên).")
    rows_thong_bao = [
        ["id", "BIGINT", "Khóa chính bản ghi thông báo, tự động tăng", "PK"],
        ["nguoi_nhan_id", "BIGINT", "Khóa ngoại tham chiếu đến người dùng nhận thông báo (nguoi_dung.id)", "FK"],
        ["tieu_de", "VARCHAR(255)", "Tiêu đề ngắn gọn của thông báo gửi tới người dùng", ""],
        ["noi_dung", "TEXT", "Nội dung chi tiết thông báo về sự kiện bài tập, điểm số hoặc lịch học", ""],
        ["loai_thong_bao", "VARCHAR(50)", "Phân loại thông báo: 'BAI_TAP_MOI', 'DIEM_SO', 'NHAC_NHO', 'HE_THONG'", ""],
        ["lien_ket", "VARCHAR(255)", "Đường dẫn URL nội bộ điều hướng trực tiếp khi nhấn vào thông báo", ""],
        ["da_doc", "TINYINT(1)", "Trạng thái đã xem của thông báo (0: Chưa đọc, 1: Đã đọc)", ""],
        ["ngay_tao", "DATETIME", "Thời điểm hệ thống khởi tạo và phát hành thông báo", ""]
    ]
    add_db_table_standard(rows_thong_bao, "Bảng 3.34 Mô tả dữ liệu bảng thong_bao")

    # 3.3.2.10 Bảng lich_su_ai
    add_h4("3.3.2.10 Bảng dữ liệu lịch sử tương tác AI (lich_su_ai)")
    add_body_p("Bảng `lich_su_ai` lưu vết toàn bộ các phiên hội thoại và tương tác giữa người dùng với các dịch vụ AI thông minh (AI Tutor giải đáp thắc mắc, AI Semantic Grading gợi ý chấm điểm, AI Study Plan tạo kế hoạch học tập cá nhân hóa).")
    rows_lich_su_ai = [
        ["id", "BIGINT", "Khóa chính bản ghi nhật ký tương tác AI, tự động tăng", "PK"],
        ["nguoi_dung_id", "BIGINT", "Khóa ngoại tham chiếu đến người dùng tương tác với AI (nguoi_dung.id)", "FK"],
        ["cau_hoi", "LONGTEXT", "Nội dung câu hỏi hoặc yêu cầu (Prompt) gửi tới mô hình AI", ""],
        ["cau_tra_loi", "LONGTEXT", "Phản hồi hoàn chỉnh nhận được từ mô hình trí tuệ nhân tạo (AI Response)", ""],
        ["ngay_tao", "DATETIME", "Thời điểm bản ghi nhật ký tương tác AI được lưu trữ", ""],
        ["cau_hoi_dau_vao", "TEXT", "Ngữ cảnh hoặc dữ liệu đầu vào gốc trước khi đóng gói prompt hoàn chỉnh", ""],
        ["chuc_nang", "VARCHAR(50)", "Tính năng AI: 'AI_TUTOR', 'AI_GRADING', 'AI_STUDY_PLAN', 'AI_ANALYTICS'", ""],
        ["ket_qua_ai", "TEXT", "Kết quả phân tích trích xuất dạng JSON hoặc siêu dữ liệu xử lý phụ", ""]
    ]
    add_db_table_standard(rows_lich_su_ai, "Bảng 3.35 Mô tả dữ liệu bảng lich_su_ai")

    # ================= 3.4 THIẾT KẾ GIAO DIỆN VÀ TRẢI NGHIỆM NGƯỜI DÙNG =================
    add_h2("3.4 Thiết kế giao diện và trải nghiệm người dùng (UI/UX Design)")
    add_body_p("Giao diện người dùng của hệ thống Smart LMS được thiết kế theo trường phái hiện đại (Modern Clean & Functional UI), hướng tới đối tượng người dùng chính là Giảng viên và Sinh viên. Thiết kế chú trọng tối đa vào tính tập trung trong học tập, giảm thiểu sự xao nhãng thị giác và tối ưu hóa tốc độ tương tác trên nền tảng Web.")

    # 3.4.1 HỆ THỐNG DESIGN SYSTEM
    add_h3("3.4.1 Bảng màu quy chuẩn và hệ thống Design System")
    add_body_p("Hệ thống áp dụng bảng màu quy chuẩn nhất quán lấy cảm hứng từ các nền tảng giáo dục hàng đầu, phối hợp hài hòa giữa gam màu xanh công nghệ (Royal Blue) và màu vàng thông minh của AI:")
    add_figure("hinh_3_10_design_system_colors.png", "Hình 3.23: Bảng quy chuẩn màu sắc và hệ thống thành phần UI Design System", width_inch=6.2)

    # Bảng 3.36: Bảng mã màu UI
    headers_3_36 = ["Tên màu quy chuẩn", "Mã HEX", "Giá trị RGB", "Mục đích sử dụng chính trong giao diện"]
    widths_3_36 = [Cm(3.5), Cm(2.8), Cm(3.2), Cm(6.7)]
    rows_3_36 = [
        ["Brand Primary", "#2563eb", "rgb(37, 99, 235)", "Màu thương hiệu chính, nút hành động chính, viền active"],
        ["Brand Light", "#eff6ff", "rgb(239, 246, 255)", "Nền thẻ lớp học, hover menu điều hướng, badge thông tin"],
        ["Success Emerald", "#16a34a", "rgb(22, 163, 74)", "Badge 'Đã nộp', 'Đã duyệt', điểm số đạt yêu cầu (>=6.0)"],
        ["AI Feature Amber", "#f59e0b", "rgb(245, 158, 11)", "Nút kích hoạt AI Semantic Grading, Trợ lý ảo AI Tutor"],
        ["Danger Rose", "#e11d48", "rgb(225, 29, 72)", "Badge 'Quá hạn', Cảnh báo nguy cơ trượt môn (<6.0 điểm)"],
        ["Neutral Background", "#f8fafc", "rgb(248, 250, 252)", "Màu nền ứng dụng (Slate 50), giúp giảm mỏi mắt khi học lâu"],
        ["Text Heading", "#0f172a", "rgb(15, 23, 42)", "Màu chữ tiêu đề chính (Slate 900), độ tương phản cao"],
        ["Text Muted", "#64748b", "rgb(100, 116, 139)", "Màu chữ ngày tháng, số lượng sinh viên, mô tả phụ trợ"]
    ]
    add_table_custom(headers_3_36, rows_3_36, widths_3_36, "Bảng 3.36: Bảng thông số mã màu UI Design System hệ thống Smart LMS")
'''

# Find the start of old sec 3.3 and replace until right before 3.4.2
start_target = '    def set_cell_black_borders'
if start_target not in content:
    start_target = '    def add_db_table_standard'
if start_target not in content:
    start_target = '    # ================= 3.3 THIẾT KẾ CƠ SỞ DỮ LIỆU ================='

end_target = '    # 3.4.2 NGUYÊN TẮC THIẾT KẾ TRẢI NGHIỆM NGƯỜI DÙNG (UX)'

idx_start = content.find(start_target)
idx_end = content.find(end_target)
assert idx_start != -1, f"start_target {start_target} not found!"
assert idx_end != -1, f"end_target {end_target} not found!"

content = content[:idx_start] + db_func_def + "\n" + new_sec_3_3_and_3_4 + "\n" + content[idx_end:]

with open("tao_chuong_3_word.py", "w", encoding="utf-8") as f:
    f.write(content)

print("Successfully wrote updated tao_chuong_3_word.py!")
