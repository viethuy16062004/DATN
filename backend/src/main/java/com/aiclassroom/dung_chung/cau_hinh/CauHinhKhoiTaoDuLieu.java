package com.aiclassroom.dung_chung.cau_hinh;

import com.aiclassroom.dung_chung.nguoi_dung.NguoiDung;
import com.aiclassroom.dung_chung.nguoi_dung.NguoiDungRepository;
import com.aiclassroom.dung_chung.nguoi_dung.VaiTro;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.boot.CommandLineRunner;
import org.springframework.context.annotation.Configuration;
import org.springframework.security.crypto.password.PasswordEncoder;

@Configuration
@RequiredArgsConstructor
@Slf4j
public class CauHinhKhoiTaoDuLieu implements CommandLineRunner {

    private final NguoiDungRepository nguoiDungRepository;
    private final PasswordEncoder passwordEncoder;

    @Override
    public void run(String... args) {
        if (nguoiDungRepository.count() == 0) {
            log.info("Khoi tao tai khoan Quan tri vien mac dinh (khong tao du lieu mau lop hoc / bai tap)...");
            nguoiDungRepository.save(NguoiDung.builder()
                    .email("admin@aiclassroom.edu.vn")
                    .matKhau(passwordEncoder.encode("123456"))
                    .hoTen("Quản trị viên Hệ thống")
                    .soDienThoai("0901234567")
                    .vaiTro(VaiTro.ADMIN)
                    .build());
        }
    }
}
