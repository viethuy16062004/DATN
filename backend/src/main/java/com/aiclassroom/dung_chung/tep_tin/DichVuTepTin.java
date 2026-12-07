package com.aiclassroom.dung_chung.tep_tin;

import com.aiclassroom.dung_chung.ngoai_le.NgoaiLeKhongHopLe;
import com.aiclassroom.dung_chung.ngoai_le.NgoaiLeKhongTimThay;
import lombok.extern.slf4j.Slf4j;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.core.io.Resource;
import org.springframework.core.io.UrlResource;
import org.springframework.http.MediaType;
import org.springframework.stereotype.Service;
import org.springframework.util.StringUtils;
import org.springframework.web.multipart.MultipartFile;

import jakarta.annotation.PostConstruct;
import java.io.IOException;
import java.io.InputStream;
import java.net.MalformedURLException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.nio.file.Paths;
import java.nio.file.StandardCopyOption;
import java.util.Set;
import java.util.UUID;
import java.util.zip.ZipEntry;
import java.util.zip.ZipInputStream;

@Service
@Slf4j
public class DichVuTepTin {

    @Value("${app.upload.dir:uploads}")
    private String thuMucTaiLen;

    private Path duongDanLuuTru;

    @PostConstruct
    public void khoiTao() {
        try {
            this.duongDanLuuTru = Paths.get(thuMucTaiLen).toAbsolutePath().normalize();
            Files.createDirectories(this.duongDanLuuTru);
            log.info("Thu muc luu tru tep tin tai len: {}", this.duongDanLuuTru);
        } catch (IOException e) {
            log.error("Khong the tao thu muc luu tru tep tin: {}", e.getMessage());
            throw new RuntimeException("Khong the khoi tao thu muc luu tru tep", e);
        }
    }

    public TepTinPhanHoi luuTep(MultipartFile tep) {
        if (tep == null || tep.isEmpty()) {
            throw new NgoaiLeKhongHopLe("Tệp tin tải lên không được để trống");
        }

        String tenTepGoc = StringUtils.cleanPath(tep.getOriginalFilename() != null ? tep.getOriginalFilename() : "tep_tin");
        
        // Tránh path traversal
        if (tenTepGoc.contains("..")) {
            throw new NgoaiLeKhongHopLe("Tên tệp không hợp lệ: " + tenTepGoc);
        }

        // Lấy phần mở rộng
        String phanMoRong = "";
        int dotIdx = tenTepGoc.lastIndexOf('.');
        if (dotIdx > 0) {
            phanMoRong = tenTepGoc.substring(dotIdx);
        }

        // Tạo tên tệp duy nhất
        String tenTepLuu = UUID.randomUUID().toString() + phanMoRong;
        Path dichDen = this.duongDanLuuTru.resolve(tenTepLuu);

        try {
            Files.copy(tep.getInputStream(), dichDen, StandardCopyOption.REPLACE_EXISTING);
        } catch (IOException e) {
            log.error("Lỗi khi ghi tệp: {}", e.getMessage());
            throw new RuntimeException("Không thể lưu trữ tệp tin", e);
        }

        String url = "/api/tep-tin/xem/" + tenTepLuu;

        return TepTinPhanHoi.builder()
                .url(url)
                .tenTepGoc(tenTepGoc)
                .tenTepLuu(tenTepLuu)
                .kichThuoc(tep.getSize())
                .dinhDang(tep.getContentType())
                .build();
    }

    public Resource docTep(String tenTep) {
        try {
            Path duongDanTep = this.duongDanLuuTru.resolve(tenTep).normalize();
            Resource resource = new UrlResource(duongDanTep.toUri());
            if (resource.exists() && resource.isReadable()) {
                return resource;
            } else {
                throw new NgoaiLeKhongTimThay("Không tìm thấy tệp tin: " + tenTep);
            }
        } catch (MalformedURLException e) {
            throw new NgoaiLeKhongTimThay("Đường dẫn tệp tin không hợp lệ: " + tenTep);
        }
    }

    public MediaType layMediaTypeTheoTenTep(String tenTep) {
        String tenTepLower = tenTep.toLowerCase();
        if (tenTepLower.endsWith(".png")) return MediaType.IMAGE_PNG;
        if (tenTepLower.endsWith(".jpg") || tenTepLower.endsWith(".jpeg")) return MediaType.IMAGE_JPEG;
        if (tenTepLower.endsWith(".gif")) return MediaType.IMAGE_GIF;
        if (tenTepLower.endsWith(".webp")) return MediaType.parseMediaType("image/webp");
        if (tenTepLower.endsWith(".svg")) return MediaType.parseMediaType("image/svg+xml");
        if (tenTepLower.endsWith(".pdf")) return MediaType.APPLICATION_PDF;
        if (tenTepLower.endsWith(".txt")) return MediaType.TEXT_PLAIN;
        if (tenTepLower.endsWith(".json")) return MediaType.APPLICATION_JSON;
        return MediaType.APPLICATION_OCTET_STREAM;
    }

    public String docNoiDungTextTuDuongDan(String duongDanTep) {
        if (duongDanTep == null || duongDanTep.isBlank()) {
            return "";
        }
        try {
            String tenTep = duongDanTep.trim();
            if (tenTep.contains("/api/tep-tin/xem/")) {
                tenTep = tenTep.substring(tenTep.lastIndexOf("/api/tep-tin/xem/") + 17);
            } else if (tenTep.contains("/")) {
                tenTep = tenTep.substring(tenTep.lastIndexOf("/") + 1);
            }
            if (tenTep.contains("?")) {
                tenTep = tenTep.substring(0, tenTep.indexOf("?"));
            }
            tenTep = java.net.URLDecoder.decode(tenTep, StandardCharsets.UTF_8);

            Path duongDanTepThucTe = this.duongDanLuuTru.resolve(tenTep).normalize();
            if (!Files.exists(duongDanTepThucTe) || !Files.isReadable(duongDanTepThucTe)) {
                return "";
            }

            String tenLower = tenTep.toLowerCase();

            // 1. Tệp Word DOCX (Định dạng nén XML, trích xuất text từ word/document.xml)
            if (tenLower.endsWith(".docx")) {
                return trichXuatTextTuDocx(duongDanTepThucTe);
            }

            // 2. Tệp Excel XLSX (Định dạng nén XML, trích xuất text từ sharedStrings hoặc worksheets)
            if (tenLower.endsWith(".xlsx")) {
                return trichXuatTextTuXlsx(duongDanTepThucTe);
            }

            // 3. Tệp nén ZIP (Trích xuất các tệp mã nguồn và văn bản bên trong)
            if (tenLower.endsWith(".zip")) {
                return trichXuatTextTuZip(duongDanTepThucTe);
            }

            // 4. Bỏ qua tệp nhị phân không phải text thuần
            if (tenLower.endsWith(".pdf") || tenLower.endsWith(".doc") || tenLower.endsWith(".xls")
                    || tenLower.endsWith(".png") || tenLower.endsWith(".jpg") || tenLower.endsWith(".jpeg")
                    || tenLower.endsWith(".gif") || tenLower.endsWith(".exe") || tenLower.endsWith(".class")) {
                return "[Tệp đính kèm định dạng " + tenLower.substring(tenLower.lastIndexOf(".")) + " - không hỗ trợ trích xuất văn bản trực tiếp]";
            }

            // 5. Các tệp mã nguồn và văn bản thuần
            String content;
            try {
                content = Files.readString(duongDanTepThucTe, StandardCharsets.UTF_8);
            } catch (Exception ex) {
                content = Files.readString(duongDanTepThucTe, StandardCharsets.ISO_8859_1);
            }
            if (!laVanBanHopLe(content)) {
                return "[Tệp đính kèm dạng nhị phân - không hỗ trợ trích xuất văn bản trực tiếp]";
            }
            return content;
        } catch (Exception e) {
            log.warn("Không thể đọc text từ tệp {}: {}", duongDanTep, e.getMessage());
        }
        return "";
    }

    private boolean laVanBanHopLe(String text) {
        if (text == null || text.isEmpty()) return true;
        int sampleLen = Math.min(text.length(), 1000);
        int badChars = 0;
        for (int i = 0; i < sampleLen; i++) {
            char c = text.charAt(i);
            if (c == '\0' || c == '\uFFFD' || (c < 32 && c != '\n' && c != '\r' && c != '\t')) {
                badChars++;
            }
        }
        return badChars * 10 < sampleLen; // Dưới 10% ký tự lỗi/điều khiển
    }

    private String trichXuatTextTuDocx(Path path) {
        StringBuilder sb = new StringBuilder();
        try (InputStream is = Files.newInputStream(path);
             ZipInputStream zis = new ZipInputStream(is)) {
            ZipEntry entry;
            while ((entry = zis.getNextEntry()) != null) {
                if ("word/document.xml".equalsIgnoreCase(entry.getName())) {
                    String xml = new String(zis.readAllBytes(), StandardCharsets.UTF_8);
                    xml = xml.replaceAll("</w:p>", "\n");
                    String text = xml.replaceAll("<[^>]+>", " ");
                    text = text.replaceAll("[ \\t]+", " ").trim();
                    sb.append(text);
                    break;
                }
            }
        } catch (Exception e) {
            log.warn("Lỗi đọc văn bản docx: {}", e.getMessage());
        }
        return sb.toString();
    }

    private String trichXuatTextTuXlsx(Path path) {
        StringBuilder sb = new StringBuilder();
        try (InputStream is = Files.newInputStream(path);
             ZipInputStream zis = new ZipInputStream(is)) {
            ZipEntry entry;
            while ((entry = zis.getNextEntry()) != null) {
                if (entry.getName().startsWith("xl/") && entry.getName().endsWith(".xml")) {
                    String xml = new String(zis.readAllBytes(), StandardCharsets.UTF_8);
                    xml = xml.replaceAll("</row>", "\n");
                    String text = xml.replaceAll("<[^>]+>", " ");
                    text = text.replaceAll("[ \\t]+", " ").trim();
                    if (!text.isBlank()) {
                        sb.append(text).append("\n");
                    }
                }
            }
        } catch (Exception e) {
            log.warn("Lỗi đọc bảng tính xlsx: {}", e.getMessage());
        }
        return sb.toString();
    }

    private String trichXuatTextTuZip(Path path) {
        StringBuilder sb = new StringBuilder();
        Set<String> duoiCode = Set.of(
                ".java", ".py", ".js", ".jsx", ".ts", ".tsx", ".c", ".cpp", ".h", 
                ".html", ".css", ".sql", ".txt", ".json", ".md", ".php", ".cs"
        );
        try (InputStream is = Files.newInputStream(path);
             ZipInputStream zis = new ZipInputStream(is)) {
            ZipEntry entry;
            int count = 0;
            while ((entry = zis.getNextEntry()) != null && count < 20) {
                String name = entry.getName().toLowerCase();
                boolean isCode = duoiCode.stream().anyMatch(name::endsWith);
                if (isCode && !name.contains("__macosx") && !name.contains("node_modules")) {
                    byte[] bytes = zis.readAllBytes();
                    String code = new String(bytes, StandardCharsets.UTF_8);
                    sb.append("=== File: ").append(entry.getName()).append(" ===\n");
                    sb.append(code.length() > 3000 ? code.substring(0, 3000) + "\n...[cắt bớt]..." : code);
                    sb.append("\n\n");
                    count++;
                }
            }
        } catch (Exception e) {
            log.warn("Lỗi đọc tệp nén zip: {}", e.getMessage());
        }
        return sb.toString();
    }
}
