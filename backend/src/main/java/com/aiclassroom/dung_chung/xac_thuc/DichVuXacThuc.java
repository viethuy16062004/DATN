package com.aiclassroom.dung_chung.xac_thuc;

import com.aiclassroom.dung_chung.cau_hinh.TienIchJwt;
import com.aiclassroom.dung_chung.ngoai_le.NgoaiLeKhongHopLe;
import com.aiclassroom.dung_chung.nguoi_dung.NguoiDung;
import com.aiclassroom.dung_chung.nguoi_dung.NguoiDungRepository;
import com.aiclassroom.dung_chung.nguoi_dung.VaiTro;
import lombok.RequiredArgsConstructor;
import org.springframework.security.authentication.AuthenticationManager;
import org.springframework.security.authentication.UsernamePasswordAuthenticationToken;
import org.springframework.security.core.Authentication;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

@Service
@RequiredArgsConstructor
public class DichVuXacThuc {

    private final NguoiDungRepository nguoiDungRepository;
    private final PasswordEncoder passwordEncoder;
    private final AuthenticationManager authenticationManager;
    private final TienIchJwt tienIchJwt;

    @Transactional
    public XacThucPhanHoi dangKy(DangKyYeuCau yeuCau) {
        String email = yeuCau.getEmail().trim().toLowerCase();
        java.util.Optional<NguoiDung> existingOpt = nguoiDungRepository.findByEmail(email);
        NguoiDung nguoiDung;

        if (existingOpt.isPresent()) {
            NguoiDung existing = existingOpt.get();
            // Nếu tài khoản sinh viên đã được giáo viên thêm trước vào danh sách quản lý
            if (existing.getVaiTro() == VaiTro.SINH_VIEN && yeuCau.getVaiTro() == VaiTro.SINH_VIEN) {
                existing.setMatKhau(passwordEncoder.encode(yeuCau.getMatKhau()));
                if (yeuCau.getHoTen() != null && !yeuCau.getHoTen().trim().isEmpty()) {
                    existing.setHoTen(yeuCau.getHoTen().trim());
                }
                if (yeuCau.getSoDienThoai() != null && !yeuCau.getSoDienThoai().trim().isEmpty()) {
                    existing.setSoDienThoai(yeuCau.getSoDienThoai().trim());
                }
                nguoiDung = nguoiDungRepository.save(existing);
            } else {
                throw new NgoaiLeKhongHopLe("Email nay da duoc su dung");
            }
        } else {
            nguoiDung = NguoiDung.builder()
                    .email(email)
                    .matKhau(passwordEncoder.encode(yeuCau.getMatKhau()))
                    .hoTen(yeuCau.getHoTen())
                    .vaiTro(yeuCau.getVaiTro())
                    .soDienThoai(yeuCau.getSoDienThoai())
                    .build();
            nguoiDung = nguoiDungRepository.save(nguoiDung);
        }

        String token = tienIchJwt.taoToken(
                nguoiDung.getEmail(),
                nguoiDung.getVaiTro().name(),
                nguoiDung.getId(),
                nguoiDung.getHoTen()
        );

        return XacThucPhanHoi.builder()
                .token(token)
                .id(nguoiDung.getId())
                .email(nguoiDung.getEmail())
                .hoTen(nguoiDung.getHoTen())
                .vaiTro(nguoiDung.getVaiTro())
                .anhDaiDien(nguoiDung.getAnhDaiDien())
                .soDienThoai(nguoiDung.getSoDienThoai())
                .gioiTinh(nguoiDung.getGioiTinh())
                .build();
    }

    public XacThucPhanHoi dangNhap(DangNhapYeuCau yeuCau) {
        Authentication authentication = authenticationManager.authenticate(
                new UsernamePasswordAuthenticationToken(yeuCau.getEmail(), yeuCau.getMatKhau())
        );

        NguoiDung nguoiDung = nguoiDungRepository.findByEmail(yeuCau.getEmail())
                .orElseThrow(() -> new NgoaiLeKhongHopLe("Tai khoan khong ton tai"));

        String token = tienIchJwt.taoToken(
                nguoiDung.getEmail(),
                nguoiDung.getVaiTro().name(),
                nguoiDung.getId(),
                nguoiDung.getHoTen()
        );

        return XacThucPhanHoi.builder()
                .token(token)
                .id(nguoiDung.getId())
                .email(nguoiDung.getEmail())
                .hoTen(nguoiDung.getHoTen())
                .vaiTro(nguoiDung.getVaiTro())
                .anhDaiDien(nguoiDung.getAnhDaiDien())
                .soDienThoai(nguoiDung.getSoDienThoai())
                .gioiTinh(nguoiDung.getGioiTinh())
                .build();
    }

    @Transactional
    public XacThucPhanHoi dangNhapGoogle(String accessToken, String credential) {
        if ((accessToken == null || accessToken.isBlank()) && (credential == null || credential.isBlank())) {
            throw new NgoaiLeKhongHopLe("Thiếu mã xác thực Google");
        }

        String email = null;
        String hoTen = null;
        String anhDaiDien = null;

        try {
            org.springframework.web.client.RestTemplate restTemplate = new org.springframework.web.client.RestTemplate();
            org.springframework.http.ResponseEntity<java.util.Map> response;
            if (accessToken != null && !accessToken.isBlank()) {
                org.springframework.http.HttpHeaders headers = new org.springframework.http.HttpHeaders();
                headers.setBearerAuth(accessToken.trim());
                org.springframework.http.HttpEntity<Void> entity = new org.springframework.http.HttpEntity<>(headers);
                response = restTemplate.exchange(
                        "https://www.googleapis.com/oauth2/v3/userinfo",
                        org.springframework.http.HttpMethod.GET,
                        entity,
                        java.util.Map.class
                );
            } else {
                String url = "https://oauth2.googleapis.com/tokeninfo?id_token=" + java.net.URLEncoder.encode(credential.trim(), java.nio.charset.StandardCharsets.UTF_8);
                response = restTemplate.getForEntity(url, java.util.Map.class);
            }

            java.util.Map body = response.getBody();
            if (body != null) {
                Object emObj = body.get("email");
                Object nameObj = body.get("name");
                Object picObj = body.get("picture");
                if (emObj != null) email = emObj.toString().trim().toLowerCase();
                if (nameObj != null) hoTen = nameObj.toString().trim();
                if (picObj != null) anhDaiDien = picObj.toString().trim();
            }
        } catch (Exception e) {
            throw new NgoaiLeKhongHopLe("Không thể xác thực tài khoản Google: " + e.getMessage());
        }

        if (email == null || email.isBlank()) {
            throw new NgoaiLeKhongHopLe("Không lấy được email từ tài khoản Google");
        }

        if (!email.matches("^[^@]+@[^@]+\\.edu(\\.[a-z]{2,})?$")) {
            throw new NgoaiLeKhongHopLe("Chỉ cho phép đăng nhập bằng email giáo dục (.edu hoặc .edu.vn). Email " + email + " không hợp lệ.");
        }

        final String finalEmail = email;
        final String finalHoTen = (hoTen != null && !hoTen.isBlank()) ? hoTen : email.split("@")[0];
        final String finalAnh = anhDaiDien;

        NguoiDung nguoiDung = nguoiDungRepository.findByEmail(finalEmail).orElseGet(() -> {
            NguoiDung moi = NguoiDung.builder()
                    .email(finalEmail)
                    .matKhau(passwordEncoder.encode(java.util.UUID.randomUUID().toString()))
                    .hoTen(finalHoTen)
                    .vaiTro(VaiTro.SINH_VIEN)
                    .anhDaiDien(finalAnh)
                    .build();
            return nguoiDungRepository.save(moi);
        });

        String token = tienIchJwt.taoToken(
                nguoiDung.getEmail(),
                nguoiDung.getVaiTro().name(),
                nguoiDung.getId(),
                nguoiDung.getHoTen()
        );

        return XacThucPhanHoi.builder()
                .token(token)
                .id(nguoiDung.getId())
                .email(nguoiDung.getEmail())
                .hoTen(nguoiDung.getHoTen())
                .vaiTro(nguoiDung.getVaiTro())
                .anhDaiDien(nguoiDung.getAnhDaiDien())
                .soDienThoai(nguoiDung.getSoDienThoai())
                .gioiTinh(nguoiDung.getGioiTinh())
                .build();
    }
}
