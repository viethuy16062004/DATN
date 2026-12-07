package com.aiclassroom.dung_chung.ai;

import com.aiclassroom.sinh_vien.bai_nop.BaiNop;
import com.aiclassroom.sinh_vien.bai_nop.BaiNopRepository;
import com.aiclassroom.dung_chung.bai_tap.BaiTap;
import com.aiclassroom.dung_chung.bai_tap.BaiTapRepository;
import com.aiclassroom.dung_chung.cau_hinh.TienIchNguoiDung;
import com.aiclassroom.giang_vien.cham_diem.ChamDiem;
import com.aiclassroom.giang_vien.cham_diem.ChamDiemRepository;
import com.aiclassroom.dung_chung.lop_hoc.LopHoc;
import com.aiclassroom.dung_chung.lop_hoc.LopHocRepository;
import com.aiclassroom.dung_chung.lop_hoc.ThanhVienLop;
import com.aiclassroom.dung_chung.lop_hoc.ThanhVienLopRepository;
import com.aiclassroom.dung_chung.ngoai_le.NgoaiLeKhongCoQuyen;
import com.aiclassroom.dung_chung.ngoai_le.NgoaiLeKhongTimThay;
import com.aiclassroom.dung_chung.nguoi_dung.NguoiDung;
import com.aiclassroom.dung_chung.nguoi_dung.VaiTro;
import com.aiclassroom.dung_chung.tep_tin.DichVuTepTin;
import com.aiclassroom.dung_chung.tien_do.TienDo;
import com.aiclassroom.dung_chung.tien_do.TienDoRepository;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.time.Duration;
import java.time.LocalDateTime;
import java.time.format.DateTimeFormatter;
import java.util.*;
import java.util.stream.Collectors;

@Service
@RequiredArgsConstructor
@Slf4j
public class DichVuAi {

    private final GeminiDichVu geminiDichVu;
    private final KhachHangAiGateway khachHangAiGateway;
    private final LichSuAiRepository lichSuAiRepository;
    private final DichVuLichSuAi dichVuLichSuAi;
    private final BaiTapRepository baiTapRepository;
    private final BaiNopRepository baiNopRepository;
    private final ChamDiemRepository chamDiemRepository;
    private final LopHocRepository lopHocRepository;
    private final ThanhVienLopRepository thanhVienLopRepository;
    private final TienDoRepository tienDoRepository;
    private final DichVuTepTin dichVuTepTin;
    private final TienIchNguoiDung tienIchNguoiDung;

    private static final DateTimeFormatter FORMATTER = DateTimeFormatter.ofPattern("HH:mm dd/MM/yyyy");

    /**
     * Tổng hợp hồ sơ năng lực thực tế của từng sinh viên (điểm trung bình, mức năng lực,
     * lịch sử nhận xét/lỗi sai gần đây, số bài đã nộp) để cá nhân hóa toàn bộ phản hồi AI.
     */
    private String xayDungHoSoNangLucCaNhan(NguoiDung nd) {
        if (nd == null) {
            return "";
        }
        StringBuilder sb = new StringBuilder();
        sb.append("=== HỒ SƠ NĂNG LỰC CÁ NHÂN CỦA SINH VIÊN ===\n");
        sb.append("- Họ tên: ").append(nd.getHoTen()).append("\n");

        if (nd.getVaiTro() != VaiTro.SINH_VIEN) {
            sb.append("- Vai trò: ").append(nd.getVaiTro()).append("\n");
            return sb.toString();
        }

        try {
            List<BaiNop> dsBaiNop = baiNopRepository.findBySinhVien(nd);
            List<ChamDiem> dsChamDiem = dsBaiNop.isEmpty() ? List.of() : chamDiemRepository.findByBaiNopIn(dsBaiNop);

            double tongQuy10 = 0.0;
            int soBaiCoDiem = 0;
            for (ChamDiem cd : dsChamDiem) {
                if (cd.getDiemSo() != null) {
                    double maxDiem = (cd.getBaiNop() != null && cd.getBaiNop().getBaiTap() != null && cd.getBaiNop().getBaiTap().getDiemToiDa() != null && cd.getBaiNop().getBaiTap().getDiemToiDa() > 0)
                            ? cd.getBaiNop().getBaiTap().getDiemToiDa() : 10.0;
                    tongQuy10 += (cd.getDiemSo() / maxDiem) * 10.0;
                    soBaiCoDiem++;
                }
            }

            String mucNangLuc;
            String dinhHuongSuPham;
            if (soBaiCoDiem == 0) {
                mucNangLuc = "Chưa có dữ liệu điểm (Sinh viên mới / Chưa được chấm bài)";
                dinhHuongSuPham = "Giải thích rõ ràng, mạch lạc từng bước, nêu ví dụ minh họa trực quan.";
            } else {
                double gpa = Math.round((tongQuy10 / soBaiCoDiem) * 10.0) / 10.0;
                if (gpa < 5.0) {
                    mucNangLuc = "Cần củng cố nền tảng (Điểm TB: " + gpa + "/10)";
                    dinhHuongSuPham = "Giải thích chậm rãi từ kiến thức gốc, chia nhỏ bài toán thành các bước rất cụ thể, cảnh báo sớm lỗi cú pháp/logic cơ bản.";
                } else if (gpa < 7.0) {
                    mucNangLuc = "Trung bình - Đang tiến bộ (Điểm TB: " + gpa + "/10)";
                    dinhHuongSuPham = "Nhắc kỹ cách chọn cấu trúc dữ liệu, xử lý ngoại lệ và kiểm thử các ca biên (edge cases) để nâng điểm.";
                } else if (gpa < 8.5) {
                    mucNangLuc = "Khá (Điểm TB: " + gpa + "/10)";
                    dinhHuongSuPham = "Tập trung gợi mở tối ưu độ phức tạp thuật toán, Clean Code và xử lý triệt để các trường hợp đặc biệt.";
                } else {
                    mucNangLuc = "Giỏi / Xuất sắc (Điểm TB: " + gpa + "/10)";
                    dinhHuongSuPham = "Đi thẳng vào tư duy kiến trúc nâng cao, tối ưu hiệu năng O(N)/bộ nhớ và các kỹ thuật mở rộng.";
                }
            }

            sb.append("- Số bài đã nộp: ").append(dsBaiNop.size()).append(" bài (").append(soBaiCoDiem).append(" bài đã có điểm)\n");
            sb.append("- Mức năng lực hiện tại: ").append(mucNangLuc).append("\n");
            sb.append("- Phong cách sư phạm cần áp dụng cho bạn này: ").append(dinhHuongSuPham).append("\n");

            if (!dsChamDiem.isEmpty()) {
                sb.append("- Lịch sử kết quả & nhận xét gần đây:\n");
                dsChamDiem.stream()
                        .sorted((a, b) -> Long.compare(b.getId(), a.getId()))
                        .limit(3)
                        .forEach(cd -> {
                            String tenBt = (cd.getBaiNop() != null && cd.getBaiNop().getBaiTap() != null)
                                    ? cd.getBaiNop().getBaiTap().getTieuDe() : "Bài tập";
                            Double maxD = (cd.getBaiNop() != null && cd.getBaiNop().getBaiTap() != null && cd.getBaiNop().getBaiTap().getDiemToiDa() != null)
                                    ? cd.getBaiNop().getBaiTap().getDiemToiDa() : 10.0;
                            String nx = (cd.getNhanXet() != null && !cd.getNhanXet().isBlank())
                                    ? cd.getNhanXet().replaceAll("\\s+", " ").trim() : "Không có nhận xét";
                            if (nx.length() > 180) nx = nx.substring(0, 180) + "...";
                            sb.append("  + ").append(tenBt).append(": ").append(cd.getDiemSo()).append("/").append(maxD)
                              .append(" | Nhận xét: ").append(nx).append("\n");
                        });
            }
        } catch (Exception e) {
            log.warn("Không thể tổng hợp hồ sơ năng lực cho {}: {}", nd.getHoTen(), e.getMessage());
        }
        return sb.toString();
    }

    public AiPhanHoi uuTienBaiTap(AiUuTienYeuCau yeuCau) {
        NguoiDung nd = tienIchNguoiDung.layNguoiDungHienTai();
        List<LopHoc> dsLop;

        if (yeuCau != null && yeuCau.getLopHocId() != null) {
            LopHoc lh = lopHocRepository.findById(yeuCau.getLopHocId())
                    .orElseThrow(() -> new NgoaiLeKhongTimThay("Không tìm thấy lớp học"));
            dsLop = List.of(lh);
        } else {
            List<ThanhVienLop> tvList = thanhVienLopRepository.findBySinhVien(nd);
            dsLop = tvList.stream().map(ThanhVienLop::getLopHoc).toList();
        }

        List<BaiTap> tatCaBaiTap = dsLop.isEmpty() 
                ? Collections.emptyList() 
                : baiTapRepository.findByLopHocInOrderByHanNopAsc(dsLop);
        List<Map<String, Object>> danhSachChuaNop = new ArrayList<>();
        LocalDateTime bayGio = LocalDateTime.now();

        for (BaiTap bt : tatCaBaiTap) {
            Optional<BaiNop> optBn = baiNopRepository.findByBaiTapAndSinhVien(bt, nd);
            if (optBn.isEmpty()) {
                long gioConLai = Duration.between(bayGio, bt.getHanNop()).toHours();
                Map<String, Object> map = new HashMap<>();
                map.put("baiTapId", bt.getId());
                map.put("tieuDe", bt.getTieuDe());
                map.put("tenLop", bt.getLopHoc().getTenLop());
                map.put("hanNop", bt.getHanNop().format(FORMATTER));
                map.put("gioConLai", gioConLai);
                map.put("diemToiDa", bt.getDiemToiDa());
                danhSachChuaNop.add(map);
            }
        }

        // 1. Gọi Google Gemini AI thật
        String promptHeThong = "Bạn là Trợ lý AI giáo dục thông minh của hệ thống AI Classroom. "
                + "Nhiệm vụ: Phân tích danh sách bài tập chưa nộp của sinh viên, xem xét thời hạn nộp, độ khó và thang điểm để sắp xếp thứ tự ưu tiên tối ưu nhất.";
        
        StringBuilder userPrompt = new StringBuilder();
        userPrompt.append("Sinh viên: ").append(nd.getHoTen()).append("\n");
        userPrompt.append("Danh sách bài tập cần làm:\n");
        if (danhSachChuaNop.isEmpty()) {
            userPrompt.append("- Hiện tại không có bài tập nào chưa nộp.");
        } else {
            for (Map<String, Object> m : danhSachChuaNop) {
                userPrompt.append(String.format("- Môn: %s | Bài: %s | Hạn: %s (còn %s giờ) | Điểm: %s\n",
                        m.get("tenLop"), m.get("tieuDe"), m.get("hanNop"), m.get("gioConLai"), m.get("diemToiDa")));
            }
        }
        userPrompt.append("\nYêu cầu: Hãy đưa ra thứ tự ưu tiên cụ thể và 3 khuyến nghị hành động ngắn gọn.");

        String geminiRes = geminiDichVu.goiGemini(promptHeThong, userPrompt.toString());
        AiPhanHoi phanHoi;

        if (geminiRes != null && !geminiRes.isBlank()) {
            List<String> goiY = List.of(
                    "Ưu tiên hoàn thành bài tập có hạn nộp gần nhất trong vòng 24 giờ",
                    "Chia nhỏ bài tập lớn thành các phiên học 25 phút Pomodoro",
                    "Đọc kỹ yêu cầu đề bài và kiểm tra các trường hợp biên trước khi nộp"
            );
            phanHoi = AiPhanHoi.builder()
                    .chucNang("UU_TIEN_BAI_TAP")
                    .tieuDe("Xếp hạng ưu tiên bài tập thông minh (Gemini AI)")
                    .noiDung(geminiRes)
                    .danhSachGoiY(goiY)
                    .duLieuBoSung(Map.of("tongSoBaiChuaNop", danhSachChuaNop.size(), "baiTap", danhSachChuaNop))
                    .build();
        } else {
            // Fallback Engine
            StringBuilder sb = new StringBuilder();
            sb.append("### 🎯 Danh Sách Thứ Tự Ưu Tiên Bài Tập (AI Phân Tích)\n\n");
            if (danhSachChuaNop.isEmpty()) {
                sb.append("Tuyệt vời! Bạn hiện tại đã hoàn thành tất cả các bài tập được giao. Hãy dành thời gian ôn lại kiến thức và nghỉ ngơi nhé!");
            } else {
                sb.append("Dựa trên thời hạn nộp bài (deadline) và trọng số điểm, dưới đây là thứ tự làm bài tối ưu nhất cho bạn:\n\n");
                int stt = 1;
                for (Map<String, Object> bt : danhSachChuaNop) {
                    long gio = (long) bt.get("gioConLai");
                    String doKhan = gio < 24 ? "🔴 RẤT GẤP (Dưới 24h)" : (gio < 72 ? "🟡 CẦN LÀM SỚM (1-3 ngày)" : "🟢 CÓ THỂ LÊN KẾ HOẠCH");
                    sb.append(stt++).append(". **").append(bt.get("tieuDe")).append("** - *").append(bt.get("tenLop")).append("*\n");
                    sb.append("   - Mức độ: ").append(doKhan).append("\n");
                    sb.append("   - Hạn chót: ").append(bt.get("hanNop")).append(" (còn khoảng ").append(gio > 0 ? gio + " giờ" : "đã quá hạn").append(")\n");
                    sb.append("   - Điểm tối đa: ").append(bt.get("diemToiDa")).append(" điểm\n\n");
                }
            }

            List<String> goiY = List.of(
                    "Hãy chia nhỏ bài tập có hạn gần nhất thành các phiên học 25 phút (Pomodoro)",
                    "Ưu tiên hoàn thiện bài tập có điểm số cao và hạn nộp dưới 24 giờ trước",
                    "Đọc kỹ yêu cầu bài tập và liên hệ AI định hướng nếu gặp bế tắc"
            );

            phanHoi = AiPhanHoi.builder()
                    .chucNang("UU_TIEN_BAI_TAP")
                    .tieuDe("Xếp hạng ưu tiên bài tập thông minh")
                    .noiDung(sb.toString())
                    .danhSachGoiY(goiY)
                    .duLieuBoSung(Map.of("tongSoBaiChuaNop", danhSachChuaNop.size(), "baiTap", danhSachChuaNop))
                    .build();
        }

        dichVuLichSuAi.luuLichSu(nd, "UU_TIEN_BAI_TAP", "Phân tích ưu tiên bài tập", phanHoi.getNoiDung());
        return phanHoi;
    }

    public AiPhanHoi dinhHuongBaiTap(AiDinhHuongYeuCau yeuCau) {
        NguoiDung nd = tienIchNguoiDung.layNguoiDungHienTai();
        
        String tieuDe = "Bài tập thực hành";
        String noiDung = "";
        String tenLop = "Lớp học thông minh";
        Double diemToiDa = 10.0;
        Long baiTapId = yeuCau.getBaiTapId();
        String tepDeBai = "";
        String baiLamHienTai = "";

        if (baiTapId != null) {
            Optional<BaiTap> optBt = baiTapRepository.findById(baiTapId);
            if (optBt.isPresent()) {
                BaiTap bt = optBt.get();
                tieuDe = bt.getTieuDe();
                noiDung = bt.getNoiDung() != null ? bt.getNoiDung() : "";
                tenLop = (bt.getLopHoc() != null) ? bt.getLopHoc().getTenLop() : tenLop;
                diemToiDa = bt.getDiemToiDa();
                if (bt.getTepDinhKem() != null && !bt.getTepDinhKem().isBlank()) {
                    tepDeBai = dichVuTepTin.docNoiDungTextTuDuongDan(bt.getTepDinhKem());
                }
                Optional<BaiNop> optBn = baiNopRepository.findByBaiTapAndSinhVien(bt, nd);
                if (optBn.isPresent()) {
                    BaiNop bn = optBn.get();
                    if (bn.getNoiDung() != null && !bn.getNoiDung().isBlank()) {
                        baiLamHienTai += bn.getNoiDung() + "\n";
                    }
                    if (bn.getTepNop() != null && !bn.getTepNop().isBlank()) {
                        baiLamHienTai += dichVuTepTin.docNoiDungTextTuDuongDan(bn.getTepNop());
                    }
                }
            }
        }

        if (yeuCau.getTieuDe() != null && !yeuCau.getTieuDe().isBlank()) {
            tieuDe = yeuCau.getTieuDe();
        }
        if (yeuCau.getNoiDung() != null && !yeuCau.getNoiDung().isBlank()) {
            noiDung = yeuCau.getNoiDung();
        }
        if (yeuCau.getTenLop() != null && !yeuCau.getTenLop().isBlank()) {
            tenLop = yeuCau.getTenLop();
        }

        // Làm sạch tiêu đề hiển thị
        String tieuDeChuan = tieuDe.replaceAll("^[#\\s]*Đề\\s*bài\\s*:\\s*", "").replaceAll("^[#\\s]*Bài\\s*tập\\s*:\\s*", "").trim();

        // 1. Gọi Google Gemini AI thật (cá nhân hóa theo năng lực từng sinh viên)
        String hoSoNangLuc = xayDungHoSoNangLucCaNhan(nd);
        String promptHeThong = "Bạn là Giảng viên Đại học và Trợ lý AI Sư phạm cao cấp Khoa Công nghệ Thông tin.\n"
                + "NGUYÊN TẮC BẮT BUỘC:\n"
                + "1. Cá nhân hóa sâu sắc theo HỒ SƠ NĂNG LỰC CÁ NHÂN của sinh viên đang hỏi (điều chỉnh độ chi tiết, ngôn ngữ giải thích và nhắc lại các lỗi sai trước đây nếu có; KHÔNG trả lời chung chung một khuôn mẫu cho mọi sinh viên).\n"
                + "2. Hướng dẫn tư duy, phân tích kiến trúc dữ liệu và các bước thực hiện tuần tự để sinh viên tự làm chủ kiến thức, TUYỆT ĐỐI KHÔNG GIẢI BÀI HỘ hoặc viết sẵn toàn bộ mã nguồn bài giải.\n"
                + "Hãy phân tích đề bài CỤ THỂ và định dạng câu trả lời theo đúng cấu trúc Markdown chuẩn:\n"
                + "> Lộ trình tư duy thuật toán và phương pháp giải quyết tối ưu cho bài: **" + tieuDeChuan + "** (cá nhân hóa cho **" + nd.getHoTen() + "**).\n\n"
                + "#### 📌 Bước 1: Phân Tích & Xác Định Input/Output\n"
                + "- **Input**: ...\n"
                + "- **Output**: ...\n\n"
                + "#### 📌 Bước 2: Kiến Trúc Cấu Trúc Dữ Liệu / Công Nghệ Áp Dụng\n"
                + "- ...\n\n"
                + "#### 📌 Bước 3: Thuật Toán & Luồng Xử Lý Chi Tiết Từng Bước\n"
                + "1. ...\n"
                + "2. ...\n\n"
                + "#### 📌 Bước 4: Kiểm Thử & Các Ca Biên Cần Lưu Ý (Edge Cases)\n"
                + "- ...";

        StringBuilder userPrompt = new StringBuilder();
        userPrompt.append(hoSoNangLuc).append("\n");
        userPrompt.append("=== THÔNG TIN BÀI TẬP ===\n");
        userPrompt.append("Môn học: ").append(tenLop).append("\n");
        userPrompt.append("Tên bài tập: ").append(tieuDeChuan).append("\n");
        if (!noiDung.isBlank()) {
            userPrompt.append("Nội dung/Yêu cầu đề bài:\n").append(noiDung).append("\n");
        }
        if (!tepDeBai.isBlank()) {
            String cut = tepDeBai.length() > 4000 ? tepDeBai.substring(0, 4000) + "\n...[còn tiếp]..." : tepDeBai;
            userPrompt.append("Nội dung tệp đính kèm đề bài:\n").append(cut).append("\n");
        }
        if (!baiLamHienTai.isBlank()) {
            String cut = baiLamHienTai.length() > 3500 ? baiLamHienTai.substring(0, 3500) + "\n...[còn tiếp]..." : baiLamHienTai;
            userPrompt.append("Bài làm/Bản nháp hiện tại của sinh viên (hãy nhận xét hướng đi hiện tại và gợi ý bước tiếp theo):\n").append(cut).append("\n");
        }
        userPrompt.append("Thang điểm: ").append(diemToiDa).append("\n");
        if (yeuCau.getCauHoiThem() != null && !yeuCau.getCauHoiThem().isBlank()) {
            userPrompt.append("Câu hỏi/Vướng mắc cụ thể của sinh viên: ").append(yeuCau.getCauHoiThem()).append("\n");
        }

        String geminiRes = geminiDichVu.goiGemini(promptHeThong, userPrompt.toString());
        AiPhanHoi phanHoi;

        if (geminiRes != null && !geminiRes.isBlank()) {
            List<String> goiY = List.of(
                    "Tự kiểm tra lại các trường hợp biên đặc biệt (Edge Cases)",
                    "Tối ưu hóa độ phức tạp thời gian O(N) và bộ nhớ",
                    "Nộp bài trước hạn chót ít nhất 2 tiếng để phòng ngừa sự cố mạng"
            );

            phanHoi = AiPhanHoi.builder()
                    .chucNang("DINH_HUONG_BAI_TAP")
                    .tieuDe("Định hướng giải quyết: " + tieuDeChuan)
                    .noiDung(geminiRes)
                    .danhSachGoiY(goiY)
                    .duLieuBoSung(Map.of("baiTapId", baiTapId != null ? baiTapId : 0L, "tieuDe", tieuDeChuan))
                    .build();
        } else {
            // Context-Aware Expert Pedagogical Generator
            String textLower = (tieuDeChuan + " " + noiDung + " " + (yeuCau.getCauHoiThem() != null ? yeuCau.getCauHoiThem() : "")).toLowerCase();
            StringBuilder sb = new StringBuilder();

            sb.append("> Hướng dẫn phương pháp tư duy và các bước thực hiện chi tiết cho: **").append(tieuDeChuan).append("**\n\n");

            if (yeuCau.getCauHoiThem() != null && !yeuCau.getCauHoiThem().isBlank()) {
                sb.append("#### 💡 Giải Đáp Thắc Mắc Cụ Thể: \"").append(yeuCau.getCauHoiThem().trim()).append("\"\n");
                sb.append("- Hãy phân tích câu hỏi trên thành 2 phần: điều kiện đầu vào (tiền điều kiện) và kết quả mong đợi sau khi thực thi.\n");
                sb.append("- Chú ý kiểm tra các giá trị đặc biệt (như giá trị rỗng `null`, chỉ số ngoài mảng `IndexOutOfBounds`, chia cho 0) trước khi xử lý logic chính.\n\n");
            }

            if (textLower.contains("cấu trúc dữ liệu") || textLower.contains("ccauas trúc") || textLower.contains("cây") || textLower.contains("tree") || textLower.contains("đồ thị") || textLower.contains("graph") || textLower.contains("danh sách") || textLower.contains("stack") || textLower.contains("queue") || textLower.contains("thuật toán") || textLower.contains("sort")) {
                sb.append("#### 📌 Bước 1: Mô Hình Hóa & Thiết Kế Cấu Trúc Dữ Liệu\n");
                sb.append("- **Định nghĩa Node / Thực thể**: Khai báo class/struct chứa dữ liệu (`data`) và các con trỏ liên kết (`next`, `prev`, `left`, `right`).\n");
                sb.append("- **Chọn giải thuật phù hợp**: Đánh giá độ phức tạp thuật toán (Time Complexity: $O(\\log N)$ hoặc $O(N)$) và bộ nhớ (Space Complexity: $O(1)$ hay $O(N)$).\n\n");

                sb.append("#### 📌 Bước 2: Triển Khai Các Hàm Thao Tác Cốt Lõi\n");
                sb.append("1. **Khởi tạo & Thêm mới (Insert/Add)**: Đảm bảo xử lý đúng khi cấu trúc rỗng (Root / Head là `null`) và khi chèn vào giữa/cuối.\n");
                sb.append("2. **Tìm kiếm & Duyệt (Traversal/Search)**: Áp dụng đệ quy (Recursion) hoặc vòng lặp (Iteration) qua từng phần tử theo thứ tự mong muốn (Pre-order, In-order, BFS, DFS).\n");
                sb.append("3. **Cập nhật & Xóa (Update/Delete)**: Quản lý kỹ việc giải phóng bộ nhớ hoặc nối lại liên kết con trỏ để không làm đứt gãy cấu trúc.\n\n");

                sb.append("#### 📌 Bước 3: Kiểm Thử & Các Ca Kiểm Thử Biên (Edge Cases)\n");
                sb.append("- **Test Case 1 (Cấu trúc rỗng)**: Gọi hàm tìm kiếm/xóa khi chưa có phần tử nào -> Hệ thống không bị crash (bắt ngoại lệ an toàn).\n");
                sb.append("- **Test Case 2 (1 phần tử duy nhất)**: Thao tác thêm rồi xóa 1 phần tử duy nhất -> Trạng thái cấu trúc trở về rỗng chuẩn xác.\n");
                sb.append("- **Test Case 3 (Dữ liệu trùng lặp / Dữ liệu lớn)**: Kiểm tra hiệu năng khi chèn nhiều phần tử ngẫu nhiên.");
            } else if (textLower.contains("api") || textLower.contains("spring") || textLower.contains("web") || textLower.contains("jwt") || textLower.contains("auth") || textLower.contains("react")) {
                sb.append("#### 📌 Bước 1: Thiết Kế Mô Hình Thực Thể & CSDL (Entity & DTO)\n");
                sb.append("- Xác định các bảng CSDL và quan hệ (`@OneToMany`, `@ManyToOne`, `@ManyToMany`).\n");
                sb.append("- Tạo các lớp DTO để nhận dữ liệu từ Client (Request DTO) và phản hồi ra ngoài (Response DTO), không để lộ trực tiếp Entity.\n\n");

                sb.append("#### 📌 Bước 2: Xây Dựng Kiến Trúc Phân Tầng (Controller -> Service -> Repository)\n");
                sb.append("1. **Repository Layer**: Khai báo các interface kế thừa `JpaRepository` với các query methods cần thiết.\n");
                sb.append("2. **Service Layer**: Cài đặt nghiệp vụ xử lý, xác thực dữ liệu đầu vào (Validation `@Valid`), mã hóa mật khẩu và xử lý ngoại lệ nghiệp vụ.\n");
                sb.append("3. **Controller Layer**: Định tuyến các endpoint RESTful chuẩn (`GET`, `POST`, `PUT`, `DELETE`) với mã trạng thái HTTP phù hợp (`200 OK`, `201 Created`, `400 Bad Request`, `404 Not Found`).\n\n");

                sb.append("#### 📌 Bước 3: Kiểm Thử Với Postman & Swagger\n");
                sb.append("- Kiểm thử luồng thành công (Happy Path) và kiểm thử các ca truyền thiếu trường bắt buộc hoặc sai định dạng token.");
            } else {
                sb.append("#### 📌 Bước 1: Phân Tích Yêu Cầu & Xác Định Input/Output\n");
                sb.append("- **Input**: Xác định rõ các biến số, kiểu dữ liệu và phạm vi giá trị đầu vào.\n");
                sb.append("- **Output**: Kết quả mong muốn cần trả về theo đúng định dạng đề bài yêu cầu.\n\n");

                sb.append("#### 📌 Bước 2: Triển Khai Logic Từng Bước\n");
                sb.append("1. Khởi tạo dự án, thiết lập các thư viện và cấu trúc thư mục rõ ràng.\n");
                sb.append("2. Cài đặt các hàm xử lý logic nghiệp vụ chính (Clean Code, đặt tên biến có ý nghĩa).\n");
                sb.append("3. Ghép nối các module và bổ sung xử lý ngoại lệ (`try-catch`, logging).\n\n");

                sb.append("#### 📌 Bước 3: Kiểm Thử & Tự Đánh Giá\n");
                sb.append("- Chạy kiểm thử với ít nhất 3 bộ dữ liệu: Dữ liệu chuẩn, Dữ liệu rỗng, Dữ liệu cận biên.");
            }

            List<String> goiY = List.of(
                    "Tự kiểm tra lại các trường hợp đặc biệt (Edge Cases)",
                    "Viết mã nguồn sạch (Clean Code), chú thích rõ ràng ở các hàm logic chính",
                    "Nộp bài trước thời hạn ít nhất 2 tiếng để phòng ngừa sự cố mạng"
            );

            phanHoi = AiPhanHoi.builder()
                    .chucNang("DINH_HUONG_BAI_TAP")
                    .tieuDe("Định hướng giải quyết: " + tieuDeChuan)
                    .noiDung(sb.toString())
                    .danhSachGoiY(goiY)
                    .duLieuBoSung(Map.of("baiTapId", baiTapId != null ? baiTapId : 0L, "tieuDe", tieuDeChuan))
                    .build();
        }

        dichVuLichSuAi.luuLichSu(nd, "DINH_HUONG_BAI_TAP", "Định hướng bài tập: " + tieuDeChuan, phanHoi.getNoiDung());
        return phanHoi;
    }

    public AiPhanHoi layDinhHuongHomNay() {
        return taoKeHoach(AiKeHoachYeuCau.builder()
                .soGioMoiNgay(3)
                .mucTieu("Tối ưu hóa học tập và hoàn thành bài tập theo năng lực cá nhân")
                .build());
    }

    public AiPhanHoi taoKeHoach(AiKeHoachYeuCau yeuCau) {
        NguoiDung nd = tienIchNguoiDung.layNguoiDungHienTai();
        List<ThanhVienLop> tvList = thanhVienLopRepository.findBySinhVien(nd);
        List<LopHoc> dsLop = tvList.stream().map(ThanhVienLop::getLopHoc).toList();
        List<BaiTap> tatCaBaiTap = dsLop.isEmpty() 
                ? Collections.emptyList() 
                : baiTapRepository.findByLopHocInOrderByHanNopAsc(dsLop);

        List<BaiNop> dsBaiNop = baiNopRepository.findBySinhVien(nd);
        Map<Long, BaiNop> mapBaiNop = dsBaiNop.stream()
                .filter(bn -> bn.getBaiTap() != null)
                .collect(Collectors.toMap(bn -> bn.getBaiTap().getId(), bn -> bn, (a, b) -> a));

        List<ChamDiem> dsChamDiem = dsBaiNop.isEmpty()
                ? Collections.emptyList()
                : chamDiemRepository.findByBaiNopIn(dsBaiNop);

        // 1. Tính toán Điểm trung bình thực tế giáo viên đã chấm & Tiến độ hoàn thành
        int tongSoBaiTap = tatCaBaiTap.size();
        int soBaiDaNop = dsBaiNop.size();
        int soBaiDaCham = dsChamDiem.size();
        int soBaiChuaNop = Math.max(0, tongSoBaiTap - soBaiDaNop);

        double tongDiemThang10 = 0.0;
        String nhanXetMoiNhat = null;
        for (ChamDiem cd : dsChamDiem) {
            double diemToiDa = (cd.getBaiNop() != null && cd.getBaiNop().getBaiTap() != null && cd.getBaiNop().getBaiTap().getDiemToiDa() != null)
                    ? cd.getBaiNop().getBaiTap().getDiemToiDa() : 10.0;
            double diemThang10 = diemToiDa > 0 ? (cd.getDiemSo() / diemToiDa) * 10.0 : cd.getDiemSo();
            tongDiemThang10 += diemThang10;
            if (cd.getNhanXet() != null && !cd.getNhanXet().isBlank()) {
                nhanXetMoiNhat = cd.getNhanXet();
            }
        }

        double diemTrungBinh = soBaiDaCham > 0 ? (tongDiemThang10 / soBaiDaCham) : 0.0;
        diemTrungBinh = Math.round(diemTrungBinh * 10.0) / 10.0;

        double tiLeHoanThanh = tongSoBaiTap > 0 ? ((double) soBaiDaNop * 100.0 / tongSoBaiTap) : 0.0;
        tiLeHoanThanh = Math.round(tiLeHoanThanh * 10.0) / 10.0;

        LocalDateTime bayGio = LocalDateTime.now();
        List<BaiTap> btChuaNopList = new ArrayList<>();
        int soBaiQuaHan = 0;
        int soBaiSapDenHan = 0;

        for (BaiTap bt : tatCaBaiTap) {
            if (!mapBaiNop.containsKey(bt.getId())) {
                btChuaNopList.add(bt);
                if (bt.getHanNop() != null) {
                    if (bt.getHanNop().isBefore(bayGio)) {
                        soBaiQuaHan++;
                    } else if (Duration.between(bayGio, bt.getHanNop()).toHours() <= 24) {
                        soBaiSapDenHan++;
                    }
                }
            }
        }

        // Bài tập ưu tiên số 1 cần xử lý
        BaiTap btUuTienNhat = btChuaNopList.stream()
                .filter(b -> b.getHanNop() != null && !b.getHanNop().isBefore(bayGio))
                .findFirst()
                .orElse(btChuaNopList.isEmpty() ? null : btChuaNopList.get(0));


        // 2. Phân loại Học lực & Tình trạng Học tập (Persona & Tiers)
        Map<Long, ChamDiem> mapChamDiemTheoBaiTap = new HashMap<>();
        for (ChamDiem cd : dsChamDiem) {
            if (cd.getBaiNop() != null && cd.getBaiNop().getBaiTap() != null) {
                mapChamDiemTheoBaiTap.put(cd.getBaiNop().getBaiTap().getId(), cd);
            }
        }

        // Phân tích chi tiết từng bài tập có sẵn của sinh viên
        List<Map<String, Object>> dsBaiYeu = new ArrayList<>();
        List<Map<String, Object>> dsBaiCanCaiThien = new ArrayList<>();
        List<Map<String, Object>> dsBaiTot = new ArrayList<>();

        for (BaiTap bt : tatCaBaiTap) {
            String tenLop = (bt.getLopHoc() != null) ? bt.getLopHoc().getTenLop() : "Môn học";
            boolean daNop = mapBaiNop.containsKey(bt.getId());
            boolean quaHan = (bt.getHanNop() != null && bt.getHanNop().isBefore(bayGio));

            if (mapChamDiemTheoBaiTap.containsKey(bt.getId())) {
                ChamDiem cd = mapChamDiemTheoBaiTap.get(bt.getId());
                double diemToiDa = (bt.getDiemToiDa() != null && bt.getDiemToiDa() > 0) ? bt.getDiemToiDa() : 10.0;
                double diemThang10 = Math.round((cd.getDiemSo() / diemToiDa * 10.0) * 10.0) / 10.0;
                String nhanXet = (cd.getNhanXet() != null && !cd.getNhanXet().isBlank()) ? cd.getNhanXet() : "Chưa có nhận xét chi tiết";

                if (diemThang10 < 6.0) {
                    Map<String, Object> map = new HashMap<>();
                    map.put("baiTapId", bt.getId());
                    map.put("tieuDe", bt.getTieuDe());
                    map.put("tenLop", tenLop);
                    map.put("diemSo", cd.getDiemSo());
                    map.put("diemThang10", diemThang10);
                    map.put("nhanXetGV", nhanXet);
                    map.put("mucDo", diemThang10 < 5.0 ? "NGUY_HIEM" : "YEU");
                    map.put("loiKhuyenKhacPhuc", "Điểm số đạt " + diemThang10 + "/10 (dưới 6.0). Cần ôn lại kiến thức cốt lõi môn " + tenLop + ", nhờ AI phân tích lại lỗi sai trong bài nộp và làm lại để củng cố nền tảng.");
                    dsBaiYeu.add(map);
                } else if (diemThang10 < 8.0) {
                    Map<String, Object> map = new HashMap<>();
                    map.put("baiTapId", bt.getId());
                    map.put("tieuDe", bt.getTieuDe());
                    map.put("tenLop", tenLop);
                    map.put("diemSo", cd.getDiemSo());
                    map.put("diemThang10", diemThang10);
                    map.put("nhanXetGV", nhanXet);
                    map.put("mucDo", "CAN_NANG_DIEM");
                    map.put("loiKhuyenKhacPhuc", "Đạt điểm khá (" + diemThang10 + "/10). Bổ sung kiểm thử ca biên (edge cases), xử lý ngoại lệ và tối ưu cấu trúc mã nguồn để bứt phá lên 8.5+.");
                    dsBaiCanCaiThien.add(map);
                } else {
                    Map<String, Object> map = new HashMap<>();
                    map.put("baiTapId", bt.getId());
                    map.put("tieuDe", bt.getTieuDe());
                    map.put("tenLop", tenLop);
                    map.put("diemThang10", diemThang10);
                    dsBaiTot.add(map);
                }
            } else if (!daNop) {
                if (quaHan) {
                    Map<String, Object> map = new HashMap<>();
                    map.put("baiTapId", bt.getId());
                    map.put("tieuDe", bt.getTieuDe());
                    map.put("tenLop", tenLop);
                    map.put("diemSo", 0.0);
                    map.put("diemThang10", 0.0);
                    map.put("nhanXetGV", "Đã quá hạn nộp nhưng chưa nộp bài");
                    map.put("mucDo", "QUA_HAN");
                    map.put("loiKhuyenKhacPhuc", "Bài tập đã quá hạn nộp. Cần hoàn thành gấp và chủ động liên hệ giảng viên môn " + tenLop + " để xin nộp bổ sung tránh bị điểm 0 điều kiện.");
                    dsBaiYeu.add(map);
                } else if (bt.getHanNop() != null && Duration.between(bayGio, bt.getHanNop()).toHours() <= 48) {
                    Map<String, Object> map = new HashMap<>();
                    map.put("baiTapId", bt.getId());
                    map.put("tieuDe", bt.getTieuDe());
                    map.put("tenLop", tenLop);
                    map.put("mucDo", "SAP_DEN_HAN");
                    map.put("loiKhuyenKhacPhuc", "Hạn nộp bài sắp đến (" + bt.getHanNop().format(FORMATTER) + "). Cần tập trung hoàn thiện và nộp bài trước hạn chót ít nhất 12 giờ.");
                    dsBaiCanCaiThien.add(map);
                }
            }
        }

        // Xác định phân cấp điểm: "DUOI_6", "DUOI_8", "TREN_8"
        String phanCapDiem;
        String danhHieuAi;
        String chienLuocChinh;
        String mauSacBadge;
        String chiTietHuongDanCapBac;

        boolean coNguyCoDuoi6 = (soBaiDaCham > 0 && diemTrungBinh < 6.0) || (soBaiQuaHan >= 2) || (soBaiDaCham == 0 && soBaiQuaHan > 0);
        boolean thuocDuoi8 = !coNguyCoDuoi6 && ((soBaiDaCham > 0 && diemTrungBinh < 8.0) || tiLeHoanThanh < 60.0);

        if (coNguyCoDuoi6) {
            phanCapDiem = "DUOI_6";
            danhHieuAi = "⚠️ Cảnh Báo Nguy Cơ (< 6.0) • Lộ Trình Cứu Điểm & Khắc Phục Lỗ Hổng Cấp Bách";
            chienLuocChinh = "Ưu tiên tối đa giải quyết các bài tập bị điểm kém (< 6.0) và bài trễ hạn. Chia nhỏ kiến thức nền tảng thành từng bước cơ bản để đảm bảo đủ điều kiện qua môn.";
            mauSacBadge = "rose";
            chiTietHuongDanCapBac = "Kế hoạch Cực kỳ Chi tiết (Cầm tay chỉ việc từng bước):\n"
                    + "• Bước 1: Rà soát lại bài tập điểm thấp/quá hạn, đọc lại lý thuyết chương tương ứng.\n"
                    + "• Bước 2: Sử dụng Trợ lý AI để giải thích nguyên lý và cung cấp khung code tối thiểu.\n"
                    + "• Bước 3: Hoàn thành ít nhất 60% yêu cầu cốt lõi của bài tập để lấy điểm an toàn, sau đó nộp bài ngay.";
        } else if (thuocDuoi8) {
            phanCapDiem = "DUOI_8";
            danhHieuAi = "🎯 Cần Cải Thiện (< 8.0) • Lộ Trình Bứt Phá Điểm 8+ & Tối Ưu Hóa Dự Án";
            chienLuocChinh = "Rà soát các bài tập đạt mức khá (6.0 - 7.9) để phát hiện tiêu chí bị trừ điểm: bổ sung test cases biên, xử lý ngoại lệ và đẩy nhanh tiến độ nộp bài sớm hơn 24h.";
            mauSacBadge = "blue";
            chiTietHuongDanCapBac = "Kế hoạch Nâng cao Chi tiết:\n"
                    + "• Rà soát các nhận xét của giáo viên để khắc phục các lỗi logic lặp lại.\n"
                    + "• Thêm các ca kiểm thử biên (Edge Cases), xử lý ngoại lệ try/catch đầy đủ.\n"
                    + "• Refactor mã nguồn theo chuẩn Clean Code để lấy trọn vẹn điểm phong cách lập trình.";
        } else {
            phanCapDiem = "TREN_8";
            danhHieuAi = "🌟 Xuất Sắc (≥ 8.0) • Lộ Trình Chuyên Sâu & Nghiên Cứu Mở Rộng";
            chienLuocChinh = "Duy trì phong độ học tập xuất sắc, mở rộng các thuật toán tối ưu độ phức tạp O(logN) và đóng gói mã nguồn thành Portfolio đồ án chuyên nghiệp.";
            mauSacBadge = "emerald";
            chiTietHuongDanCapBac = "Kế hoạch Chuyên gia & Bứt phá:\n"
                    + "• Tối ưu hóa cấu trúc dữ liệu và giải thuật để giảm thời gian thực thi.\n"
                    + "• Thiết kế kiến trúc module linh hoạt, áp dụng Design Patterns thực tế.\n"
                    + "• Đóng gói dự án mẫu hoàn chỉnh lên GitHub Portfolio cá nhân.";
        }

        int soGio = (yeuCau != null && yeuCau.getSoGioMoiNgay() != null && yeuCau.getSoGioMoiNgay() > 0) ? yeuCau.getSoGioMoiNgay() : 3;
        String mucTieu = (yeuCau != null && yeuCau.getMucTieu() != null && !yeuCau.getMucTieu().isBlank()) 
                ? yeuCau.getMucTieu() 
                : ("Kế hoạch học tập cá nhân hóa trong ngày - Phân cấp " + phanCapDiem);

        // 3. Thu thập Nhận xét mới nhất của Giáo viên
        String tenBaiCoNhanXet = null;
        for (ChamDiem cd : dsChamDiem) {
            if (cd.getNhanXet() != null && !cd.getNhanXet().isBlank()) {
                nhanXetMoiNhat = cd.getNhanXet();
                if (cd.getBaiNop() != null && cd.getBaiNop().getBaiTap() != null) {
                    tenBaiCoNhanXet = cd.getBaiNop().getBaiTap().getTieuDe();
                }
            }
        }
        if (nhanXetMoiNhat == null || nhanXetMoiNhat.isBlank()) {
            nhanXetMoiNhat = "Cần tối ưu hóa giải thuật, bổ sung kiểm thử các ca biên (Edge cases) và xử lý ngoại lệ đầy đủ trước khi nộp bài.";
        }
        if (tenBaiCoNhanXet == null) {
            tenBaiCoNhanXet = btUuTienNhat != null ? btUuTienNhat.getTieuDe() : "Bài tập thực hành";
        }

        // 4. XÂY DỰNG KHUNG GIỜ HOẠT ĐỘNG CHI TIẾT TRONG NGÀY (Khớp đúng với số giờ học đã chọn)
        List<Map<String, String>> khungGioGoiY = new ArrayList<>();
        if (soGio == 1) {
            khungGioGoiY.add(Map.of(
                    "gio", "19:30 - 20:30 (60 phút)",
                    "tieuDe", "Ca Trọng Tâm: Khắc phục nhận xét của GV & Chạy thử",
                    "chiTiet", "1. Đọc lại nhận xét: \"" + nhanXetMoiNhat + "\" trên bài " + tenBaiCoNhanXet + ".\n2. Mở IDE kiểm tra lại logic và tái cấu trúc đoạn code bị trừ điểm.\n3. Viết bổ sung 3 ca kiểm thử biên (Edge cases) và chạy debug.",
                    "phuongPhap", "Phương pháp Tập trung sâu (Deep Work) 50 phút + 10 phút kiểm tra nộp bài",
                    "dauRa", "File mã nguồn bài " + tenBaiCoNhanXet + " đã sửa lỗi và nộp thành công",
                    "mau", "rose"
            ));
        } else if (soGio == 2) {
            khungGioGoiY.add(Map.of(
                    "gio", "19:00 - 19:55 (55 phút)",
                    "tieuDe", "Ca 1: Mổ xẻ nhận xét của GV & Tái cấu trúc giải thuật",
                    "chiTiet", "1. Đối chiếu lời phê của GV: \"" + nhanXetMoiNhat + "\" với rubric chấm điểm.\n2. Phân tích nguyên nhân lỗi logic hoặc hạn chế thuật toán hiện tại.\n3. Viết lại hàm xử lý chính theo hướng tối ưu độ phức tạp.",
                    "phuongPhap", "Kỹ thuật Feynman: Giải thích lại logic thuật toán cho AI để rà soát sơ hở",
                    "dauRa", "Bản phác thảo logic thuật toán mới và các hàm đã được tái cấu trúc",
                    "mau", "blue"
            ));
            khungGioGoiY.add(Map.of(
                    "gio", "19:55 - 20:10 (15 phút)",
                    "tieuDe", "Nghỉ giải lao Pomodoro",
                    "chiTiet", "Vận động nhẹ, uống nước, cho mắt nghỉ ngơi hoàn toàn, chuẩn bị tinh thần cho phiên kiểm thử.",
                    "phuongPhap", "Nghỉ ngơi chủ động, không lướt mạng xã hội",
                    "dauRa", "Nạp lại 100% năng lượng tinh thần",
                    "mau", "amber"
            ));
            khungGioGoiY.add(Map.of(
                    "gio", "20:10 - 21:05 (55 phút)",
                    "tieuDe", "Ca 2: Viết kiểm thử biên & Hoàn thiện nộp bài",
                    "chiTiet", "1. Viết bộ test cases bao phủ trường hợp biên (mảng rỗng, giá trị cực đại, số âm).\n2. Chạy thử nghiệm tự động và kiểm tra định dạng output.\n3. Đóng gói mã nguồn, viết ghi chú và nộp bài lên hệ thống.",
                    "phuongPhap", "Test-Driven Verification: Kiểm thử toàn diện trước khi commit nộp bài",
                    "dauRa", "Bài nộp hoàn chỉnh đạt 100% tiêu chí chấm điểm của giảng viên",
                    "mau", "emerald"
            ));
        } else if (soGio == 3) {
            khungGioGoiY.add(Map.of(
                    "gio", "14:00 - 14:55 (55 phút)",
                    "tieuDe", "Ca Chiều 1: Phân tích nhận xét của GV & Đọc tài liệu chuẩn",
                    "chiTiet", "1. Xem kỹ nhận xét: \"" + nhanXetMoiNhat + "\" (Bài " + tenBaiCoNhanXet + ").\n2. Tra cứu slide bài giảng và tài liệu chuẩn của môn học.\n3. Lập danh sách các hàm cần sửa đổi.",
                    "phuongPhap", "Đọc chủ động (Active Reading) & Ghi chú các điểm quan trọng",
                    "dauRa", "Danh sách lỗi cần khắc phục và kiến trúc giải pháp mới",
                    "mau", "purple"
            ));
            khungGioGoiY.add(Map.of(
                    "gio", "15:10 - 16:10 (60 phút)",
                    "tieuDe", "Ca Chiều 2: Thực hành sửa code & Tối ưu hóa thuật toán",
                    "chiTiet", "1. Cài đặt giải thuật mới tối ưu hơn.\n2. Xử lý triệt để các ngoại lệ (Exception Handling) và quản lý bộ nhớ.\n3. Định dạng mã nguồn theo chuẩn Clean Code.",
                    "phuongPhap", "Lập trình từng module độc lập (Modular Programming)",
                    "dauRa", "Mã nguồn sạch, xử lý đầy đủ các ngoại lệ runtime",
                    "mau", "blue"
            ));
            khungGioGoiY.add(Map.of(
                    "gio", "19:30 - 20:35 (65 phút)",
                    "tieuDe", "Ca Tối: Kiểm thử chuyên sâu & Hoàn tất nộp bài",
                    "chiTiet", "1. Tạo ít nhất 5 bộ test cases phức tạp để thử thách chương trình.\n2. So sánh kết quả với đáp án mẫu hoặc công cụ chuẩn.\n3. Đóng gói file nộp bài, kiểm tra lại hạn nộp và submit.",
                    "phuongPhap", "Phản biện lỗi (Edge Case Testing) kết hợp hỏi AI rà soát lần cuối",
                    "dauRa", "Bài tập đã nộp thành công với độ tin cậy tuyệt đối",
                    "mau", "emerald"
            ));
        } else {
            // >= 4 giờ
            khungGioGoiY.add(Map.of(
                    "gio", "08:30 - 09:30 (60 phút)",
                    "tieuDe", "Ca Sáng: Ôn tập lý thuyết nền tảng & Khái niệm trọng tâm",
                    "chiTiet", "1. Ôn tập các chủ đề cốt lõi của môn học liên quan đến bài tập " + tenBaiCoNhanXet + ".\n2. Xem lại bài giảng và tài liệu tham khảo.\n3. Tạo bản đồ tư duy tóm tắt kiến thức.",
                    "phuongPhap", "Mind mapping & Tóm tắt kiến thức trọng tâm",
                    "dauRa", "Nắm vững lý thuyết để tự tin bước vào phiên thực hành",
                    "mau", "purple"
            ));
            khungGioGoiY.add(Map.of(
                    "gio", "14:00 - 15:00 (60 phút)",
                    "tieuDe", "Ca Chiều 1: Giải quyết dứt điểm nhận xét của GV",
                    "chiTiet", "1. Phân tích chi tiết lời phê của thầy cô: \"" + nhanXetMoiNhat + "\".\n2. Tái cấu trúc lại thuật toán và sửa các điểm thiếu sót.\n3. Tham vấn Trợ lý AI để tối ưu mã nguồn.",
                    "phuongPhap", "Pair programming cùng Trợ lý AI để rà soát từng dòng mã",
                    "dauRa", "Toàn bộ các điểm trừ giáo viên đã nhắc nhở được khắc phục triệt để",
                    "mau", "rose"
            ));
            khungGioGoiY.add(Map.of(
                    "gio", "15:15 - 16:15 (60 phút)",
                    "tieuDe", "Ca Chiều 2: Mở rộng tính năng & Clean Code",
                    "chiTiet", "1. Thêm tính năng nâng cao hoặc xử lý trường hợp đặc biệt.\n2. Refactor code: đặt tên biến có nghĩa, tách hàm rõ ràng, thêm chú thích.\n3. Kiểm tra độ phức tạp thời gian/bộ nhớ.",
                    "phuongPhap", "Clean Code & Refactoring tiêu chuẩn công nghiệp",
                    "dauRa", "Mã nguồn đạt chuẩn chất lượng cao, dễ đọc, dễ bảo trì",
                    "mau", "blue"
            ));
            khungGioGoiY.add(Map.of(
                    "gio", "19:30 - 20:30 (60 phút)",
                    "tieuDe", "Ca Tối: Kiểm thử toàn diện, đóng gói & Nộp bài",
                    "chiTiet", "1. Chạy toàn bộ bộ test cases kiểm thử biên.\n2. Viết tài liệu báo cáo/README ngắn gọn cho bài tập.\n3. Nộp bài lên hệ thống và kiểm tra lại trạng thái bài nộp.",
                    "phuongPhap", "Automated Testing & Final Verification",
                    "dauRa", "Bài tập hoàn thành 100%, nộp thành công lên hệ thống",
                    "mau", "emerald"
            ));
        }

        // 5. Xây dựng Prompt gửi Gemini AI (Tập trung 100% vào hoạt động trong ngày, KHÔNG tuần)
        String promptHeThong = "Bạn là Trợ lý AI Cố vấn Học tập Cá nhân hóa tại AI Classroom.\n"
                + "YÊU CẦU BẮT BUỘC:\n"
                + "1. CHỈ LẬP KẾ HOẠCH HOẠT ĐỘNG CHI TIẾT TRONG NGÀY HÔM NAY. TUYỆT ĐỐI KHÔNG LẬP LỊCH THEO TUẦN, KHÔNG ĐƯA THỨ TRONG TUẦN (không Thứ 2, Thứ 3, Thứ 4, Thứ 5, Thứ 6, Thứ 7, Chủ Nhật), KHÔNG DÙNG TỪ 'TRONG TUẦN'.\n"
                + "2. Tổng thời lượng hoạt động đúng bằng " + soGio + " GIỜ mà sinh viên đã chọn hôm nay.\n"
                + "3. Mọi hoạt động trong ngày phải CỰC KỲ CHI TIẾT theo từng mốc giờ (Sáng/Chiều/Tối), gồm: Mốc giờ - Tên hoạt động - Checklist các bước việc cần làm cụ thể - Phương pháp thực hiện - Kết quả đầu ra.\n"
                + "4. TẬP TRUNG GIẢI QUYẾT TRIỆT ĐỂ NHẬN XÉT CỦA GIÁO VIÊN: \"" + nhanXetMoiNhat + "\" trên bài: " + tenBaiCoNhanXet + ".";

        StringBuilder userPrompt = new StringBuilder();
        userPrompt.append("Hồ sơ học tập của sinh viên hôm nay:\n");
        userPrompt.append("- Sinh viên: ").append(nd.getHoTen()).append("\n");
        userPrompt.append("- Điểm TB hiện tại: ").append(diemTrungBinh > 0 ? (diemTrungBinh + " / 10.0") : "Chưa có điểm").append("\n");
        userPrompt.append("- Thời lượng học hôm nay đã chọn: ").append(soGio).append(" GIỜ\n");
        userPrompt.append("- Nhận xét của giáo viên cần khắc phục ngay: \"").append(nhanXetMoiNhat).append("\" (Bài nộp: ").append(tenBaiCoNhanXet).append(")\n");
        userPrompt.append("- Mục tiêu cá nhân: ").append(mucTieu).append("\n\n");
        userPrompt.append("Hãy trình bày BẢN KẾ HOẠCH HOẠT ĐỘNG CHI TIẾT TRONG NGÀY HÔM NAY bằng định dạng Markdown đẹp mắt:\n");
        userPrompt.append("1. **Trọng tâm hoạt động hôm nay** (Nêu bật nhận xét của giáo viên và mục tiêu khắc phục).\n");
        userPrompt.append("2. **Lịch trình hoạt động chi tiết từng mốc giờ trong ngày** (Tổng đúng ").append(soGio).append(" tiếng, từng ca có checklist hành động cụ thể).\n");
        userPrompt.append("3. **Các bước kỹ thuật sửa lỗi theo nhận xét của giáo viên**.\n");
        userPrompt.append("4. **Tiêu chí nghiệm thu & nộp bài cuối ngày**.\n");
        userPrompt.append("LƯU Ý: Hoàn toàn không nhắc đến tuần hay các thứ trong tuần.");

        String geminiRes = geminiDichVu.goiGemini(promptHeThong, userPrompt.toString());
        AiPhanHoi phanHoi;

        List<String> danhSachGoiY = new ArrayList<>();
        danhSachGoiY.add("Tập trung khắc phục nhận xét của giáo viên: " + nhanXetMoiNhat);
        danhSachGoiY.add("Bổ sung các ca kiểm thử biên (Edge cases) cho bài " + tenBaiCoNhanXet);
        danhSachGoiY.add("Chia thời gian học đúng " + soGio + " giờ thành các phiên Pomodoro tập trung");
        danhSachGoiY.add("Nộp bài sớm hơn hạn chót ít nhất 12 giờ để đảm bảo an toàn hệ thống");

        Map<String, Object> duLieuBoSung = new HashMap<>();
        duLieuBoSung.put("diemTrungBinh", diemTrungBinh);
        duLieuBoSung.put("tiLeHoanThanh", tiLeHoanThanh);
        duLieuBoSung.put("soBaiDaNop", soBaiDaNop);
        duLieuBoSung.put("tongSoBaiTap", tongSoBaiTap);
        duLieuBoSung.put("soBaiChuaNop", soBaiChuaNop);
        duLieuBoSung.put("soBaiQuaHan", soBaiQuaHan);
        duLieuBoSung.put("soBaiSapDenHan", soBaiSapDenHan);
        duLieuBoSung.put("phanCapDiem", phanCapDiem);
        duLieuBoSung.put("danhHieuAi", danhHieuAi);
        duLieuBoSung.put("chienLuocChinh", chienLuocChinh);
        duLieuBoSung.put("mauSacBadge", mauSacBadge);
        duLieuBoSung.put("chiTietHuongDanCapBac", chiTietHuongDanCapBac);
        duLieuBoSung.put("dsBaiYeu", dsBaiYeu);
        duLieuBoSung.put("dsBaiCanCaiThien", dsBaiCanCaiThien);
        duLieuBoSung.put("khungGioGoiY", khungGioGoiY);
        duLieuBoSung.put("soGioMoiNgay", soGio);
        duLieuBoSung.put("mucTieu", mucTieu);
        duLieuBoSung.put("nhanXetMoiNhat", nhanXetMoiNhat);
        duLieuBoSung.put("tenBaiCoNhanXet", tenBaiCoNhanXet);

        if (geminiRes != null && !geminiRes.isBlank()) {
            phanHoi = AiPhanHoi.builder()
                    .chucNang("TAO_KE_HOACH")
                    .tieuDe(String.format("Kế hoạch hoạt động AI trong ngày (%d giờ) • %s", soGio, danhHieuAi))
                    .noiDung(geminiRes)
                    .danhSachGoiY(danhSachGoiY)
                    .duLieuBoSung(duLieuBoSung)
                    .build();
        } else {
            // Fallback Engine chi tiết hoạt động trong ngày bám sát giờ học chọn và nhận xét của giáo viên
            StringBuilder sb = new StringBuilder();
            sb.append("### 🎯 Kế Hoạch Hoạt Động AI Chi Tiết Trong Ngày Hôm Nay (Thời lượng: ").append(soGio).append(" giờ)\n\n");
            sb.append("> ⏱️ **Thời lượng đăng ký**: `").append(soGio).append(" giờ tập trung` | **ĐTB**: `").append(diemTrungBinh > 0 ? (diemTrungBinh + "/10.0") : "Chưa có điểm").append("` | **Tiến độ**: `").append(tiLeHoanThanh).append("%`\n");
            sb.append("> 👨‍🏫 **Nhận xét từ Giáo viên cần khắc phục**: \"*").append(nhanXetMoiNhat).append("*\" (Bài: `").append(tenBaiCoNhanXet).append("`)\n");
            sb.append("> 🎯 **Mục tiêu trong ngày**: ").append(mucTieu).append("\n\n");

            sb.append("#### 💡 Chiến Lược Hành Động Hôm Nay:\n");
            sb.append(chienLuocChinh).append("\n\n");

            sb.append("#### ⏰ Danh Sách Hoạt Động Chi Tiết Từng Khung Giờ Hôm Nay (Tổng ").append(soGio).append(" Tiếng):\n");
            for (Map<String, String> ca : khungGioGoiY) {
                sb.append("##### 📌 **").append(ca.get("gio")).append("** — ").append(ca.get("tieuDe")).append("\n");
                sb.append("- **Nhiệm vụ cụ thể (Checklist)**:\n");
                String[] tasks = ca.get("chiTiet").split("\n");
                for (String t : tasks) {
                    sb.append("  - [ ] ").append(t.replaceAll("^[0-9]+\\.\\s*", "")).append("\n");
                }
                sb.append("- **Phương pháp AI đề xuất**: ").append(ca.get("phuongPhap")).append("\n");
                if (ca.containsKey("dauRa")) {
                    sb.append("- **Kết quả đầu ra dự kiến**: `").append(ca.get("dauRa")).append("`\n");
                }
                sb.append("\n");
            }

            sb.append("#### 🛠️ Hướng Dẫn Sửa Lỗi Theo Nhận Xét Giáo Viên Hôm Nay:\n");
            sb.append("- **Vấn đề giáo viên chỉ ra**: \"*").append(nhanXetMoiNhat).append("*\".\n");
            sb.append("- **Giải pháp cụ thể**: Dành toàn bộ thời gian ca học trọng tâm để rà soát lại giải thuật, bổ sung các ca kiểm thử biên (Edge cases: dữ liệu rỗng, số âm, kích thước mảng tối đa) và cấu trúc lại mã nguồn theo chuẩn Clean Code.\n");
            sb.append("- **Kiểm tra trước khi nộp**: Nhờ Trợ lý AI phản biện lại mã nguồn và nộp bài trước hạn chót ít nhất 12 giờ.\n");

            phanHoi = AiPhanHoi.builder()
                    .chucNang("TAO_KE_HOACH")
                    .tieuDe(String.format("Kế hoạch học tập AI trong ngày (%d giờ) • %s", soGio, danhHieuAi))
                    .noiDung(sb.toString())
                    .danhSachGoiY(danhSachGoiY)
                    .duLieuBoSung(duLieuBoSung)
                    .build();
        }

        dichVuLichSuAi.luuLichSu(nd, "TAO_KE_HOACH", "Kế hoạch AI (ĐTB: " + diemTrungBinh + ", Tiến độ: " + tiLeHoanThanh + "%)", phanHoi.getNoiDung());
        return phanHoi;
    }

    public AiPhanHoi phanTichLop(AiPhanTichLopYeuCau yeuCau) {
        NguoiDung nd = tienIchNguoiDung.layNguoiDungHienTai();
        LopHoc lh = lopHocRepository.findById(yeuCau.getLopHocId())
                .orElseThrow(() -> new NgoaiLeKhongTimThay("Không tìm thấy lớp học"));

        if (nd.getVaiTro() != VaiTro.ADMIN && !lh.getGiaoVien().getId().equals(nd.getId())) {
            throw new NgoaiLeKhongCoQuyen("Bạn không có quyền phân tích lớp học này");
        }

        List<ThanhVienLop> tvList = thanhVienLopRepository.findByLopHoc(lh);
        List<BaiTap> btList = baiTapRepository.findByLopHocOrderByHanNopAsc(lh);
        List<TienDo> tdList = tienDoRepository.findByLopHoc(lh);

        int soSv = tvList.size();
        int soBt = btList.size();
        double tongDtb = 0.0;
        int svCoDiem = 0;
        double tongPhanTramNop = 0.0;

        List<Map<String, Object>> svCanLuuY = new ArrayList<>();

        for (TienDo td : tdList) {
            tongPhanTramNop += td.getPhanTramHoanThanh();
            if (td.getSoBaiDaCham() > 0) {
                tongDtb += td.getDiemTrungBinh();
                svCoDiem++;
            }
            if (td.getPhanTramHoanThanh() < 50.0 || (td.getSoBaiDaCham() > 0 && td.getDiemTrungBinh() < 5.0)) {
                svCanLuuY.add(Map.of(
                        "hoTen", td.getSinhVien().getHoTen(),
                        "email", td.getSinhVien().getEmail(),
                        "phanTramNop", td.getPhanTramHoanThanh(),
                        "diemTrungBinh", td.getDiemTrungBinh()
                ));
            }
        }

        double dtbLop = svCoDiem > 0 ? (tongDtb / svCoDiem) : 0.0;
        double ptNopLop = soSv > 0 ? (tongPhanTramNop / soSv) : 0.0;
        dtbLop = Math.round(dtbLop * 10.0) / 10.0;
        ptNopLop = Math.round(ptNopLop * 10.0) / 10.0;

        // 1. Gọi Google Gemini AI thật
        String promptHeThong = "Bạn là Chuyên gia AI Phân Tích Dữ Liệu Giáo Dục. "
                + "Hãy đánh giá kết quả học tập của lớp học, nhóm sinh viên cần hỗ trợ và đề xuất các giải pháp sư phạm cải thiện chất lượng giảng dạy.";

        String userPrompt = String.format("Tên lớp: %s\nSĩ số: %d\nSố bài tập: %d\nĐiểm trung bình toàn lớp: %.1f/10\nTỉ lệ nộp bài trung bình: %.1f%%\nSố sinh viên cần lưu ý: %d",
                lh.getTenLop(), soSv, soBt, dtbLop, ptNopLop, svCanLuuY.size());

        String geminiRes = geminiDichVu.goiGemini(promptHeThong, userPrompt);
        AiPhanHoi phanHoi;

        if (geminiRes != null && !geminiRes.isBlank()) {
            List<String> goiY = List.of(
                    "Gửi thông báo nhắc nhở cá nhân hóa tới nhóm sinh viên cần hỗ trợ",
                    "Tổ chức buổi hỏi đáp ngắn về các bài tập có tỉ lệ làm bài thấp",
                    "Khen thưởng các sinh viên có tiến bộ vượt bậc"
            );

            phanHoi = AiPhanHoi.builder()
                    .chucNang("PHAN_TICH_LOP")
                    .tieuDe("Báo cáo phân tích chất lượng lớp: " + lh.getTenLop())
                    .noiDung(geminiRes)
                    .danhSachGoiY(goiY)
                    .duLieuBoSung(Map.of("lopHocId", lh.getId(), "tenLop", lh.getTenLop()))
                    .build();
        } else {
            // Fallback Engine
            StringBuilder sb = new StringBuilder();
            sb.append("### 📊 Báo Cáo Phân Tích Lớp Học: **").append(lh.getTenLop()).append("**\n\n");
            sb.append("#### 📈 1. Tổng Quan Chỉ Số\n");
            sb.append("- **Sĩ số sinh viên**: ").append(soSv).append(" học viên\n");
            sb.append("- **Tổng số bài tập đã giao**: ").append(soBt).append(" bài\n");
            sb.append("- **Tỉ lệ nộp bài trung bình toàn lớp**: `").append(ptNopLop).append("%`\n");
            sb.append("- **Điểm số trung bình toàn lớp**: `").append(dtbLop).append(" / 10`\n\n");

            List<String> goiY = List.of(
                    "Gửi email/thông báo nhắc nhở cá nhân hoá tới nhóm sinh viên cần hỗ trợ",
                    "Xem lại độ khó của bài tập gần nhất nếu tỉ lệ nộp bài giảm đột biến",
                    "Khen thưởng các bạn sinh viên luôn nộp bài sớm và đạt điểm cao"
            );

            phanHoi = AiPhanHoi.builder()
                    .chucNang("PHAN_TICH_LOP")
                    .tieuDe("Báo cáo phân tích chất lượng lớp: " + lh.getTenLop())
                    .noiDung(sb.toString())
                    .danhSachGoiY(goiY)
                    .duLieuBoSung(Map.of("lopHocId", lh.getId(), "tenLop", lh.getTenLop()))
                    .build();
        }

        dichVuLichSuAi.luuLichSu(nd, "PHAN_TICH_LOP", "Phân tích lớp: " + lh.getTenLop(), phanHoi.getNoiDung());
        return phanHoi;
    }

    public Map<String, String> chatAi(AiChatYeuCau yeuCau) {
        NguoiDung nd = tienIchNguoiDung.layNguoiDungHienTai();
        String hoSoNangLuc = xayDungHoSoNangLucCaNhan(nd);
        String promptHeThong = "Bạn là Trợ lý AI Sư phạm Khoa Công nghệ Thông tin trực tuyến 24/7 của AI Classroom. "
                + "Bạn chuyên giải đáp thắc mắc về lập trình (Java, Spring Boot, React, JavaScript, C++, Python), giải thuật (Dijkstra, A*, Dynamic Programming, Đồ thị), cấu trúc dữ liệu, kiến trúc CSDL và phương pháp tự học một cách ân cần, súc tích, chuẩn xác và dễ hiểu.\n"
                + "NGUYÊN TẮC CÁ NHÂN HÓA: Dựa vào HỒ SƠ NĂNG LỰC CÁ NHÂN của sinh viên bên dưới để điều chỉnh độ sâu giải thích, tốc độ dẫn dắt (theo phương pháp gợi mở Socratic) và nhắc nhở đúng điểm yếu/lỗi sai gần đây của sinh viên này; KHÔNG trả lời rập khuôn giống nhau cho mọi sinh viên.";

        StringBuilder userPrompt = new StringBuilder();
        if (!hoSoNangLuc.isBlank()) {
            userPrompt.append(hoSoNangLuc).append("\n");
        }
        if (yeuCau.getNguCanh() != null && !yeuCau.getNguCanh().isBlank()) {
            userPrompt.append("Ngữ cảnh màn hình hiện tại: ").append(yeuCau.getNguCanh()).append("\n");
        }
        userPrompt.append("Câu hỏi của sinh viên (").append(nd.getHoTen()).append("): ").append(yeuCau.getTinNhan());

        String geminiRes = geminiDichVu.goiGemini(promptHeThong, userPrompt.toString());
        if (geminiRes == null || geminiRes.isBlank()) {
            geminiRes = xuLyHoiThoaiThongMinh(yeuCau.getTinNhan(), nd, yeuCau.getNguCanh());
        }

        dichVuLichSuAi.luuLichSu(nd, "CHAT_AI", yeuCau.getTinNhan(), geminiRes);
        return Map.of("traLoi", geminiRes);
    }

    private String xuLyHoiThoaiThongMinh(String tinNhan, NguoiDung nd, String nguCanh) {
        String tenSv = (nd != null && nd.getHoTen() != null && !nd.getHoTen().isBlank()) ? nd.getHoTen() : "bạn";
        String raw = (tinNhan != null) ? tinNhan.trim() : "";
        String q = raw.toLowerCase();

        // 1. Hỏi về giờ giấc, ngày tháng, thời gian
        if (q.contains("mấy giờ") || q.contains("may gio") || q.contains("mấy h") || q.contains("may h") 
                || q.contains("thời gian") || q.contains("thoi gian") || q.contains("ngày mấy") || q.contains("ngay may")
                || q.contains("hôm nay") || q.contains("hom nay") || q.contains("thứ mấy") || q.contains("thu may")
                || q.contains("bây giờ") || q.contains("bay gio")) {
            LocalDateTime now = LocalDateTime.now();
            String timeStr = now.format(DateTimeFormatter.ofPattern("HH:mm:ss"));
            String dateStr = now.format(DateTimeFormatter.ofPattern("dd/MM/yyyy"));
            String thuStr = switch (now.getDayOfWeek().getValue()) {
                case 1 -> "Thứ Hai";
                case 2 -> "Thứ Ba";
                case 3 -> "Thứ Tư";
                case 4 -> "Thứ Năm";
                case 5 -> "Thứ Sáu";
                case 6 -> "Thứ Bảy";
                case 7 -> "Chủ Nhật";
                default -> "Hôm nay";
            };
            return String.format(
                "⏰ Bây giờ là **%s** (%s, ngày **%s** - Múi giờ Việt Nam GMT+7).\n\n"
                + "Chúc bạn **%s** có một buổi học tập và nghiên cứu thật hiệu quả! Bạn đang cần giải đáp câu hỏi nào về bài tập, lập trình hay giải thuật không?",
                timeStr, thuStr, dateStr, tenSv
            );
        }

        // 2. Chào hỏi thân thiện
        if (q.equals("chào") || q.equals("chao") || q.equals("hello") || q.equals("hi") || q.equals("hey")
                || q.startsWith("chào bạn") || q.startsWith("xin chào") || q.startsWith("xin chao") 
                || q.startsWith("chào thầy") || q.startsWith("chào cô") || q.equals("alo")) {
            return String.format(
                "Chào bạn **%s**! 👋 Rất vui được gặp bạn.\n\n"
                + "Mình là **Trợ lý AI Sư phạm Khoa CNTT** (hệ thống AI Classroom) trực tuyến 24/7.\n"
                + "Bạn đang gặp vướng mắc ở phần bài tập nào (thuật toán Dijkstra, Spring Boot, React, CSDL SQL...) hay cần gợi ý phương pháp giải quyết vấn đề gì không?",
                tenSv
            );
        }

        // 3. Hỏi về danh tính, vai trò của trợ lý AI
        if (q.contains("bạn là ai") || q.contains("ban la ai") || q.contains("bạn tên gì") || q.contains("ban ten gi")
                || q.contains("ai tạo ra") || q.contains("ai tao ra") || q.contains("giới thiệu") || q.contains("gioi thieu")
                || q.contains("bạn làm được gì") || q.contains("ban lam duoc gi") || q.contains("chức năng") || q.contains("tro ly ai")) {
            return "🤖 Chào bạn! Mình là **Trợ lý AI Sư phạm Khoa Công nghệ Thông tin** thuộc nền tảng **AI Classroom**.\n\n"
                + "🎯 **Các nhiệm vụ chính mình có thể hỗ trợ bạn 24/7:**\n"
                + "1. 🧭 **Định hướng giải bài tập:** Phân tích yêu cầu đề bài, gợi ý phương pháp tư duy và cấu trúc giải pháp (theo chuẩn sư phạm, không giải hộ).\n"
                + "2. 💡 **Giải thích thuật toán & CTDL:** Dijkstra, A*, Quy hoạch động, Đồ thị, Hàng đợi ưu tiên Min-Heap, Cây nhị phân...\n"
                + "3. 🛠️ **Debug & Công nghệ:** Java Spring Boot, Spring Security JWT, React, Tailwind CSS, RESTful API, MySQL...\n"
                + "4. 📅 **Lập kế hoạch học tập:** Phân bổ thời gian theo phương pháp Pomodoro và nhắc nhở thời hạn nộp bài.\n\n"
                + "Bạn có câu hỏi hoặc đoạn code nào cần cùng mình thảo luận không?";
        }

        // 4. Hỏi về thông tin của chính sinh viên
        if (q.contains("tôi là ai") || q.contains("toi la ai") || q.contains("tôi tên gì") || q.contains("toi ten gi")
                || q.contains("thông tin của tôi") || q.contains("thong tin cua toi") || q.contains("tài khoản của tôi")) {
            String email = (nd != null && nd.getEmail() != null) ? nd.getEmail() : "N/A";
            String vaiTro = (nd != null && nd.getVaiTro() != null) ? nd.getVaiTro().name() : "SINH_VIEN";
            Long id = (nd != null) ? nd.getId() : 0L;
            return String.format(
                "📋 **Thông tin tài khoản hiện tại của bạn:**\n"
                + "- **Họ và tên:** %s\n"
                + "- **Email:** %s\n"
                + "- **Vai trò:** %s\n"
                + "- **Mã tài khoản (ID):** #%d\n\n"
                + "Bạn có thể kiểm tra danh sách bài tập cần nộp hoặc vào tab *Kế hoạch học tập* để theo dõi tiến độ nhé!",
                tenSv, email, vaiTro, id
            );
        }

        // 5. Thuật toán Dijkstra, A*, Đồ thị
        if (q.contains("dijkstra") || q.contains("a*") || q.contains("a star") || q.contains("ngắn nhất") 
                || q.contains("ngan nhat") || q.contains("đồ thị") || q.contains("do thi") || q.contains("graph")) {
            return "### 🧭 Phương pháp tiếp cận Thuật toán Dijkstra & Tìm đường đi ngắn nhất\n\n"
                + "**1. Bản chất thuật toán:**\n"
                + "- Tìm đường đi ngắn nhất từ một đỉnh nguồn đến tất cả các đỉnh còn lại trong đồ thị có trọng số **không âm** ($w(u, v) \\ge 0$).\n"
                + "- Hoạt động theo chiến lược **Tham lam (Greedy)**: Liên tục chọn đỉnh chưa thăm có khoảng cách tạm thời nhỏ nhất để tối ưu hóa (Relaxation) các đỉnh lân cận.\n\n"
                + "**2. Cấu trúc dữ liệu tối ưu:**\n"
                + "- Sử dụng **Hàng đợi ưu tiên (PriorityQueue / Min-Heap)** thay vì mảng thông thường để giảm độ phức tạp từ $O(V^2)$ xuống $O((V + E) \\log V)$.\n"
                + "- Mảng `dist[]` khởi tạo giá trị vô cùng ($\\infty$), ngoại trừ `dist[start] = 0`.\n"
                + "- Mảng `parent[]` lưu đỉnh đi trước để truy vết lại toàn bộ lộ trình đi.\n\n"
                + "**3. Các ca kiểm thử biên (Edge Cases) cần rà soát:**\n"
                + "- Đồ thị không liên thông (đỉnh đích không thể tới được: trả về -1 hoặc $\\infty$).\n"
                + "- Đỉnh xuất phát trùng đỉnh đích (khoảng cách = 0).\n"
                + "- Trọng số âm: Dijkstra **không** xử lý được trọng số âm (phải dùng Bellman-Ford).\n\n"
                + "Bạn muốn mình hướng dẫn cụ thể cách cài đặt bằng Java hay phân tích bài tập của bạn?";
        }

        // 6. Spring Security & JWT
        if (q.contains("spring security") || q.contains("jwt") || q.contains("token") || q.contains("xác thực") 
                || q.contains("xac thuc") || q.contains("phân quyền") || q.contains("phan quyen")) {
            return "### 🔐 Kiến trúc Xác thực Spring Security 6 & JWT\n\n"
                + "**1. Luồng xử lý chuẩn (Authentication Flow):**\n"
                + "1. **Đăng nhập:** Client gửi thông tin tài khoản qua POST `/api/auth/dang-nhap`.\n"
                + "2. **Xác thực:** `AuthenticationManager` kiểm tra mật khẩu đã băm bằng `BCryptPasswordEncoder`.\n"
                + "3. **Ký phát Token:** `JwtUtils` tạo JWT Token chứa claims (`username`, `role`) với chữ ký số HMAC-SHA256 bí mật.\n"
                + "4. **Ủy quyền:** Client lưu token và đính kèm vào Header `Authorization: Bearer <token>` ở mỗi request sau đó.\n\n"
                + "**2. Bộ lọc bảo mật (Security Filter Chain):**\n"
                + "- Tạo `JwtAuthenticationFilter` kế thừa `OncePerRequestFilter` để chặn các request, trích xuất token và nạp `UserDetails` vào `SecurityContextHolder`.\n"
                + "- Cấu hình phân quyền RBAC: `.requestMatchers(\"/api/admin/**\").hasRole(\"ADMIN\")`, `.requestMatchers(\"/api/sinh-vien/**\").hasRole(\"SINH_VIEN\")`.\n"
                + "- Đặt chế độ phiên làm việc `SessionCreationPolicy.STATELESS` vì RESTful API không sử dụng HttpSession.\n\n"
                + "Bạn cần mình hỗ trợ cấu hình lớp SecurityConfig hay phương thức giải mã JWT?";
        }

        // 7. React, State, Hook, Frontend
        if (q.contains("react") || q.contains("hook") || q.contains("useeffect") || q.contains("usestate") 
                || q.contains("zustand") || q.contains("tailwind") || q.contains("frontend")) {
            return "### ⚛️ Hướng dẫn Phát triển Frontend với React & Tailwind CSS\n\n"
                + "**1. Quản lý trạng thái và Vòng đời component:**\n"
                + "- `useState`: Lưu trữ trạng thái giao diện nội bộ. Nhớ không gán trực tiếp mà dùng hàm setter.\n"
                + "- `useEffect`: Thực thi các side-effects như fetch API. Luôn chú ý mảng phụ thuộc `[]` để tránh gọi lặp vô tận (infinite re-render).\n"
                + "- Tách logic gọi API vào thư mục `dich_vu/` riêng biệt để code giao diện luôn gọn gàng.\n\n"
                + "**2. Thiết kế giao diện với Tailwind CSS:**\n"
                + "- Áp dụng tư duy Mobile-First: Định nghĩa style mặc định cho màn hình nhỏ, sau đó mở rộng bằng tiền tố `md:`, `lg:`.\n"
                + "- Sử dụng hệ thống màu sắc thống nhất (Slate, Indigo, Emerald) để tạo cảm giác chuyên nghiệp, hiện đại.\n\n"
                + "Bạn đang gặp lỗi ở component nào hay cần hỗ trợ kết nối API với Backend?";
        }

        // 8. CSDL, SQL, MySQL, Spring Data JPA
        if (q.contains("database") || q.contains("csdl") || q.contains("sql") || q.contains("mysql") 
                || q.contains("jpa") || q.contains("hibernate") || q.contains("entity") || q.contains("khóa ngoại")) {
            return "### 🗄️ Thiết kế Cơ sở Dữ liệu & Spring Data JPA\n\n"
                + "**1. Quy chuẩn thiết kế quan hệ Entity:**\n"
                + "- `@ManyToOne` và `@OneToMany`: Định nghĩa quan hệ giữa Lớp học, Bài tập và Bài nộp.\n"
                + "- Khuyến nghị dùng `FetchType.LAZY` cho các mối quan hệ tập hợp (Collections) để tránh lỗi N+1 Query làm chậm hệ thống.\n"
                + "- Luôn đặt `@JoinColumn(name = \"...\")` trên Entity sở hữu khóa ngoại.\n\n"
                + "**2. Tối ưu hóa truy vấn CSDL:**\n"
                + "- Tạo index trên các cột tìm kiếm thường xuyên như `ma_lop`, `email`, `ngay_tao`.\n"
                + "- Sử dụng DTO Projection hoặc custom `@Query` JPQL khi chỉ cần hiển thị dữ liệu bảng tóm tắt.\n\n"
                + "Bạn cần mình rà soát bảng CSDL nào hay muốn viết câu lệnh truy vấn SQL cụ thể?";
        }

        // 9. Kiểm thử, Clean code, Debug lỗi
        if (q.contains("clean code") || q.contains("edge case") || q.contains("test case") || q.contains("kiểm thử") 
                || q.contains("kiem thu") || q.contains("debug") || q.contains("lỗi") || q.contains("loi") || q.contains("exception")) {
            return "### 🧪 Phương pháp Debug Code & Kiểm thử các ca biên (Edge Cases)\n\n"
                + "**1. Các ca kiểm thử biên quan trọng:**\n"
                + "- **Giá trị rỗng / Null:** Dữ liệu vào là chuỗi rỗng `\"\"`, mảng rỗng `[]`, hoặc giá trị `null`.\n"
                + "- **Kích thước giới hạn:** Mảng chỉ có 1 phần tử hoặc số lượng phần tử cực lớn gây tràn bộ nhớ/quá thời gian.\n"
                + "- **Miền giá trị đặc biệt:** Số 0, số âm, số nguyên lớn vượt ngưỡng 32-bit (cần dùng `long`).\n\n"
                + "**2. Quy trình xử lý lỗi (Debugging Workflow):**\n"
                + "1. Đọc kỹ dòng thông báo lỗi (Stack Trace) để xác định file và dòng lệnh phát sinh ngoại lệ.\n"
                + "2. Đặt breakpoint hoặc ghi log kiểm tra giá trị của các biến ngay trước điểm gặp lỗi.\n"
                + "3. Bao bọc khối mã nhạy cảm bằng `try-catch` và trả về thông báo lỗi rõ ràng cho người dùng.\n\n"
                + "Hãy dán đoạn thông báo lỗi hoặc đoạn code bạn đang gặp vấn đề vào đây nhé!";
        }

        // 10. Mặc định: Phân tích thông minh theo câu hỏi của người dùng
        return String.format(
            "Chào bạn **%s**! 👋\n\n"
            + "Mình đã tiếp nhận câu hỏi của bạn: *\"%s\"*.\n\n"
            + "Dưới đây là định hướng tiếp cận chuyên sâu theo chuẩn sư phạm:\n"
            + "1. **Phân tích bản chất:** Bạn hãy xác định rõ mục tiêu cuối cùng cần đạt được, các điều kiện tiên quyết và dữ liệu đầu vào có sẵn.\n"
            + "2. **Chia nhỏ logic & Phương pháp thực hiện:** Chia nhỏ vấn đề thành các bước tuần tự. Với bài tập lập trình, hãy thử phác thảo sơ đồ thuật toán hoặc viết mã giả (pseudocode) trước khi hiện thực hóa trên IDE.\n"
            + "3. **Kiểm tra & Hoàn thiện:** Chạy thử với ít nhất 3 ca kiểm thử (dữ liệu bình thường, dữ liệu tối thiểu và dữ liệu biên) để đảm bảo độ tin cậy.\n\n"
            + "💡 Bạn có thể nêu rõ hơn đoạn code cụ thể hoặc phần nào đang báo lỗi để mình hướng dẫn chi tiết từng dòng nhé!",
            tenSv, raw
        );
    }

    public Map<String, Object> soanBaiTap(AiSoanBaiTapYeuCau yeuCau) {
        NguoiDung nd = tienIchNguoiDung.layNguoiDungHienTai();
        String chuDe = (yeuCau != null && yeuCau.getChuDe() != null && !yeuCau.getChuDe().isBlank()) ? yeuCau.getChuDe() : "Lập trình ứng dụng Web & CSDL";
        String doKho = (yeuCau != null && yeuCau.getDoKho() != null && !yeuCau.getDoKho().isBlank()) ? yeuCau.getDoKho() : "TRUNG_BINH";
        String boSung = (yeuCau != null && yeuCau.getYeuCauBoSung() != null) ? yeuCau.getYeuCauBoSung() : "";

        String promptHeThong = "Bạn là Trợ lý AI Chuyên gia Soạn thảo Giáo trình & Bài tập Đại học Khoa CNTT. "
                + "Nhiệm vụ của bạn là tạo ra một đề bài tập thực hành hoàn chỉnh, chuyên nghiệp, có cấu trúc rõ ràng bằng Markdown.";

        String promptNguoiDung = String.format(
                "Hãy biên soạn 1 đề bài tập học phần CNTT với các thông tin sau:\n"
                + "- Môn học/Lớp: %s\n"
                + "- Chủ đề bài tập: %s\n"
                + "- Mức độ khó: %s\n"
                + "- Yêu cầu bổ sung của giảng viên: %s\n\n"
                + "Cấu trúc đề bài yêu cầu:\n"
                + "1. Tiêu đề bài tập ngắn gọn, chuẩn học thuật.\n"
                + "2. Mục tiêu học tập (Learning Objectives).\n"
                + "3. Yêu cầu chi tiết (Yêu cầu chức năng, ràng buộc kỹ thuật).\n"
                + "4. Dữ liệu mẫu / Test case kiểm thử.\n"
                + "5. Tiêu chí chấm điểm và thang điểm (Rubric - Tổng điểm 10).\n"
                + "6. Hướng dẫn nộp bài (định dạng file, git link, deadline gợi ý 5-7 ngày).\n\n"
                + "Hãy trả về định dạng Markdown đầy đủ.",
                (yeuCau != null && yeuCau.getTenMonHoc() != null) ? yeuCau.getTenMonHoc() : "Công nghệ Thông tin",
                chuDe, doKho, boSung
        );

        String ketQua = null;
        try {
            ketQua = geminiDichVu.goiGemini(promptHeThong, promptNguoiDung);
        } catch (Exception e) {
            log.warn("Lỗi khi gọi Gemini soạn bài: {}", e.getMessage());
        }

        if (ketQua == null || ketQua.isBlank()) {
            ketQua = String.format("### Đề bài: Xây dựng và thực hành về %s\n\n#### 1. Mục tiêu học tập\n- Nắm vững kiến thức nền tảng và phương pháp triển khai thực tế về %s.\n- Rèn luyện kỹ năng phân tích bài toán, tối ưu hiệu năng và xử lý ngoại lệ.\n\n#### 2. Yêu cầu chi tiết\n- Triển khai đầy đủ các cấu trúc dữ liệu / thuật toán / API theo đúng yêu cầu đề bài.\n- Viết mã nguồn sạch (Clean Code), có chú thích rõ ràng ở các hàm logic quan trọng.\n- Kiểm thử đầy đủ với ít nhất 3 bộ test case mẫu.\n\n#### 3. Tiêu chí chấm điểm (Thang điểm 10)\n- **Hoàn thành chức năng cốt lõi**: 6.0 điểm\n- **Xử lý lỗi & Tối ưu hóa**: 2.0 điểm\n- **Clean code & Test cases**: 2.0 điểm\n\n#### 4. Hướng dẫn nộp bài\n- Sinh viên nộp mã nguồn (.zip, .pdf hoặc link GitHub) trước thời hạn quy định.", chuDe, chuDe);
        }

        // Tách tiêu đề từ dòng đầu nếu có
        String tieuDeGoiY = "Bài tập: " + chuDe;
        if (ketQua.contains("# ")) {
            String[] lines = ketQua.split("\n");
            for (String l : lines) {
                if (l.startsWith("# ") || l.startsWith("### ")) {
                    tieuDeGoiY = l.replace("#", "").replace("*", "").trim();
                    break;
                }
            }
        }

        try {
            dichVuLichSuAi.luuLichSu(nd, "SOAN_BAI_TAP", "Soạn bài: " + chuDe, ketQua);
        } catch (Throwable t) {
            log.warn("Không thể lưu lịch sử AI soạn bài: {}", t.getMessage());
        }

        Map<String, Object> phanHoi = new HashMap<>();
        phanHoi.put("tieuDe", tieuDeGoiY);
        phanHoi.put("noiDung", ketQua);
        phanHoi.put("diemToiDa", 10.0);
        phanHoi.put("soNgayGoiY", 7);
        return phanHoi;
    }

    public Map<String, Object> goiYChamDiem(AiGoiYChamDiemYeuCau yeuCau) {
        NguoiDung nd = tienIchNguoiDung.layNguoiDungHienTai();
        BaiNop bn = baiNopRepository.findById(yeuCau.getBaiNopId())
                .orElseThrow(() -> new NgoaiLeKhongTimThay("Không tìm thấy bài nộp"));

        BaiTap bt = bn.getBaiTap();
        double diemToiDa = bt.getDiemToiDa() != null ? bt.getDiemToiDa() : 10.0;
        String noiDungBaiNop = bn.getNoiDung() != null ? bn.getNoiDung() : "";
        String linkNop = bn.getTepNop() != null ? bn.getTepNop() : "";
        
        // Nội dung đọc được từ file giáo viên gửi lên (loại bỏ dữ liệu nhị phân rác nếu client đọc nhầm)
        String fileGv = yeuCau.getNoiDungFileGiaoVien() != null ? yeuCau.getNoiDungFileGiaoVien().trim() : "";
        if (!laVanBanSach(fileGv)) {
            fileGv = "";
        }
        String tenFileGv = yeuCau.getTenFileGiaoVien() != null ? yeuCau.getTenFileGiaoVien() : "";
        if (fileGv.isBlank() && bt.getTepDinhKem() != null && !bt.getTepDinhKem().isBlank()) {
            fileGv = dichVuTepTin.docNoiDungTextTuDuongDan(bt.getTepDinhKem());
            if (tenFileGv.isBlank()) {
                tenFileGv = bt.getTepDinhKem().substring(bt.getTepDinhKem().lastIndexOf("/") + 1);
            }
        }
        boolean coFileGiaoVien = !fileGv.isBlank();

        // Nội dung đọc được từ file sinh viên nộp (tự động đọc trực tiếp từ tệp đính kèm của bài nộp)
        String fileSv = "";
        if (bn.getTepNop() != null && !bn.getTepNop().isBlank()) {
            fileSv = dichVuTepTin.docNoiDungTextTuDuongDan(bn.getTepNop());
        }
        if (fileSv.isBlank() && yeuCau.getNoiDungFileSinhVien() != null && !yeuCau.getNoiDungFileSinhVien().isBlank()) {
            String svClient = yeuCau.getNoiDungFileSinhVien().trim();
            if (laVanBanSach(svClient)) {
                fileSv = svClient;
            }
        }
        boolean coFileSinhVien = !fileSv.isBlank();
        boolean trungKhopHoanToan = coFileGiaoVien && coFileSinhVien
                && fileGv.replaceAll("\\s+", " ").trim().equals(fileSv.replaceAll("\\s+", " ").trim());

        String promptHeThong = "Bạn là Chuyên gia Khảo thí, Chấm thi & Cố vấn Sư phạm Đại học chuyên ngành Công nghệ Thông tin.\n"
                + "NHIỆM VỤ TRỌNG TÂM: TỰ ĐỘNG ĐỌC VÀ ĐỐI CHIẾU GIỮA 2 FILE:\n"
                + "1. FILE BÀI TẬP / ĐÁP ÁN MẪU / RUBRIC CỦA GIÁO VIÊN GỬI LÊN.\n"
                + "2. FILE ĐÁP ÁN / BÀI LÀM MÃ NGUỒN CỦA SINH VIÊN GỬI LÊN.\n"
                + "Hãy so sánh chi tiết từng hàm, từng yêu cầu, từng ca kiểm thử giữa 2 file để:\n"
                + "- Chỉ ra cụ thể sinh viên đã làm đúng những gì so với file bài tập/đáp án của giáo viên.\n"
                + "- Chỉ ra chi tiết các lỗi sai, thiếu sót hoặc sai lệch logic/thuật toán so với file của giáo viên.\n"
                + "- Gợi ý điểm số chuẩn xác theo từng tiêu chí Rubric (Thang điểm tối đa " + diemToiDa + ").\n"
                + "- Soạn đoạn nhận xét sư phạm chi tiết, khách quan và mang tính xây dựng để giáo viên sử dụng chấm bài.";

        StringBuilder userPrompt = new StringBuilder();
        String hoSoSv = xayDungHoSoNangLucCaNhan(bn.getSinhVien());
        if (!hoSoSv.isBlank()) {
            userPrompt.append(hoSoSv).append("\n");
        }
        userPrompt.append("=== THÔNG TIN BÀI TẬP ===\n");
        userPrompt.append("- Môn học: ").append(bt.getLopHoc() != null ? bt.getLopHoc().getTenLop() : "Lớp học").append("\n");
        userPrompt.append("- Tiêu đề bài tập: ").append(bt.getTieuDe()).append("\n");
        userPrompt.append("- Yêu cầu đề bài:\n").append(bt.getNoiDung() != null ? bt.getNoiDung() : "").append("\n");
        userPrompt.append("- Thang điểm tối đa: ").append(diemToiDa).append("\n\n");

        if (coFileGiaoVien) {
            userPrompt.append("=== [FILE 1] BÀI TẬP / ĐÁP ÁN MẪU / RUBRIC CỦA GIÁO VIÊN (Tệp: ").append(tenFileGv).append(") ===\n");
            String fileGvCut = fileGv.length() > 6000 ? fileGv.substring(0, 6000) + "\n...[nội dung tệp còn tiếp]..." : fileGv;
            userPrompt.append(fileGvCut).append("\n\n");
        }

        userPrompt.append("=== BÀI NỘP CỦA SINH VIÊN (").append(bn.getSinhVien().getHoTen()).append(") ===\n");
        if (!noiDungBaiNop.isBlank()) {
            userPrompt.append("- Nội dung giải trình của sinh viên:\n").append(noiDungBaiNop).append("\n");
        }
        if (!linkNop.isBlank()) {
            userPrompt.append("- Đường dẫn đính kèm: ").append(linkNop).append("\n");
        }
        if (coFileSinhVien) {
            String fileSvCut = fileSv.length() > 6000 ? fileSv.substring(0, 6000) + "\n...[nội dung bài làm còn tiếp]..." : fileSv;
            userPrompt.append("- Mã nguồn/Nội dung tệp sinh viên nộp:\n").append(fileSvCut).append("\n");
        }
        if (trungKhopHoanToan) {
            userPrompt.append("- LƯU Ý QUAN TRỌNG: Nội dung tệp bài nộp của sinh viên TRÙNG KHỚP HOÀN TOÀN 100% với tệp đáp án của giáo viên. Hãy chấm điểm tối đa (").append(diemToiDa).append("/").append(diemToiDa).append(") và KHÔNG bịa thêm lỗi sai.\n");
        }
        if (yeuCau.getTieuChiBoSung() != null && !yeuCau.getTieuChiBoSung().isBlank()) {
            userPrompt.append("- Ghi chú riêng của Giảng viên: ").append(yeuCau.getTieuChiBoSung()).append("\n");
        }

        userPrompt.append("\n=== YÊU CẦU ĐỊNH DẠNG ĐÁP ỨNG BẮT BUỘC ===\n");
        userPrompt.append("Hãy đánh giá theo đúng cấu trúc sau:\n");
        userPrompt.append("1. [ĐIỂM GỢI Ý]: (Số điểm cụ thể từ 0.0 đến ").append(diemToiDa).append(")\n\n");
        userPrompt.append("2. [TIÊU CHÍ RUBRIC]:\n");
        userPrompt.append("- [TC1: Tính đúng đắn & Hoàn thành yêu cầu]: [Điểm đạt]/[Điểm max] | [Nhận xét]\n");
        userPrompt.append("- [TC2: Cấu trúc dữ liệu & Thuật toán]: [Điểm đạt]/[Điểm max] | [Nhận xét]\n");
        userPrompt.append("- [TC3: Xử lý ngoại lệ & Ca kiểm thử biên]: [Điểm đạt]/[Điểm max] | [Nhận xét]\n");
        userPrompt.append("- [TC4: Phong cách lập trình & Clean Code]: [Điểm đạt]/[Điểm max] | [Nhận xét]\n\n");
        userPrompt.append("3. [ƯU ĐIỂM NỔI BẬT]:\n- ...\n- ...\n\n");
        userPrompt.append("4. [LỖI CỤ THỂ ĐỐI CHIẾU VỚI FILE ĐÁP ÁN/ĐỀ BÀI]:\n- ...\n- ...\n\n");
        userPrompt.append("5. [NHẬN XÉT SƯ PHẠM GỬI SINH VIÊN]:\n(BẮT BUỘC viết cá nhân hóa riêng cho bài làm của sinh viên ").append(bn.getSinhVien().getHoTen()).append(": nêu rõ tên hàm/phần bài làm đã thực hiện tốt, chỉ đích danh các lỗi sai hoặc phần còn thiếu trong bài nộp này, và đưa ra lời khuyên khắc phục cụ thể; TUYỆT ĐỐI KHÔNG viết chung chung khuôn mẫu)\n\n");
        userPrompt.append("6. [ĐÁNH GIÁ NĂNG LỰC SINH VIÊN]:\n- Điểm mạnh: ...\n- Lỗ hổng kiến thức cốt lõi: ...\n- Mức độ làm chủ: (Xuất sắc / Khá / Cần củng cố / Yếu)\n\n");
        userPrompt.append("7. [KẾ HOẠCH HỌC TẬP CÁ NHÂN HÓA]:\n(Lộ trình khắc phục cụ thể theo từng ngày: Ngày 1, Ngày 2, Ngày 3, bài tập rèn luyện đề xuất)");

        String geminiRes = null;
        try {
            geminiRes = geminiDichVu.goiGemini(promptHeThong, userPrompt.toString());
        } catch (Exception e) {
            log.warn("Lỗi khi gọi Gemini chấm bài: {}", e.getMessage());
        }

        // Động cơ phân tích ngữ nghĩa & chấm điểm chính xác theo đề bài
        Map<String, Object> phanHoi = phanTichVaChamChinhXacTheoDeBai(
                bt, bn, fileGv, tenFileGv, fileSv, yeuCau.getTieuChiBoSung(), diemToiDa
        );

        // Nếu Gemini thành công và trả về dữ liệu, bóc tách linh hoạt bằng regex (hỗ trợ cả Markdown **...**)
        if (geminiRes != null && !geminiRes.isBlank()) {
            try {
                java.util.regex.Matcher mScore = java.util.regex.Pattern
                        .compile("\\[ĐIỂM GỢI Ý\\]\\s*:?\\*{0,2}\\s*([0-9]+(?:[.,][0-9]+)?)", java.util.regex.Pattern.CASE_INSENSITIVE)
                        .matcher(geminiRes);
                if (mScore.find()) {
                    double geminiScore = Double.parseDouble(mScore.group(1).replace(",", "."));
                    if (geminiScore >= 0.0 && geminiScore <= diemToiDa) {
                        phanHoi.put("diemGoiY", Math.round(geminiScore * 10.0) / 10.0);
                    }
                }
            } catch (Exception ignored) {}

            String uuDiemText = trichXuatMucGemini(geminiRes, "ƯU ĐIỂM NỔI BẬT", "LỖI CỤ THỂ ĐỐI CHIẾU VỚI FILE ĐÁP ÁN/ĐỀ BÀI");
            if (!uuDiemText.isBlank()) {
                List<String> dsUu = tachDanhSachDong(uuDiemText);
                if (!dsUu.isEmpty()) {
                    phanHoi.put("uuDiem", dsUu);
                }
            }

            String loiSaiText = trichXuatMucGemini(geminiRes, "LỖI CỤ THỂ ĐỐI CHIẾU VỚI FILE ĐÁP ÁN/ĐỀ BÀI", "NHẬN XÉT SƯ PHẠM GỬI SINH VIÊN");
            if (!loiSaiText.isBlank()) {
                List<String> dsLoi = tachDanhSachDong(loiSaiText);
                phanHoi.put("loiSaiCuThe", dsLoi);
            }

            String nxSuPham = trichXuatMucGemini(geminiRes, "NHẬN XÉT SƯ PHẠM GỬI SINH VIÊN", "ĐÁNH GIÁ NĂNG LỰC SINH VIÊN");
            if (!nxSuPham.isBlank()) {
                phanHoi.put("nhanXetGiaoVien", nxSuPham);
            }

            String danhGia = trichXuatMucGemini(geminiRes, "ĐÁNH GIÁ NĂNG LỰC SINH VIÊN", "KẾ HOẠCH HỌC TẬP CÁ NHÂN HÓA");
            if (!danhGia.isBlank()) {
                phanHoi.put("danhGiaNangLuc", danhGia);
            }

            String keHoach = trichXuatMucGemini(geminiRes, "KẾ HOẠCH HỌC TẬP CÁ NHÂN HÓA", null);
            if (!keHoach.isBlank()) {
                phanHoi.put("keHoachHocTap", keHoach);
            }

            phanHoi.put("nhanXetChiTiet", geminiRes);
        }

        try {
            dichVuLichSuAi.luuLichSu(nd, "GOI_Y_CHAM_DIEM", 
                    "Chấm bài: " + bt.getTieuDe() + " (" + bn.getSinhVien().getHoTen() + ")" + (coFileGiaoVien ? (" kèm file " + tenFileGv) : ""), 
                    (String) phanHoi.get("nhanXetGiaoVien"));
        } catch (Throwable t) {
            log.warn("Không thể lưu lịch sử AI chấm bài: {}", t.getMessage());
        }

        return phanHoi;
    }

    private boolean laVanBanSach(String text) {
        if (text == null || text.isBlank()) return false;
        int len = Math.min(text.length(), 1000);
        int bad = 0;
        for (int i = 0; i < len; i++) {
            char c = text.charAt(i);
            if (c == '\0' || c == '\uFFFD' || (c < 32 && c != '\n' && c != '\r' && c != '\t')) {
                bad++;
            }
        }
        return bad * 10 < len;
    }

    private List<String> tachDanhSachDong(String text) {
        List<String> res = new ArrayList<>();
        for (String line : text.split("\\r?\\n")) {
            String clean = line.replaceFirst("^[-*•\\d.)\\s]+", "").trim();
            if (!clean.isBlank() && !clean.equals("...") && !clean.equalsIgnoreCase("Không có lỗi")) {
                res.add(clean);
            }
        }
        return res;
    }

    private String trichXuatMucGemini(String text, String startTag, String endTag) {
        java.util.regex.Matcher mStart = java.util.regex.Pattern
                .compile("\\[" + java.util.regex.Pattern.quote(startTag) + "\\]\\s*:?\\*{0,2}", java.util.regex.Pattern.CASE_INSENSITIVE)
                .matcher(text);
        if (!mStart.find()) {
            return "";
        }
        int start = mStart.end();
        int end = text.length();
        if (endTag != null) {
            java.util.regex.Matcher mEnd = java.util.regex.Pattern
                    .compile("(?:\\d+\\.\\s*)?\\*{0,2}\\[" + java.util.regex.Pattern.quote(endTag) + "\\]", java.util.regex.Pattern.CASE_INSENSITIVE)
                    .matcher(text);
            if (mEnd.find(start)) {
                end = mEnd.start();
            }
        }
        return text.substring(start, end).trim();
    }

    /**
     * Động cơ thẩm định & chấm điểm chuẩn xác theo đúng đề bài, bóc tách lỗi sai cụ thể của từng sinh viên
     * để làm căn cứ may đo kế hoạch học tập cá nhân hóa.
     */
    private Map<String, Object> phanTichVaChamChinhXacTheoDeBai(
            BaiTap bt, BaiNop bn, String fileGv, String tenFileGv, 
            String fileSv, String tieuChiBoSung, double diemToiDa) {
        
        String tieuDe = (bt.getTieuDe() != null && !bt.getTieuDe().isBlank()) ? bt.getTieuDe().trim() : "Bài tập thực hành";
        String noiDungDe = (bt.getNoiDung() != null) ? bt.getNoiDung().trim() : "";
        String tenLop = (bt.getLopHoc() != null) ? bt.getLopHoc().getTenLop() : "Môn học";
        String tenSv = (bn.getSinhVien() != null && bn.getSinhVien().getHoTen() != null) ? bn.getSinhVien().getHoTen() : "Sinh viên";
        String noiDungNop = (bn.getNoiDung() != null) ? bn.getNoiDung().trim() : "";
        String fileGiaoVien = (fileGv != null) ? fileGv.trim() : "";
        String fileSinhVien = (fileSv != null) ? fileSv.trim() : "";
        boolean coFileGiaoVien = !fileGiaoVien.isBlank();

        double w1 = Math.round(diemToiDa * 0.40 * 10.0) / 10.0; // Tính đúng đắn / Hoàn thành tính năng (40%)
        double w2 = Math.round(diemToiDa * 0.25 * 10.0) / 10.0; // Cấu trúc giải thuật / Kiến trúc component (25%)
        double w3 = Math.round(diemToiDa * 0.20 * 10.0) / 10.0; // Ca kiểm thử biên / Responsive / Ngoại lệ (20%)
        double w4 = Math.round((diemToiDa - w1 - w2 - w3) * 10.0) / 10.0; // Clean Code & Quy chuẩn kỹ thuật (15%)

        String toanBoBaiLam = (noiDungNop + "\n" + fileSinhVien).trim();
        String baiLamLower = toanBoBaiLam.toLowerCase();

        // 1. Kiểm tra bài nộp rỗng / không hợp lệ
        boolean baiRong = toanBoBaiLam.length() < 25 || 
                baiLamLower.matches("(?s)^(em )?(n[oộ]p b[aà]i|ch[uư]a l[aà]m|b[aà]i t[aậ]p|test|todo|hello world|link)[.!\\s]*$");

        if (baiRong) {
            double diemGoiY = Math.round(diemToiDa * 0.10 * 10.0) / 10.0;
            double s1 = Math.round(w1 * 0.10 * 10.0) / 10.0;
            double s2 = 0.0;
            double s3 = 0.0;
            double s4 = Math.round(w4 * 0.20 * 10.0) / 10.0;

            List<Map<String, Object>> dsTieuChi = List.of(
                    Map.of("id", "tc1", "ten", "Tính đúng đắn & Hoàn thành yêu cầu cốt lõi", "diemDat", s1, "diemToiDa", w1,
                            "nhanXet", "Bài nộp không có mã nguồn hoặc nội dung quá ngắn, chưa triển khai yêu cầu của đề bài '" + tieuDe + "'."),
                    Map.of("id", "tc2", "ten", "Cấu trúc dữ liệu & Tối ưu giải thuật", "diemDat", s2, "diemToiDa", w2,
                            "nhanXet", "Không tìm thấy cấu trúc thuật toán hay logic giải thuật để đánh giá."),
                    Map.of("id", "tc3", "ten", "Xử lý ngoại lệ & Kiểm thử ca biên (Edge Cases)", "diemDat", s3, "diemToiDa", w3,
                            "nhanXet", "Chưa có mã nguồn để kiểm thử ngoại lệ và các ca biên."),
                    Map.of("id", "tc4", "ten", "Phong cách lập trình & Clean Code", "diemDat", s4, "diemToiDa", w4,
                            "nhanXet", "Chưa trình bày mã nguồn theo tiêu chuẩn.")
            );

            List<String> dsUuDiem = List.of("Đã khởi tạo bản ghi nộp bài trên hệ thống.");
            List<String> dsLoiSai = List.of(
                    "Bài nộp chưa có mã nguồn hoặc nội dung quá sơ sài, hoàn toàn chưa giải quyết các yêu cầu trong đề bài '" + tieuDe + "'.",
                    coFileGiaoVien ? ("Chưa thực hiện các bài tập/tiêu chí trong tài liệu hướng dẫn '" + tenFileGv + "'.") : "Chưa có mã nguồn thực thi.",
                    "Yêu cầu sinh viên khẩn trương hoàn thiện lại mã nguồn và nộp bổ sung trước hạn."
            );

            String nhanXetGiaoVien = String.format(
                    "Bài làm của %s chưa đạt yêu cầu cho đề bài '%s' (%.1f/%.1f điểm).\n• Thiếu sót nghiêm trọng: Bài nộp chưa có mã nguồn hoặc nội dung quá ngắn, chưa giải quyết được yêu cầu nào của đề bài.\nEm cần khẩn trương hoàn thiện bài làm và nộp lại sớm nhé!",
                    tenSv, tieuDe, diemGoiY, diemToiDa
            );

            String danhGiaNangLuc = "### 📊 Đánh Giá Năng Lực Học Tập Của Sinh Viên\n"
                    + "- **Mức độ làm chủ**: Chưa đạt / Yếu (" + diemGoiY + "/" + diemToiDa + ")\n"
                    + "- **Hiện trạng**: Sinh viên chưa nộp mã nguồn thực tế để giải quyết đề bài '" + tieuDe + "'.\n"
                    + "- **Lỗ hổng cốt lõi**: Chưa nắm vững tiến độ học tập hoặc gặp khó khăn khi bắt đầu triển khai code.\n"
                    + "- **Khuyến nghị**: Đọc lại đề bài, xem các ví dụ mẫu trên lớp môn " + tenLop + " và chủ động liên hệ Giảng viên để được trợ giúp.";

            String keHoachHocTap = "### 🎯 Kế Hoạch Học Tập & Hành Động (Khắc Phục Tình Trạng Chưa Hoàn Thành)\n\n"
                    + "> 📌 **Đề bài cần giải quyết**: `" + tieuDe + "` | Điểm hiện tại: `" + diemGoiY + "/" + diemToiDa + "`\n\n"
                    + "#### 📅 Giai Đoạn 1 (Ngày 1): Phân tích lại đề bài\n"
                    + "- [ ] Đọc kỹ nội dung yêu cầu của bài tập `" + tieuDe + "`" + (coFileGiaoVien ? (" và tài liệu `" + tenFileGv + "`") : "") + ".\n"
                    + "- [ ] Liệt kê rõ các Input, Output và các hàm chức năng tối thiểu cần viết.\n\n"
                    + "#### 📅 Giai Đoạn 2 (Ngày 2 - 3): Viết mã nguồn cơ bản và chạy thử\n"
                    + "- [ ] Khởi tạo project hoặc file code, xây dựng khung chương trình.\n"
                    + "- [ ] Cài đặt từng hàm tuần tự và in kết quả kiểm tra trên console.\n"
                    + "- [ ] Nộp lại mã nguồn đầy đủ lên hệ thống.";

            Map<String, Object> ketQua = new HashMap<>();
            ketQua.put("diemGoiY", diemGoiY);
            ketQua.put("nhanXetChiTiet", nhanXetGiaoVien);
            ketQua.put("nhanXetGiaoVien", nhanXetGiaoVien);
            ketQua.put("sinhVien", tenSv);
            ketQua.put("tieuChiRubric", dsTieuChi);
            ketQua.put("uuDiem", dsUuDiem);
            ketQua.put("loiSaiCuThe", dsLoiSai);
            ketQua.put("danhGiaNangLuc", danhGiaNangLuc);
            ketQua.put("keHoachHocTap", keHoachHocTap);
            ketQua.put("daDocFileGiaoVien", coFileGiaoVien);
            ketQua.put("tenFileGiaoVien", tenFileGv);
            return ketQua;
        }

        // 2. Nhận diện miền bài toán (Domain Classification)
        String deBaiTongHop = tieuDe + "\n" + noiDungDe + "\n" + fileGiaoVien;
        String deBaiLower = deBaiTongHop.toLowerCase();

        boolean isFrontend = deBaiLower.contains("react") || deBaiLower.contains("tailwind") || deBaiLower.contains("css") 
                || deBaiLower.contains("html") || deBaiLower.contains("giao diện") || deBaiLower.contains("ui") 
                || deBaiLower.contains("dashboard") || deBaiLower.contains("vue") || deBaiLower.contains("frontend")
                || deBaiLower.contains("web") || deBaiLower.contains("component");

        boolean isBackend = deBaiLower.contains("spring") || deBaiLower.contains("api") || deBaiLower.contains("rest") 
                || deBaiLower.contains("jwt") || deBaiLower.contains("security") || deBaiLower.contains("backend") 
                || deBaiLower.contains("controller") || deBaiLower.contains("service") || deBaiLower.contains("token");

        boolean isDatabase = deBaiLower.contains("sql") || deBaiLower.contains("database") || deBaiLower.contains("cơ sở dữ liệu")
                || deBaiLower.contains("bảng") || deBaiLower.contains("truy vấn");

        boolean isAlgorithm = deBaiLower.contains("thuật toán") || deBaiLower.contains("giải thuật") || deBaiLower.contains("dijkstra")
                || deBaiLower.contains("sắp xếp") || deBaiLower.contains("đồ thị") || deBaiLower.contains("tìm kiếm")
                || deBaiLower.contains("đệ quy") || deBaiLower.contains("cây") || deBaiLower.contains("pathfinding") || deBaiLower.contains("a*");

        // 3. Trích xuất danh sách các yêu cầu cụ thể của đề bài
        Map<String, String> danhSachKiemTraDeBai = new LinkedHashMap<>();

        if (isFrontend) {
            if (deBaiLower.contains("dashboard") || deBaiLower.contains("quản trị")) 
                danhSachKiemTraDeBai.put("dashboard", "Khung giao diện Dashboard quản trị viên");
            if (deBaiLower.contains("sidebar")) 
                danhSachKiemTraDeBai.put("sidebar", "Component thanh điều hướng Sidebar");
            if (deBaiLower.contains("navbar")) 
                danhSachKiemTraDeBai.put("navbar", "Component thanh tiêu đề Navbar");
            if (deBaiLower.contains("breadcrumb") || deBaiLower.contains("điều hướng"))
                danhSachKiemTraDeBai.put("breadcrumb", "Component thanh điều hướng Breadcrumb theo phân cấp trang");
            if (deBaiLower.contains("rechart") || deBaiLower.contains("biểu đồ") || deBaiLower.contains("chart")) 
                danhSachKiemTraDeBai.put("rechart", "Tích hợp thư viện biểu đồ Recharts để trực quan hóa số liệu");
            if (deBaiLower.contains("responsive") || deBaiLower.contains("di động")) 
                danhSachKiemTraDeBai.put("responsive", "Tối ưu hóa hiển thị Responsive trên thiết bị di động (mobile breakpoint)");
            if (deBaiLower.contains("tailwind")) 
                danhSachKiemTraDeBai.put("tailwind", "Áp dụng hệ thống class tiện ích và bảng màu của Tailwind CSS");
            if (deBaiLower.contains("react") || deBaiLower.contains("component")) 
                danhSachKiemTraDeBai.put("component", "Tách các React Component con độc lập và quản lý state tập trung");
        }

        if (isBackend) {
            if (deBaiLower.contains("jwt") || deBaiLower.contains("token")) 
                danhSachKiemTraDeBai.put("jwt", "Cấu hình xác thực và ký Token JWT an toàn");
            if (deBaiLower.contains("rbac") || deBaiLower.contains("phân quyền")) 
                danhSachKiemTraDeBai.put("rbac", "Phân quyền truy cập RBAC cho từng nhóm người dùng");
            if (deBaiLower.contains("security")) 
                danhSachKiemTraDeBai.put("security", "Cấu hình Security Filter Chain và CORS");
            if (deBaiLower.contains("rest") || deBaiLower.contains("api")) 
                danhSachKiemTraDeBai.put("api", "Xây dựng các RESTful API endpoints chuẩn");
            if (deBaiLower.contains("controller") || deBaiLower.contains("service")) 
                danhSachKiemTraDeBai.put("service", "Tổ chức kiến trúc tách biệt Controller - Service");
        }

        if (isAlgorithm) {
            if (deBaiLower.contains("dijkstra")) 
                danhSachKiemTraDeBai.put("dijkstra", "Cài đặt thuật toán tìm đường đi ngắn nhất Dijkstra với PriorityQueue");
            if (deBaiLower.contains("a*") || deBaiLower.contains("pathfinding")) 
                danhSachKiemTraDeBai.put("pathfinding", "Thuật toán tối ưu hóa A* Pathfinding và hàm Heuristic");
            if (deBaiLower.contains("robot") || deBaiLower.contains("điều hướng")) 
                danhSachKiemTraDeBai.put("robot", "Giải bài toán điều hướng Robot trên lưới tọa độ");
            if (deBaiLower.contains("sắp xếp") || deBaiLower.contains("sort")) 
                danhSachKiemTraDeBai.put("sort", "Cài đặt thuật toán sắp xếp và điều kiện hoán vị");
            if (deBaiLower.contains("đồ thị") || deBaiLower.contains("graph")) 
                danhSachKiemTraDeBai.put("graph", "Xây dựng cấu trúc danh sách kề hoặc ma trận kề cho đồ thị");
        }

        if (isDatabase) {
            if (deBaiLower.contains("bảng") || deBaiLower.contains("table")) 
                danhSachKiemTraDeBai.put("table", "Thiết kế cấu trúc bảng và kiểu dữ liệu");
            if (deBaiLower.contains("khóa") || deBaiLower.contains("key")) 
                danhSachKiemTraDeBai.put("key", "Ràng buộc khóa chính (PK) và khóa ngoại (FK)");
            if (deBaiLower.contains("truy vấn") || deBaiLower.contains("select")) 
                danhSachKiemTraDeBai.put("query", "Câu lệnh truy vấn dữ liệu SQL kết nối JOIN");
        }

        // Bổ sung các hàm trong đề bài nếu có
        java.util.regex.Matcher mHam = java.util.regex.Pattern.compile("\\b([a-zA-Z_][a-zA-Z0-9_]{2,})\\s*\\(").matcher(deBaiTongHop);
        Set<String> tuKhoaBoQua = Set.of("for", "while", "if", "switch", "catch", "print", "println", "system", "out", "main", "scanner", "string", "int", "double", "float", "void", "return");
        while (mHam.find()) {
            String tenHam = mHam.group(1);
            if (!tuKhoaBoQua.contains(tenHam.toLowerCase()) && !danhSachKiemTraDeBai.containsKey(tenHam.toLowerCase())) {
                danhSachKiemTraDeBai.put(tenHam.toLowerCase(), "Cài đặt hàm chức năng '" + tenHam + "()'");
            }
        }

        // Bổ sung các gạch đầu dòng đề bài
        for (String dong : deBaiTongHop.split("[\\r\\n]+")) {
            String d = dong.trim();
            if (d.startsWith("-") || d.startsWith("*") || d.startsWith("+") || d.matches("^[0-9]+[.)].*")) {
                String clean = d.replaceAll("^[-*+\\s0-9.)]+", "").trim();
                if (clean.length() >= 10 && clean.length() <= 100) {
                    danhSachKiemTraDeBai.putIfAbsent(clean.substring(0, Math.min(25, clean.length())).toLowerCase(), clean);
                }
            }
        }

        if (danhSachKiemTraDeBai.isEmpty()) {
            danhSachKiemTraDeBai.put("cot_loi_1", "Thực hiện đúng yêu cầu cốt lõi theo đề bài '" + tieuDe + "'");
            danhSachKiemTraDeBai.put("cot_loi_2", "Tổ chức cấu trúc mã nguồn và kiểm thử tính năng hoàn chỉnh");
        }

        // 4. ĐỐI CHIẾU MÃ NGUỒN & PHÁT HIỆN LỖI SAI THỰC TẾ TRONG BÀI LÀM CỦA SINH VIÊN
        List<String> yeuCauDat = new ArrayList<>();
        List<String> yeuCauThieu = new ArrayList<>();

        // Kiểm tra xem bài nộp có link sản phẩm / repository hay không
        java.util.regex.Matcher mUrl = java.util.regex.Pattern.compile("(https?://[\\w\\d:#@%/;$()~_?\\+-=\\\\.&]+)").matcher(toanBoBaiLam);
        if (mUrl.find()) {
            yeuCauDat.add("Đã triển khai và nộp đường dẫn sản phẩm / mã nguồn: " + mUrl.group(1));
        }

        // Đối chiếu từng yêu cầu trong đề bài với nội dung thực tế mà sinh viên nộp
        for (Map.Entry<String, String> item : danhSachKiemTraDeBai.entrySet()) {
            String tuKhoa = item.getKey().toLowerCase();
            String moTaYeuCau = item.getValue();
            if (baiLamLower.contains(tuKhoa)) {
                yeuCauDat.add(moTaYeuCau);
            } else {
                yeuCauThieu.add(moTaYeuCau);
            }
        }

        // BÓC TÁCH LỖI SAI KỸ THUẬT THỰC TẾ TRONG MÃ NGUỒN CỦA BÀI NỘP
        if (toanBoBaiLam.length() > 50) {
            // Lỗi 1: Kiểm tra bắt ngoại lệ (Exception Handling)
            boolean coTryCatch = baiLamLower.contains("try") && (baiLamLower.contains("catch") || baiLamLower.contains("except") || baiLamLower.contains("finally"));
            boolean coThrow = baiLamLower.contains("throw") || baiLamLower.contains("throws") || baiLamLower.contains("raise");
            if (!coTryCatch && !coThrow) {
                yeuCauThieu.add("Chưa có cơ chế xử lý ngoại lệ (try-catch / error handling) để bắt lỗi khi runtime gặp sự cố bất ngờ");
            } else {
                yeuCauDat.add("Có xử lý ngoại lệ và bắt lỗi an toàn (try-catch)");
            }

            // Lỗi 2: Kiểm tra xác thực dữ liệu đầu vào (Input Validation & Null check)
            boolean coValidation = baiLamLower.contains("null") || baiLamLower.contains("trim") || baiLamLower.contains("empty") 
                    || baiLamLower.contains("undefined") || baiLamLower.contains("isblank") || baiLamLower.contains("isnan")
                    || baiLamLower.contains("validate") || baiLamLower.contains("regex");
            if (!coValidation) {
                yeuCauThieu.add("Thiếu bước kiểm tra và xác thực dữ liệu đầu vào (Input Validation / null check)");
            } else {
                yeuCauDat.add("Có xác thực và ràng buộc dữ liệu đầu vào");
            }

            // Lỗi 3: Kiểm tra ca kiểm thử biên (Boundary & Edge Cases)
            boolean coBien = baiLamLower.contains("== 0") || baiLamLower.contains("=== 0") || baiLamLower.contains("<= 0") 
                    || baiLamLower.contains(".length == 0") || baiLamLower.contains(".length === 0") || baiLamLower.contains(".isempty()");
            if (!coBien) {
                yeuCauThieu.add("Chưa bao phủ đầy đủ các ca kiểm thử biên (Edge Cases như mảng/chuỗi rỗng hoặc giá trị âm/bằng 0)");
            } else {
                yeuCauDat.add("Đã bao phủ tốt các trường hợp kiểm thử giá trị biên");
            }

            // Lỗi 4: Kiểm tra Clean Code & Chú thích mã nguồn
            boolean coComment = toanBoBaiLam.contains("//") || toanBoBaiLam.contains("/*") || toanBoBaiLam.contains("#") || toanBoBaiLam.contains("<!--");
            if (!coComment) {
                yeuCauThieu.add("Mã nguồn thiếu chú thích (comments) giải thích các khối xử lý quan trọng và cần chuẩn hóa quy ước đặt tên");
            } else {
                yeuCauDat.add("Mã nguồn sạch sẽ, có bổ sung chú thích rõ ràng");
            }

            // Lỗi 5: Kiểm tra hardcode chuỗi cố định / bảo mật
            boolean coHardcode = baiLamLower.contains("localhost:") || baiLamLower.contains("http://127.0.0.1") || baiLamLower.contains("password123") || baiLamLower.contains("root123");
            if (coHardcode) {
                yeuCauThieu.add("Còn hardcode chuỗi URL/cấu hình tĩnh trực tiếp trong mã nguồn thay vì lưu vào biến môi trường (.env/config)");
            }
        }

        // Loại bỏ trùng lặp và giữ thứ tự
        yeuCauDat = new ArrayList<>(new LinkedHashSet<>(yeuCauDat));
        yeuCauThieu = new ArrayList<>(new LinkedHashSet<>(yeuCauThieu));

        // 5. Tính toán điểm số THỰC TẾ & KHÁC NHAU DỰA TRÊN ĐÚNG BÀI LÀM CỦA SINH VIÊN
        int tongYeuCau = yeuCauDat.size() + yeuCauThieu.size();
        double tyLeDat = tongYeuCau > 0 ? ((double) yeuCauDat.size() / tongYeuCau) : 0.5;
        
        // Điểm số theo tỷ lệ hoàn thành thực tế
        double diemGoiY = Math.round(diemToiDa * tyLeDat * 10.0) / 10.0;
        if (diemGoiY > diemToiDa) diemGoiY = diemToiDa;
        if (diemGoiY < 1.0) diemGoiY = 1.0;

        String xepLoai = diemGoiY >= 9.0 ? "Xuất sắc" : (diemGoiY >= 8.0 ? "Giỏi" : (diemGoiY >= 6.5 ? "Khá" : (diemGoiY >= 5.0 ? "Trung bình" : "Cần cố gắng")));

        double s1 = Math.round(w1 * tyLeDat * 10.0) / 10.0;
        double s2 = Math.round(w2 * Math.min(1.0, tyLeDat * 1.1) * 10.0) / 10.0;
        double s3 = Math.round(w3 * Math.min(1.0, tyLeDat * 0.9) * 10.0) / 10.0;
        double s4 = Math.max(0.0, Math.round((diemGoiY - s1 - s2 - s3) * 10.0) / 10.0);

        List<Map<String, Object>> dsTieuChi = List.of(
                Map.of("id", "tc1", "ten", "Tính đúng đắn & Hoàn thành yêu cầu cốt lõi", "diemDat", s1, "diemToiDa", w1,
                        "nhanXet", "Hoàn thành " + yeuCauDat.size() + "/" + tongYeuCau + " tiêu chí đánh giá."),
                Map.of("id", "tc2", "ten", isFrontend ? "Cấu trúc Component & Quản lý State" : "Cấu trúc dữ liệu & Kiến trúc mã nguồn", "diemDat", s2, "diemToiDa", w2,
                        "nhanXet", tyLeDat >= 0.75 ? "Kiến trúc rõ ràng, bố cục phân chia mạch lạc." : "Cần tối ưu và phân tách module rõ ràng hơn."),
                Map.of("id", "tc3", "ten", "Xử lý ngoại lệ & Kiểm thử ca biên", "diemDat", s3, "diemToiDa", w3,
                        "nhanXet", tyLeDat >= 0.7 ? "Có chú ý đến các ca kiểm thử." : "Cần kiểm tra kỹ các trường hợp biên và ngoại lệ."),
                Map.of("id", "tc4", "ten", "Phong cách lập trình & Clean Code", "diemDat", s4, "diemToiDa", w4,
                        "nhanXet", "Tuân thủ quy chuẩn viết code và đặt tên.")
        );

        // 7. Soạn nhận xét sư phạm tập trung trực diện vào LỖI SAI CỦA BÀI LÀM
        StringBuilder sbNhanXet = new StringBuilder();
        sbNhanXet.append(String.format("Bài làm của %s cho bài tập '%s' đạt kết quả %s (%.1f/%.1f điểm).\n\n", tenSv, tieuDe, xepLoai, diemGoiY, diemToiDa));
        
        if (!yeuCauDat.isEmpty()) {
            sbNhanXet.append("• Ưu điểm đã làm tốt:\n");
            for (String ud : yeuCauDat.subList(0, Math.min(4, yeuCauDat.size()))) {
                sbNhanXet.append("  - ").append(ud).append("\n");
            }
            sbNhanXet.append("\n");
        }

        if (!yeuCauThieu.isEmpty()) {
            sbNhanXet.append("• Phần làm sai / Thiếu sót cụ thể cần khắc phục:\n");
            int sttLoi = 1;
            for (String thieu : yeuCauThieu.subList(0, Math.min(4, yeuCauThieu.size()))) {
                sbNhanXet.append("  ").append(sttLoi++).append(". ").append(thieu).append("\n");
            }
            sbNhanXet.append("\n");
        }

        sbNhanXet.append("• Đánh giá chung: ");
        if (diemGoiY >= 8.5) {
            sbNhanXet.append("Bài làm hoàn thiện rất tốt, nắm vững kiến thức môn học. Em hãy tiếp tục duy trì phong độ ở các bài tập tiếp theo nhé!");
        } else if (diemGoiY >= 6.5) {
            sbNhanXet.append("Bài làm đạt yêu cầu cơ bản nhưng cần hoàn thiện thêm các điểm thiếu sót đã chỉ ra ở trên để nâng cao chất lượng bài làm.");
        } else {
            sbNhanXet.append("Bài làm còn nhiều thiếu sót so với yêu cầu đề bài. Em cần chủ động rà soát lại tài liệu và liên hệ giảng viên nếu gặp khó khăn nhé.");
        }

        String nhanXetGiaoVien = sbNhanXet.toString();

        // 8. Đánh giá năng lực sinh viên
        String danhGiaNangLuc = "### 📊 Đánh Giá Năng Lực Học Tập Của Sinh Viên (" + tenSv + ")\n"
                + "- **Môn học**: " + tenLop + " | **Bài tập**: " + tieuDe + "\n"
                + "- **Mức độ làm chủ**: " + xepLoai + " (" + diemGoiY + "/" + diemToiDa + " điểm)\n"
                + "- **Điểm mạnh cốt lõi**: " + (yeuCauDat.isEmpty() ? "Nắm được cấu trúc cơ bản của bài toán." : ("Thành thạo trong: " + String.join(", ", yeuCauDat.subList(0, Math.min(2, yeuCauDat.size()))))) + "\n"
                + "- **Lỗ hổng kiến thức chính**: " + (yeuCauThieu.isEmpty() ? "Kỹ thuật tối ưu nâng cao." : ("Chưa làm chủ: " + String.join(", ", yeuCauThieu.subList(0, Math.min(2, yeuCauThieu.size()))))) + "\n"
                + "- **Khuyến nghị sư phạm**: Bám sát lộ trình 3 ngày bên dưới để bổ sung trực tiếp các phần kiến thức còn thiếu.";

        // 9. Kế hoạch học tập may đo BÁM SÁT TRỰC TIẾP VÀO CÁC LỖI SAI ĐƯỢC CHỈ RA
        StringBuilder sbKeHoach = new StringBuilder();
        sbKeHoach.append("### 🎯 Kế Hoạch Học Tập May Đo Cá Nhân Hóa (Dựa Trên Lời Phê Của Giảng Viên)\n\n");
        sbKeHoach.append("> 👨‍🏫 **Bài tập**: `").append(tieuDe).append("` | Kết quả: `").append(diemGoiY).append("/").append(diemToiDa).append("` (").append(xepLoai).append(")\n");
        sbKeHoach.append("> 📌 **Trọng tâm khắc phục theo nhận xét của Thầy/Cô**:\n");
        for (String thieu : yeuCauThieu.subList(0, Math.min(3, yeuCauThieu.size()))) {
            sbKeHoach.append("> - ").append(thieu).append("\n");
        }
        sbKeHoach.append("\n");

        String loi1 = yeuCauThieu.get(0);
        String loi2 = yeuCauThieu.size() > 1 ? yeuCauThieu.get(1) : "Tối ưu hóa và kiểm thử chuyên sâu";

        sbKeHoach.append("#### 📅 Giai Đoạn 1 (Ngày 1): Khắc phục trực tiếp lỗi: ").append(loi1).append("\n");
        sbKeHoach.append("- [ ] Đọc lại tài liệu kỹ thuật liên quan đến: ").append(loi1).append(".\n");
        if (loi1.toLowerCase().contains("rechart") || loi1.toLowerCase().contains("biểu đồ")) {
            sbKeHoach.append("- [ ] Cài đặt gói `npm install recharts` vào dự án React.\n");
            sbKeHoach.append("- [ ] Xây dựng Component biểu đồ mẫu (`AreaChart` hoặc `BarChart`) với dữ liệu thống kê giả lập (mock data).\n");
            sbKeHoach.append("- [ ] Nhúng biểu đồ vào khu vực nội dung chính của Dashboard, tinh chỉnh kích thước `ResponsiveContainer`.\n\n");
        } else if (loi1.toLowerCase().contains("responsive") || loi1.toLowerCase().contains("di động")) {
            sbKeHoach.append("- [ ] Sử dụng các breakpoint của Tailwind CSS (`sm:`, `md:`, `lg:`, `xl:`) để bố cục lại Layout.\n");
            sbKeHoach.append("- [ ] Cài đặt Sidebar dạng thu gọn (drawer) hoặc nút menu hamburger khi màn hình nhỏ hơn 768px.\n");
            sbKeHoach.append("- [ ] Kiểm thử hiển thị trên DevTools với kích thước màn hình iPhone, iPad và Laptop.\n\n");
        } else if (loi1.toLowerCase().contains("breadcrumb") || loi1.toLowerCase().contains("điều hướng")) {
            sbKeHoach.append("- [ ] Xây dựng Component `Breadcrumb.jsx` nhận danh sách phân cấp đường dẫn (`items`).\n");
            sbKeHoach.append("- [ ] Sử dụng `useLocation` từ React Router để tự động sinh breadcrumb theo URL trang hiện tại.\n");
            sbKeHoach.append("- [ ] Thêm icon chevron ngăn cách và style màu sắc tinh tế theo phong cách Notion.\n\n");
        } else if (loi1.toLowerCase().contains("sidebar")) {
            sbKeHoach.append("- [ ] Thiết kế Layout Sidebar cố định bên trái (`fixed` hoặc `sticky top-0 h-screen`).\n");
            sbKeHoach.append("- [ ] Bổ sung các icon trực quan cho từng mục danh mục (`Dashboard`, `Lớp học`, `Bài tập`, `Cài đặt`).\n");
            sbKeHoach.append("- [ ] Thêm hiệu ứng hover và active tab để tăng trải nghiệm người dùng.\n\n");
        } else if (loi1.toLowerCase().contains("navbar")) {
            sbKeHoach.append("- [ ] Thiết kế thanh Navbar trên cùng gồm ô tìm kiếm nhanh, chuông thông báo và avatar người dùng.\n");
            sbKeHoach.append("- [ ] Cố định thanh Navbar và xử lý bóng đổ (`shadow-sm`, `backdrop-blur-sm`).\n\n");
        } else if (loi1.toLowerCase().contains("component") || loi1.toLowerCase().contains("state")) {
            sbKeHoach.append("- [ ] Tách nhỏ mã nguồn thành các Component con độc lập (`StatCard.jsx`, `ChartBox.jsx`, `ActivityList.jsx`).\n");
            sbKeHoach.append("- [ ] Sử dụng `useState` quản lý trạng thái toggle thanh điều hướng và bộ lọc dữ liệu.\n\n");
        } else if (loi1.toLowerCase().contains("tailwind")) {
            sbKeHoach.append("- [ ] Rà soát lại cấu trúc các class CSS của Tailwind, loại bỏ các class thừa.\n");
            sbKeHoach.append("- [ ] Chuẩn hóa bảng màu (Slate, Indigo, Emerald) và khoảng cách `padding`, `margin` đồng bộ.\n\n");
        } else if (loi1.toLowerCase().contains("jwt") || loi1.toLowerCase().contains("token")) {
            sbKeHoach.append("- [ ] Cấu hình `JwtAuthenticationFilter` kế thừa `OncePerRequestFilter`.\n");
            sbKeHoach.append("- [ ] Bắt ngoại lệ `ExpiredJwtException` và `MalformedJwtException` trả về JSON lỗi chuẩn 401.\n\n");
        } else if (loi1.toLowerCase().contains("rbac") || loi1.toLowerCase().contains("phân quyền")) {
            sbKeHoach.append("- [ ] Khai báo quyền hạn `@PreAuthorize(\"hasRole('ROLE_GIAO_VIEN')\")` trên các Controller API.\n");
            sbKeHoach.append("- [ ] Dùng Postman kiểm tra các ca truy cập trái quyền trả về đúng mã 403 Forbidden.\n\n");
        } else if (loi1.toLowerCase().contains("dijkstra") || loi1.toLowerCase().contains("a*") || loi1.toLowerCase().contains("thuật toán")) {
            sbKeHoach.append("- [ ] Khởi tạo mảng khoảng cách `dist[]` với vô cùng và cấu trúc hàng đợi ưu tiên `PriorityQueue`.\n");
            sbKeHoach.append("- [ ] Xử lý điều kiện cập nhật trọng số và trường hợp đồ thị không liên thông.\n\n");
        } else {
            sbKeHoach.append("- [ ] Mở mã nguồn liên quan và hoàn thiện yêu cầu kỹ thuật còn thiếu.\n");
            sbKeHoach.append("- [ ] Kiểm tra hiển thị và kiểm thử các ca thực thi đảm bảo không có lỗi.\n\n");
        }

        sbKeHoach.append("#### 📅 Giai Đoạn 2 (Ngày 2): Khắc phục lỗi: ").append(loi2).append("\n");
        if (loi2.toLowerCase().contains("responsive") || loi2.toLowerCase().contains("di động")) {
            sbKeHoach.append("- [ ] Sử dụng các breakpoint của Tailwind CSS (`sm:`, `md:`, `lg:`, `xl:`) để bố cục lại Layout.\n");
            sbKeHoach.append("- [ ] Cài đặt Sidebar dạng thu gọn (drawer) hoặc nút menu hamburger khi màn hình nhỏ hơn 768px.\n");
            sbKeHoach.append("- [ ] Kiểm thử hiển thị trên DevTools với kích thước màn hình iPhone, iPad và Laptop.\n\n");
        } else if (loi2.toLowerCase().contains("rechart") || loi2.toLowerCase().contains("biểu đồ")) {
            sbKeHoach.append("- [ ] Cài đặt gói `npm install recharts` vào dự án React.\n");
            sbKeHoach.append("- [ ] Xây dựng Component biểu đồ mẫu (`AreaChart` hoặc `BarChart`) với dữ liệu thống kê giả lập.\n");
            sbKeHoach.append("- [ ] Nhúng biểu đồ vào khu vực nội dung chính của Dashboard, tinh chỉnh kích thước `ResponsiveContainer`.\n\n");
        } else if (loi2.toLowerCase().contains("breadcrumb") || loi2.toLowerCase().contains("điều hướng")) {
            sbKeHoach.append("- [ ] Xây dựng Component `Breadcrumb.jsx` nhận danh sách phân cấp đường dẫn (`items`).\n");
            sbKeHoach.append("- [ ] Sử dụng `useLocation` từ React Router để tự động sinh breadcrumb theo URL trang hiện tại.\n\n");
        } else if (loi2.toLowerCase().contains("component") || loi2.toLowerCase().contains("state")) {
            sbKeHoach.append("- [ ] Tách nhỏ mã nguồn thành các Component con độc lập (`StatCard.jsx`, `ChartBox.jsx`).\n");
            sbKeHoach.append("- [ ] Sử dụng `useState` quản lý trạng thái toggle thanh điều hướng và bộ lọc dữ liệu.\n\n");
        } else if (loi2.toLowerCase().contains("tailwind")) {
            sbKeHoach.append("- [ ] Rà soát lại cấu trúc các class CSS của Tailwind, loại bỏ các class thừa.\n");
            sbKeHoach.append("- [ ] Đảm bảo phối màu hài hòa và khoảng cách `padding`, `margin` đồng bộ.\n\n");
        } else if (loi2.toLowerCase().contains("rbac") || loi2.toLowerCase().contains("phân quyền")) {
            sbKeHoach.append("- [ ] Cấu hình phân quyền truy cập RBAC trên các Endpoint nghiệp vụ.\n");
            sbKeHoach.append("- [ ] Kiểm tra tính toàn vẹn phiên làm việc của người dùng.\n\n");
        } else {
            sbKeHoach.append("- [ ] Hoàn thiện các ca kiểm thử biên (Edge Cases) và xử lý ngoại lệ đầu vào.\n");
            sbKeHoach.append("- [ ] Rà soát lại mã nguồn theo chuẩn Clean Code.\n\n");
        }

        sbKeHoach.append("#### 📅 Giai Đoạn 3 (Ngày 3): Hoàn thiện tổng thể & Nộp lại\n");
        sbKeHoach.append("- [ ] Chạy kiểm thử toàn bộ ứng dụng trên trình duyệt hoặc công cụ test.\n");
        sbKeHoach.append("- [ ] Đẩy mã nguồn đã hoàn thiện lên kho GitHub hoặc cập nhật lại bài nộp để cải thiện điểm số.\n\n");

        sbKeHoach.append("#### 📚 Tài liệu & Bài tập đề xuất:\n");
        if (isFrontend) {
            sbKeHoach.append("- Tài liệu Recharts: `https://recharts.org/en-US/guide`\n");
            sbKeHoach.append("- Hướng dẫn Responsive Tailwind CSS: `https://tailwindcss.com/docs/responsive-design`\n");
            sbKeHoach.append("- Tài liệu React Component State: `https://react.dev/learn/state-a-components-memory`");
        } else if (isBackend) {
            sbKeHoach.append("- Tài liệu Spring Security 6 & JWT: `https://docs.spring.io/spring-security/reference/`\n");
            sbKeHoach.append("- Hướng dẫn RESTful API Design Best Practices");
        } else {
            sbKeHoach.append("- Tài liệu Thuật toán và Cấu trúc dữ liệu nâng cao\n");
            sbKeHoach.append("- Hướng dẫn Kiểm thử Ca biên (Boundary Value Analysis)");
        }

        String keHoachHocTap = sbKeHoach.toString();

        Map<String, Object> ketQua = new HashMap<>();
        ketQua.put("diemGoiY", diemGoiY);
        ketQua.put("nhanXetChiTiet", nhanXetGiaoVien);
        ketQua.put("nhanXetGiaoVien", nhanXetGiaoVien);
        ketQua.put("sinhVien", tenSv);
        ketQua.put("tieuChiRubric", dsTieuChi);
        ketQua.put("uuDiem", yeuCauDat);
        ketQua.put("loiSaiCuThe", yeuCauThieu);
        ketQua.put("danhGiaNangLuc", danhGiaNangLuc);
        ketQua.put("keHoachHocTap", keHoachHocTap);
        ketQua.put("daDocFileGiaoVien", coFileGiaoVien);
        ketQua.put("tenFileGiaoVien", tenFileGv);
        return ketQua;
    }

    public Map<String, Object> lapKeHoachTuNhanXet(AiLapKeHoachTuNhanXetYeuCau yeuCau) {
        NguoiDung nd = tienIchNguoiDung.layNguoiDungHienTai();
        BaiNop bn = baiNopRepository.findById(yeuCau.getBaiNopId())
                .orElseThrow(() -> new NgoaiLeKhongTimThay("Không tìm thấy bài nộp"));

        BaiTap bt = bn.getBaiTap();
        double diemSo = yeuCau.getDiemSo() != null ? yeuCau.getDiemSo() : 7.0;
        double diemToiDa = bt.getDiemToiDa() != null ? bt.getDiemToiDa() : 10.0;
        String nhanXet = (yeuCau.getNhanXet() != null && !yeuCau.getNhanXet().isBlank())
                ? yeuCau.getNhanXet()
                : "Cần cải thiện cấu trúc mã nguồn và bổ sung các tính năng còn thiếu.";

        String tenMon = bt.getLopHoc() != null ? bt.getLopHoc().getTenLop() : "Môn học";
        String tenSv = bn.getSinhVien().getHoTen();

        String promptHeThong = "Bạn là Chuyên gia Cố vấn Học tập & Định hướng Năng lực Sinh viên Đại học CNTT.\n"
                + "Nhiệm vụ: Dựa vào Điểm số và Lời nhận xét thực tế của Giảng viên vừa chấm bài cho sinh viên, hãy:\n"
                + "1. Đánh giá chính xác năng lực học tập của sinh viên (Điểm mạnh, Lỗ hổng kiến thức cốt lõi, Khuyến nghị bứt phá).\n"
                + "2. Xây dựng Kế hoạch học tập cá nhân hóa chi tiết (Personalized Study Plan) theo lộ trình từng ngày bám sát đúng những điểm mà giảng viên đã chê hoặc nhắc nhở.";

        StringBuilder userPrompt = new StringBuilder();
        userPrompt.append("Sinh viên: ").append(tenSv).append("\n");
        userPrompt.append("Môn học: ").append(tenMon).append("\n");
        userPrompt.append("Bài tập: ").append(bt.getTieuDe()).append("\n");
        userPrompt.append("Điểm số giảng viên chấm: ").append(diemSo).append(" / ").append(diemToiDa).append("\n");
        userPrompt.append("Lời nhận xét thực tế của Giảng viên:\n\"").append(nhanXet).append("\"\n");
        if (yeuCau.getChiTietTieuChi() != null && !yeuCau.getChiTietTieuChi().isBlank()) {
            userPrompt.append("Chi tiết tiêu chí:\n").append(yeuCau.getChiTietTieuChi()).append("\n");
        }

        userPrompt.append("\nYêu cầu trả về:\n");
        userPrompt.append("1. [ĐÁNH GIÁ NĂNG LỰC]: (Phân tích ngắn gọn 3-4 gạch đầu dòng về điểm mạnh, lỗ hổng kiến thức chính)\n");
        userPrompt.append("2. [KẾ HOẠCH HỌC TẬP]: (Bản kế hoạch hành động chi tiết theo từng ngày, checklist việc cần làm, chủ đề ôn tập và bài tập rèn luyện thêm)");

        String geminiRes = null;
        try {
            geminiRes = geminiDichVu.goiGemini(promptHeThong, userPrompt.toString());
        } catch (Exception e) {
            log.warn("Lỗi khi gọi Gemini lập kế hoạch từ nhận xét: {}", e.getMessage());
        }

        String danhGiaNangLuc = "";
        String keHoachHocTap = "";

        if (geminiRes != null && !geminiRes.isBlank()) {
            if (geminiRes.contains("[ĐÁNH GIÁ NĂNG LỰC]:") && geminiRes.contains("[KẾ HOẠCH HỌC TẬP]:")) {
                int p1 = geminiRes.indexOf("[ĐÁNH GIÁ NĂNG LỰC]:") + 20;
                int p2 = geminiRes.indexOf("[KẾ HOẠCH HỌC TẬP]:");
                danhGiaNangLuc = geminiRes.substring(p1, p2).trim();
                keHoachHocTap = geminiRes.substring(p2 + 19).trim();
            } else {
                keHoachHocTap = geminiRes;
            }
        }

        // Bóc tách trực tiếp các lỗi trong nhận xét của giảng viên để xây dựng kế hoạch chuẩn xác
        if (danhGiaNangLuc.isBlank()) {
            danhGiaNangLuc = "### 📊 Phân Tích Năng Lực Học Tập Dựa Trên Lời Phê Của Giảng Viên\n"
                    + "- **Điểm số ghi nhận**: `" + diemSo + " / " + diemToiDa + "` điểm.\n"
                    + "- **Điểm mạnh ghi nhận**: Nỗ lực hoàn thành bài tập, có tư duy xây dựng ứng dụng.\n"
                    + "- **Lỗ hổng kiến thức thầy cô chỉ ra**: \"" + nhanXet + "\". Sinh viên cần khắc phục triệt để các điểm này để nâng cao điểm số.\n"
                    + "- **Mức độ năng lực hiện tại**: " + (diemSo >= 8.5 ? "Khá Giỏi (Bứt phá)" : (diemSo >= 6.5 ? "Khá (Cần rèn luyện thêm)" : "Nguy cơ hổng kiến thức"));
        }

        if (keHoachHocTap.isBlank()) {
            String nhanXetLower = nhanXet.toLowerCase();
            StringBuilder sbLoi = new StringBuilder();
            if (nhanXetLower.contains("rechart") || nhanXetLower.contains("biểu đồ")) {
                sbLoi.append("- Tích hợp và cấu hình biểu đồ thống kê dữ liệu Recharts\n");
            }
            if (nhanXetLower.contains("responsive") || nhanXetLower.contains("di động")) {
                sbLoi.append("- Tối ưu giao diện Responsive đa thiết bị với các breakpoint Tailwind CSS\n");
            }
            if (nhanXetLower.contains("sidebar") || nhanXetLower.contains("navbar")) {
                sbLoi.append("- Hoàn thiện thanh điều hướng Sidebar và Navbar\n");
            }
            if (nhanXetLower.contains("jwt") || nhanXetLower.contains("token") || nhanXetLower.contains("bảo mật")) {
                sbLoi.append("- Cấu hình bảo mật JWT Token và xử lý ngoại lệ hết hạn phiên đăng nhập\n");
            }
            if (nhanXetLower.contains("rbac") || nhanXetLower.contains("phân quyền")) {
                sbLoi.append("- Phân quyền truy cập RBAC cho các nhóm người dùng\n");
            }
            if (nhanXetLower.contains("dijkstra") || nhanXetLower.contains("thuật toán") || nhanXetLower.contains("a*")) {
                sbLoi.append("- Rèn luyện và tối ưu thuật toán tìm đường đi ngắn nhất\n");
            }

            if (sbLoi.length() == 0) {
                sbLoi.append("- Hoàn thiện các yêu cầu còn thiếu được chỉ ra trong lời phê\n");
            }

            keHoachHocTap = "### 🎯 Kế Hoạch Học Tập May Đo Cá Nhân Hóa (Dựa Trên Lời Phê Của Giảng Viên)\n\n"
                    + "> 📌 **Vấn đề cốt lõi Thầy/Cô chỉ ra**: \"*" + nhanXet + "*\"\n\n"
                    + "#### ⏰ Lộ trình hành động chi tiết 3 ngày:\n"
                    + "- **Ngày 1 - Rà soát & Bổ sung lỗi chính**:\n"
                    + "  - [ ] Đọc kỹ lời nhận xét của Thầy/Cô và đối chiếu lại mã nguồn bài tập `" + bt.getTieuDe() + "`.\n"
                    + "  - [ ] Thực hiện ngay việc khắc phục:\n" + sbLoi.toString() + "\n"
                    + "- **Ngày 2 - Tinh chỉnh & Tối ưu hóa kỹ thuật**:\n"
                    + "  - [ ] Kiểm thử lại các chức năng vừa sửa trên môi trường chạy thử.\n"
                    + "  - [ ] Tái cấu trúc (Refactor) lại các hàm/component để mã nguồn trong sáng, dễ bảo trì.\n\n"
                    + "- **Ngày 3 - Kiểm thử toàn diện & Nộp lại**:\n"
                    + "  - [ ] Chạy lại toàn bộ kịch bản kiểm thử đảm bảo đáp ứng 100% yêu cầu đề bài.\n"
                    + "  - [ ] Cập nhật mã nguồn và gửi phản hồi tới Giảng viên để được ghi nhận tiến bộ.\n\n"
                    + "#### 💡 Lời khuyên từ AI:\n"
                    + "Hãy chủ động trao đổi với Giảng viên môn " + tenMon + " hoặc Trợ lý AI nếu gặp khó khăn trong quá trình khắc phục nhé!";
        }

        Map<String, Object> phanHoi = new HashMap<>();
        phanHoi.put("sinhVien", tenSv);
        phanHoi.put("diemSo", diemSo);
        phanHoi.put("danhGiaNangLuc", danhGiaNangLuc);
        phanHoi.put("keHoachHocTap", keHoachHocTap);
        phanHoi.put("nhanXetGiaoVien", nhanXet);

        return phanHoi;
    }

    public List<LichSuAiPhanHoi> layLichSuAi() {
        NguoiDung nd = tienIchNguoiDung.layNguoiDungHienTai();
        return lichSuAiRepository.findByNguoiDungOrderByNgayTaoDesc(nd).stream()
                .map(LichSuAiPhanHoi::tuThucThe)
                .collect(Collectors.toList());
    }
}
