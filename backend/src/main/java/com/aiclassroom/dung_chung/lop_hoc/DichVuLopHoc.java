package com.aiclassroom.dung_chung.lop_hoc;

import com.aiclassroom.dung_chung.bai_tap.BaiTapRepository;
import com.aiclassroom.dung_chung.cau_hinh.TienIchNguoiDung;
import com.aiclassroom.dung_chung.ngoai_le.NgoaiLeKhongCoQuyen;
import com.aiclassroom.dung_chung.ngoai_le.NgoaiLeKhongHopLe;
import com.aiclassroom.dung_chung.ngoai_le.NgoaiLeKhongTimThay;
import com.aiclassroom.dung_chung.nguoi_dung.NguoiDung;
import com.aiclassroom.dung_chung.nguoi_dung.VaiTro;
import com.aiclassroom.dung_chung.tien_do.TienDo;
import com.aiclassroom.dung_chung.tien_do.TienDoRepository;
import com.aiclassroom.giang_vien.quan_ly_sinh_vien.SinhVienGiaoVienRepository;
import lombok.RequiredArgsConstructor;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import com.aiclassroom.dung_chung.nguoi_dung.NguoiDungRepository;
import com.aiclassroom.dung_chung.thong_bao.ThongBao;
import com.aiclassroom.dung_chung.thong_bao.ThongBaoRepository;
import com.aiclassroom.giang_vien.quan_ly_sinh_vien.SinhVienGiaoVien;
import org.springframework.security.crypto.password.PasswordEncoder;

import java.security.SecureRandom;
import java.util.*;
import java.util.stream.Collectors;

@Service
@RequiredArgsConstructor
public class DichVuLopHoc {

    private final LopHocRepository lopHocRepository;
    private final ThanhVienLopRepository thanhVienLopRepository;
    private final BaiTapRepository baiTapRepository;
    private final TienDoRepository tienDoRepository;
    private final SinhVienGiaoVienRepository sinhVienGiaoVienRepository;
    private final NguoiDungRepository nguoiDungRepository;
    private final ThongBaoRepository thongBaoRepository;
    private final PasswordEncoder passwordEncoder;
    private final TienIchNguoiDung tienIchNguoiDung;

    private static final String CHARACTERS = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789";
    private static final SecureRandom RANDOM = new SecureRandom();

    private String taoMaLopDuyNhat() {
        String ma;
        do {
            StringBuilder sb = new StringBuilder(6);
            for (int i = 0; i < 6; i++) {
                sb.append(CHARACTERS.charAt(RANDOM.nextInt(CHARACTERS.length())));
            }
            ma = sb.toString();
        } while (lopHocRepository.existsByMaLop(ma));
        return ma;
    }

    public List<LopHocPhanHoi> layDanhSachLopHoc() {
        NguoiDung nd = tienIchNguoiDung.layNguoiDungHienTai();
        List<LopHoc> dsLop;

        if (nd.getVaiTro() == VaiTro.ADMIN) {
            dsLop = lopHocRepository.findAll();
        } else if (nd.getVaiTro() == VaiTro.GIAO_VIEN) {
            dsLop = lopHocRepository.findByGiaoVien(nd);
        } else {
            List<ThanhVienLop> tvList = thanhVienLopRepository.findBySinhVien(nd);
            dsLop = tvList.stream().map(ThanhVienLop::getLopHoc).collect(Collectors.toList());
        }

        return dsLop.stream().map(lh -> {
            long soSv = thanhVienLopRepository.countByLopHoc(lh);
            long soBt = baiTapRepository.countByLopHoc(lh);
            return LopHocPhanHoi.tuThucThe(lh, soSv, soBt);
        }).collect(Collectors.toList());
    }

    public LopHocPhanHoi layChiTietLopHoc(Long id) {
        NguoiDung nd = tienIchNguoiDung.layNguoiDungHienTai();
        LopHoc lh = lopHocRepository.findById(id)
                .orElseThrow(() -> new NgoaiLeKhongTimThay("Khong tim thay lop hoc voi ID: " + id));

        kiemTraQuyenTruyCapLop(lh, nd);

        long soSv = thanhVienLopRepository.countByLopHoc(lh);
        long soBt = baiTapRepository.countByLopHoc(lh);
        return LopHocPhanHoi.tuThucThe(lh, soSv, soBt);
    }

    @Transactional
    public LopHocPhanHoi taoLopHoc(TaoLopHocYeuCau yeuCau) {
        NguoiDung nd = tienIchNguoiDung.layNguoiDungHienTai();
        if (nd.getVaiTro() == VaiTro.SINH_VIEN) {
            throw new NgoaiLeKhongCoQuyen("Sinh vien khong co quyen tao lop hoc");
        }

        LopHoc lh = LopHoc.builder()
                .tenLop(yeuCau.getTenLop())
                .moTa(yeuCau.getMoTa())
                .anhBia(yeuCau.getAnhBia() != null ? yeuCau.getAnhBia() : "from-blue-600 to-indigo-700")
                .maLop(taoMaLopDuyNhat())
                .giaoVien(nd)
                .choPhepMaLop(yeuCau.getChoPhepMaLop() != null ? yeuCau.getChoPhepMaLop() : true)
                .build();

        lh = lopHocRepository.save(lh);
        return LopHocPhanHoi.tuThucThe(lh, 0, 0);
    }

    @Transactional
    public LopHocPhanHoi capNhatLopHoc(Long id, CapNhatLopHocYeuCau yeuCau) {
        NguoiDung nd = tienIchNguoiDung.layNguoiDungHienTai();
        LopHoc lh = lopHocRepository.findById(id)
                .orElseThrow(() -> new NgoaiLeKhongTimThay("Khong tim thay lop hoc voi ID: " + id));

        if (nd.getVaiTro() != VaiTro.ADMIN && !lh.getGiaoVien().getId().equals(nd.getId())) {
            throw new NgoaiLeKhongCoQuyen("Ban khong co quyen cap nhat lop hoc nay");
        }

        lh.setTenLop(yeuCau.getTenLop());
        if (yeuCau.getMoTa() != null) {
            lh.setMoTa(yeuCau.getMoTa());
        }
        if (yeuCau.getAnhBia() != null) {
            lh.setAnhBia(yeuCau.getAnhBia());
        }
        if (yeuCau.getChoPhepMaLop() != null) {
            lh.setChoPhepMaLop(yeuCau.getChoPhepMaLop());
        }

        lh = lopHocRepository.save(lh);
        long soSv = thanhVienLopRepository.countByLopHoc(lh);
        long soBt = baiTapRepository.countByLopHoc(lh);
        return LopHocPhanHoi.tuThucThe(lh, soSv, soBt);
    }

    @Transactional
    public void xoaLopHoc(Long id) {
        NguoiDung nd = tienIchNguoiDung.layNguoiDungHienTai();
        LopHoc lh = lopHocRepository.findById(id)
                .orElseThrow(() -> new NgoaiLeKhongTimThay("Khong tim thay lop hoc voi ID: " + id));

        if (nd.getVaiTro() != VaiTro.ADMIN && !lh.getGiaoVien().getId().equals(nd.getId())) {
            throw new NgoaiLeKhongCoQuyen("Ban khong co quyen xoa lop hoc nay");
        }

        lopHocRepository.delete(lh);
    }

    @Transactional
    public LopHocPhanHoi thamGiaLopHoc(ThamGiaLopYeuCau yeuCau) {
        NguoiDung nd = tienIchNguoiDung.layNguoiDungHienTai();
        if (nd.getVaiTro() != VaiTro.SINH_VIEN) {
            throw new NgoaiLeKhongHopLe("Chỉ sinh viên mới có thể tham gia lớp bằng mã lớp hoặc liên kết mời");
        }

        LopHoc lh = lopHocRepository.findByMaLop(yeuCau.getMaLop().trim().toUpperCase())
                .orElseThrow(() -> new NgoaiLeKhongTimThay("Mã lớp học không hợp lệ hoặc không tồn tại"));

        if (thanhVienLopRepository.existsByLopHocAndSinhVien(lh, nd)) {
            throw new NgoaiLeKhongHopLe("Bạn đã là thành viên của lớp học này rồi");
        }

        // Kiem tra che do tham gia cua lop hoc:
        // Neu lop hoc o che do CHI GIOI HAN boi sinh vien duoc them Email:
        // TUYET DOI KHONG CHO PHEP bat ky ai tu y tham gia bang ma lop!
        boolean choPhepQuaMa = lh.getChoPhepMaLop() != null ? lh.getChoPhepMaLop() : true;
        if (!choPhepQuaMa) {
            String tenGv = (lh.getGiaoVien() != null && lh.getGiaoVien().getHoTen() != null) 
                    ? lh.getGiaoVien().getHoTen() : "giảng viên";
            throw new NgoaiLeKhongCoQuyen("Lớp học này ở chế độ riêng tư (chỉ giới hạn cho sinh viên được " + tenGv + " thêm trực tiếp bằng Email). Bạn không thể tự tham gia bằng mã lớp!");
        }

        ThanhVienLop tv = ThanhVienLop.builder()
                .lopHoc(lh)
                .sinhVien(nd)
                .build();
        thanhVienLopRepository.save(tv);

        // Khoi tao tien do cho sinh vien
        long tongBt = baiTapRepository.countByLopHoc(lh);
        TienDo td = TienDo.builder()
                .sinhVien(nd)
                .lopHoc(lh)
                .tongBaiTap((int) tongBt)
                .soBaiDaNop(0)
                .soBaiDaCham(0)
                .diemTrungBinh(0.0)
                .phanTramHoanThanh(0.0)
                .build();
        tienDoRepository.save(td);

        long soSv = thanhVienLopRepository.countByLopHoc(lh);

        // Gui thong bao cho giao vien chu lop
        if (lh.getGiaoVien() != null) {
            try {
                thongBaoRepository.save(ThongBao.builder()
                        .nguoiNhan(lh.getGiaoVien())
                        .tieuDe("Sinh viên mới vào lớp: " + lh.getTenLop())
                        .noiDung("Sinh viên " + nd.getHoTen() + " (" + nd.getEmail() + ") vừa tham gia vào lớp học \"" + lh.getTenLop() + "\".")
                        .loaiThongBao("THAM_GIA_LOP")
                        .lienKet("/giao-vien/lop/" + lh.getId())
                        .daDoc(false)
                        .build());
            } catch (Exception ignored) {
            }
        }

        // Gui thong bao cho sinh vien
        try {
            String tenGv = lh.getGiaoVien() != null ? lh.getGiaoVien().getHoTen() : "Giảng viên";
            thongBaoRepository.save(ThongBao.builder()
                    .nguoiNhan(nd)
                    .tieuDe("Tham gia lớp học thành công!")
                    .noiDung("Bạn đã tham gia thành công vào lớp học \"" + lh.getTenLop() + "\" của giảng viên " + tenGv + ".")
                    .loaiThongBao("THAM_GIA_LOP")
                    .lienKet("/sinh-vien/lop/" + lh.getId())
                    .daDoc(false)
                    .build());
        } catch (Exception ignored) {
        }

        return LopHocPhanHoi.tuThucThe(lh, soSv, tongBt);
    }

    public LopHocMoiPhanHoi layThongTinLopTheoMa(String maLop) {
        NguoiDung nd = tienIchNguoiDung.layNguoiDungHienTai();
        LopHoc lh = lopHocRepository.findByMaLop(maLop.trim().toUpperCase())
                .orElseThrow(() -> new NgoaiLeKhongTimThay("Không tìm thấy lớp học với mã: " + maLop));

        boolean daThamGia = thanhVienLopRepository.existsByLopHocAndSinhVien(lh, nd);
        boolean choPhepQuaMa = lh.getChoPhepMaLop() != null ? lh.getChoPhepMaLop() : true;
        boolean thuocDanhSach = choPhepQuaMa;

        long soSv = thanhVienLopRepository.countByLopHoc(lh);
        long soBt = baiTapRepository.countByLopHoc(lh);

        return LopHocMoiPhanHoi.builder()
                .id(lh.getId())
                .tenLop(lh.getTenLop())
                .moTa(lh.getMoTa())
                .maLop(lh.getMaLop())
                .anhBia(lh.getAnhBia())
                .tenGiaoVien(lh.getGiaoVien() != null ? lh.getGiaoVien().getHoTen() : "Chưa cập nhật")
                .emailGiaoVien(lh.getGiaoVien() != null ? lh.getGiaoVien().getEmail() : "")
                .soSinhVien(soSv)
                .soBaiTap(soBt)
                .daThamGia(daThamGia)
                .thuocDanhSachQuanLy(thuocDanhSach)
                .choPhepMaLop(choPhepQuaMa)
                .build();
    }

    public List<ThanhVienLopPhanHoi> layDanhSachThanhVien(Long lopHocId) {
        NguoiDung nd = tienIchNguoiDung.layNguoiDungHienTai();
        LopHoc lh = lopHocRepository.findById(lopHocId)
                .orElseThrow(() -> new NgoaiLeKhongTimThay("Khong tim thay lop hoc voi ID: " + lopHocId));

        kiemTraQuyenTruyCapLop(lh, nd);

        return thanhVienLopRepository.findByLopHoc(lh).stream()
                .map(ThanhVienLopPhanHoi::tuThucThe)
                .collect(Collectors.toList());
    }

    @Transactional
    public void xoaThanhVien(Long lopHocId, Long sinhVienId) {
        NguoiDung nd = tienIchNguoiDung.layNguoiDungHienTai();
        LopHoc lh = lopHocRepository.findById(lopHocId)
                .orElseThrow(() -> new NgoaiLeKhongTimThay("Khong tim thay lop hoc voi ID: " + lopHocId));

        boolean laChuLop = lh.getGiaoVien() != null && lh.getGiaoVien().getId().equals(nd.getId());
        boolean laChinhMinh = nd.getId().equals(sinhVienId);
        if (nd.getVaiTro() != VaiTro.ADMIN && !laChuLop && !laChinhMinh) {
            throw new NgoaiLeKhongCoQuyen("Ban khong co quyen xoa thanh vien khoi lop hoc nay");
        }

        ThanhVienLop tv = thanhVienLopRepository.findByLopHocId(lopHocId).stream()
                .filter(t -> t.getSinhVien() != null && t.getSinhVien().getId().equals(sinhVienId))
                .findFirst()
                .orElseThrow(() -> new NgoaiLeKhongTimThay("Sinh vien khong co trong lop hoc"));

        thanhVienLopRepository.delete(tv);
        NguoiDung svBiXoa = tv.getSinhVien();
        if (svBiXoa != null) {
            try {
                tienDoRepository.findBySinhVienAndLopHoc(svBiXoa, lh).ifPresent(tienDoRepository::delete);
            } catch (Exception ignored) {
            }
        }
    }

    @Transactional
    public void roiLopHoc(Long lopHocId) {
        NguoiDung nd = tienIchNguoiDung.layNguoiDungHienTai();
        LopHoc lh = lopHocRepository.findById(lopHocId)
                .orElseThrow(() -> new NgoaiLeKhongTimThay("Không tìm thấy lớp học với ID: " + lopHocId));

        ThanhVienLop tv = thanhVienLopRepository.findByLopHocAndSinhVien(lh, nd)
                .orElseGet(() -> thanhVienLopRepository.findByLopHocId(lopHocId).stream()
                        .filter(t -> t.getSinhVien() != null && t.getSinhVien().getId().equals(nd.getId()))
                        .findFirst()
                        .orElseThrow(() -> new NgoaiLeKhongHopLe("Bạn hiện không phải là thành viên của lớp học này")));

        thanhVienLopRepository.delete(tv);
        try {
            tienDoRepository.findBySinhVienAndLopHoc(nd, lh).ifPresent(tienDoRepository::delete);
        } catch (Exception ignored) {
        }

        // Gui thong bao cho giao vien chu lop
        if (lh.getGiaoVien() != null) {
            try {
                thongBaoRepository.save(ThongBao.builder()
                        .nguoiNhan(lh.getGiaoVien())
                        .tieuDe("Sinh viên đã rời lớp: " + lh.getTenLop())
                        .noiDung("Sinh viên " + nd.getHoTen() + " (" + nd.getEmail() + ") đã rời khỏi lớp học \"" + lh.getTenLop() + "\".")
                        .loaiThongBao("ROI_LOP")
                        .lienKet("/giao-vien/lop/" + lh.getId())
                        .daDoc(false)
                        .build());
            } catch (Exception ignored) {
            }
        }

        // Gui thong bao cho sinh vien
        try {
            thongBaoRepository.save(ThongBao.builder()
                    .nguoiNhan(nd)
                    .tieuDe("Đã rời khỏi lớp học")
                    .noiDung("Bạn đã rời khỏi lớp học \"" + lh.getTenLop() + "\". Bạn có thể tham gia lại bất cứ lúc nào qua mã lớp.")
                    .loaiThongBao("ROI_LOP")
                    .lienKet("/sinh-vien")
                    .daDoc(false)
                    .build());
        } catch (Exception ignored) {
        }
    }

    @Transactional
    public KetQuaThemSinhVienVaoLopPhanHoi themSinhVienVaoLop(Long lopHocId, ThemSinhVienVaoLopYeuCau yeuCau) {
        NguoiDung nd = tienIchNguoiDung.layNguoiDungHienTai();
        LopHoc lh = lopHocRepository.findById(lopHocId)
                .orElseThrow(() -> new NgoaiLeKhongTimThay("Khong tim thay lop hoc voi ID: " + lopHocId));

        if (nd.getVaiTro() != VaiTro.ADMIN && !lh.getGiaoVien().getId().equals(nd.getId())) {
            throw new NgoaiLeKhongCoQuyen("Ban khong co quyen them sinh vien vao lop hoc nay");
        }

        NguoiDung gv = lh.getGiaoVien();
        List<NguoiDung> danhSachThem = new ArrayList<>();
        Set<String> emailDaXuLy = new HashSet<>();
        List<KetQuaThemSinhVienVaoLopPhanHoi.ChiTietKetQua> chiTietList = new ArrayList<>();
        int thanhCong = 0;
        int daTonTai = 0;
        int loi = 0;

        // 1. Xu ly them theo danh sach ID sinh vien (chon tu danh sach quan ly)
        if (yeuCau.getSinhVienIds() != null) {
            for (Long svId : yeuCau.getSinhVienIds()) {
                if (svId == null) continue;
                Optional<NguoiDung> optSv = nguoiDungRepository.findById(svId);
                if (optSv.isPresent()) {
                    NguoiDung sv = optSv.get();
                    String email = sv.getEmail().toLowerCase();
                    if (!emailDaXuLy.contains(email)) {
                        emailDaXuLy.add(email);
                        danhSachThem.add(sv);
                    }
                }
            }
        }

        // 2. Xu ly them theo danh sach Email (nhap / dan / import file)
        if (yeuCau.getEmails() != null) {
            for (String rawEmail : yeuCau.getEmails()) {
                if (rawEmail == null || rawEmail.trim().isEmpty()) continue;
                String email = rawEmail.trim().toLowerCase();
                if (emailDaXuLy.contains(email)) continue;
                emailDaXuLy.add(email);

                try {
                    Optional<NguoiDung> optSv = nguoiDungRepository.findByEmail(email);
                    NguoiDung sv;
                    if (optSv.isPresent()) {
                        sv = optSv.get();
                        if (sv.getVaiTro() != VaiTro.SINH_VIEN) {
                            loi++;
                            chiTietList.add(KetQuaThemSinhVienVaoLopPhanHoi.ChiTietKetQua.builder()
                                    .email(email)
                                    .hoTen(sv.getHoTen())
                                    .trangThai("LOI")
                                    .thongBao("Tai khoan nay co vai tro " + sv.getVaiTro() + ", khong phai sinh vien")
                                    .build());
                            continue;
                        }
                    } else {
                        // Tu dong tao tai khoan sinh vien voi mat khau mac dinh 123456
                        String hoTenMacDinh = email.split("@")[0];
                        sv = NguoiDung.builder()
                                .email(email)
                                .matKhau(passwordEncoder.encode("123456"))
                                .hoTen(hoTenMacDinh)
                                .vaiTro(VaiTro.SINH_VIEN)
                                .build();
                        sv = nguoiDungRepository.save(sv);
                    }
                    danhSachThem.add(sv);
                } catch (Exception e) {
                    loi++;
                    chiTietList.add(KetQuaThemSinhVienVaoLopPhanHoi.ChiTietKetQua.builder()
                            .email(email)
                            .hoTen(email)
                            .trangThai("LOI")
                            .thongBao("Loi tao tai khoan: " + e.getMessage())
                            .build());
                }
            }
        }

        long tongBt = baiTapRepository.countByLopHoc(lh);
        String tenGv = (gv != null && gv.getHoTen() != null) ? gv.getHoTen() : "Giang vien";

        for (NguoiDung sv : danhSachThem) {
            String email = sv.getEmail();
            String hoTen = sv.getHoTen() != null ? sv.getHoTen() : email;

            try {
                // Dong thoi them vao danh sach quan ly rieng cua giao vien neu chua co
                if (gv != null && !sinhVienGiaoVienRepository.existsByGiaoVienAndSinhVien(gv, sv)) {
                    SinhVienGiaoVien svgv = SinhVienGiaoVien.builder()
                            .giaoVien(gv)
                            .sinhVien(sv)
                            .ghiChu(yeuCau.getGhiChu() != null ? yeuCau.getGhiChu().trim() : ("Them tu lop " + lh.getTenLop()))
                            .build();
                    sinhVienGiaoVienRepository.save(svgv);
                }

                // Kiem tra neu da o trong lop
                if (thanhVienLopRepository.existsByLopHocAndSinhVien(lh, sv)) {
                    daTonTai++;
                    chiTietList.add(KetQuaThemSinhVienVaoLopPhanHoi.ChiTietKetQua.builder()
                            .email(email)
                            .hoTen(hoTen)
                            .trangThai("DA_TON_TAI")
                            .thongBao("Sinh vien da la thanh vien cua lop hoc")
                            .build());
                    continue;
                }

                // Them thanh vien lop
                ThanhVienLop tv = ThanhVienLop.builder()
                        .lopHoc(lh)
                        .sinhVien(sv)
                        .build();
                thanhVienLopRepository.save(tv);

                // Khoi tao tien do hoc tap
                TienDo td = TienDo.builder()
                        .sinhVien(sv)
                        .lopHoc(lh)
                        .tongBaiTap((int) tongBt)
                        .soBaiDaNop(0)
                        .soBaiDaCham(0)
                        .diemTrungBinh(0.0)
                        .phanTramHoanThanh(0.0)
                        .build();
                tienDoRepository.save(td);

                // Truc tiep gui thong bao cho sinh vien de vao lop
                thongBaoRepository.save(ThongBao.builder()
                        .nguoiNhan(sv)
                        .tieuDe("Lời mời tham gia lớp: " + lh.getTenLop())
                        .noiDung("Giảng viên " + tenGv + " đã mời bạn vào lớp \"" + lh.getTenLop() + "\" (Mã: " + lh.getMaLop() + "). Nhấp vào đây để xác nhận tham gia lớp học ngay!")
                        .loaiThongBao("MOI_VAO_LOP")
                        .lienKet("/sinh-vien/lop/" + lh.getId())
                        .daDoc(false)
                        .build());

                thanhCong++;
                chiTietList.add(KetQuaThemSinhVienVaoLopPhanHoi.ChiTietKetQua.builder()
                        .email(email)
                        .hoTen(hoTen)
                        .trangThai("THANH_CONG")
                        .thongBao("Da them vao lop va gui thong bao truc tiep")
                        .build());

            } catch (Exception e) {
                loi++;
                chiTietList.add(KetQuaThemSinhVienVaoLopPhanHoi.ChiTietKetQua.builder()
                        .email(email)
                        .hoTen(hoTen)
                        .trangThai("LOI")
                        .thongBao("Loi them vao lop: " + e.getMessage())
                        .build());
            }
        }

        return KetQuaThemSinhVienVaoLopPhanHoi.builder()
                .tongSo(emailDaXuLy.size())
                .thanhCong(thanhCong)
                .daTonTai(daTonTai)
                .loi(loi)
                .chiTiet(chiTietList)
                .build();
    }

    private void kiemTraQuyenTruyCapLop(LopHoc lh, NguoiDung nd) {
        if (nd.getVaiTro() == VaiTro.ADMIN) return;
        if (nd.getVaiTro() == VaiTro.GIAO_VIEN && lh.getGiaoVien().getId().equals(nd.getId())) return;
        if (nd.getVaiTro() == VaiTro.SINH_VIEN && thanhVienLopRepository.existsByLopHocAndSinhVien(lh, nd)) return;

        throw new NgoaiLeKhongCoQuyen("Ban khong co quyen truy cap lop hoc nay");
    }
}
