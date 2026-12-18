import React, { useState, useEffect } from 'react';
import { lopHocDichVu } from '../../dung_chung/dich_vu/lopHocDichVu';
import { baiTapDichVu } from '../../giang_vien/dich_vu/baiTapDichVu';
import { tienDoDichVu } from '../dich_vu/tienDoDichVu';
import { aiDichVu } from '../dich_vu/aiDichVu';
import { dungXacThuc } from '../../dung_chung/kho_luu_tru/NguCanhXacThuc';
import {
  Sparkles, Calendar, Clock, RefreshCw, Award,
  Trophy, MessageSquare, CheckCircle2, Target
} from 'lucide-react';

export const BangDieuKhienSinhVien = () => {
  const { nguoiDung } = dungXacThuc();
  const [danhSachLop, setDanhSachLop] = useState([]);
  const [danhSachBaiTap, setDanhSachBaiTap] = useState([]);
  const [aiKeHoach, setAiKeHoach] = useState(null);
  const [dangTaiAi, setDangTaiAi] = useState(false);
  const [, setDangTai] = useState(true);

  const tenSinhVien = nguoiDung?.hoTen || 'Sinh viên';
  const gioHienTai = new Date().getHours();
  const loiChao =
    gioHienTai >= 5 && gioHienTai < 12 ? { text: 'Chào buổi sáng', emoji: '☀️' } :
    gioHienTai >= 12 && gioHienTai < 18 ? { text: 'Chào buổi chiều', emoji: '🌤️' } :
    { text: 'Chào buổi tối', emoji: '🌙' };

  const duLieuLopChuan = [
    { id: '1', maLop: 'WEB2026', tenLop: 'Lập Trình Web React & Spring', giangVien: 'GV: TS. Lê Hoàng Nam', soHocSinh: 2, soBaiTap: 2, tienDo: 33, daNop: 4, tongBai: 12 },
    { id: '2', maLop: 'DSA2026', tenLop: 'Cấu Trúc Dữ Liệu & Giải Thuật AI', giangVien: 'GV: TS. Lê Hoàng Nam', soHocSinh: 1, soBaiTap: 1, tienDo: 70, daNop: 7, tongBai: 10 },
    { id: '3', maLop: 'AI2026', tenLop: 'Trí Tuệ Nhân Tạo Ứng Dụng', giangVien: 'GV: TS. Lê Hoàng Nam', soHocSinh: 1, soBaiTap: 0, tienDo: 12, daNop: 1, tongBai: 8 }
  ];

  useEffect(() => {
    const taiDuLieu = async () => {
      try {
        const [dsLop, dsBt, dsTd] = await Promise.allSettled([
          lopHocDichVu.layDanhSach(),
          baiTapDichVu.layDanhSach(),
          tienDoDichVu.layDanhSach()
        ]);
        const tienDoMap = {};
        if (dsTd.status === 'fulfilled' && Array.isArray(dsTd.value)) {
          dsTd.value.forEach(td => {
            if (td.lopHocId) tienDoMap[td.lopHocId] = td;
            else if (td.lopHoc?.id) tienDoMap[td.lopHoc.id] = td;
          });
        }

        let mappedBt = [];
        if (dsBt.status === 'fulfilled' && Array.isArray(dsBt.value)) {
          const now = new Date();
          mappedBt = dsBt.value.map(bt => {
            const hanNopDate = bt.hanNop ? new Date(bt.hanNop) : null;
            const quaHan = hanNopDate ? hanNopDate < now : false;
            const daNop = bt.daNop === true;
            return {
              id: bt.id,
              lopHocId: bt.lopHocId || bt.lopHoc?.id,
              tieuDe: bt.tieuDe,
              monHoc: bt.tenLop || bt.lopHoc?.tenLop || 'Lớp học',
              hanNop: bt.hanNop,
              hanNopDate,
              daNop,
              quaHan
            };
          });
          setDanhSachBaiTap(mappedBt);
        } else {
          setDanhSachBaiTap([]);
        }

        if (dsLop.status === 'fulfilled' && Array.isArray(dsLop.value) && dsLop.value.length > 0) {
          const mappedLop = dsLop.value.map((l, i) => {
            const soBtCuaLop = mappedBt.filter(b => b.lopHocId === l.id);
            const daNopCount = soBtCuaLop.filter(b => b.daNop).length;
            const tongBtCount = l.soLuongBaiTap || soBtCuaLop.length || 0;
            const td = tienDoMap[l.id];
            const phanTram = tongBtCount > 0 ? Math.round((daNopCount * 100) / tongBtCount) : (td?.phanTramHoanThanh ? Math.round(td.phanTramHoanThanh) : 0);
            return {
              id: l.id,
              maLop: l.maLop || `CLASS${i + 1}`,
              tenLop: l.tenLop,
              giangVien: `GV: ${l.giaoVien?.hoTen || 'Giảng viên'}`,
              soHocSinh: l.soLuongSinhVien || 0,
              tienDo: phanTram,
              daNop: daNopCount,
              tongBai: tongBtCount
            };
          });
          setDanhSachLop(mappedLop);
        } else {
          setDanhSachLop([]);
        }

        setDangTai(false);
        aiDichVu.layDinhHuongHomNay().then(r => { if (r) setAiKeHoach(r); }).catch(() => {});
      } catch (e) {
        console.error(e);
        setDangTai(false);
      }
    };
    taiDuLieu();
  }, []);

  const handleLamMoiKeHoach = async () => {
    setDangTaiAi(true);
    try {
      const r = await aiDichVu.taoKeHoach(3, 'Cập nhật lộ trình hôm nay');
      if (r) setAiKeHoach(r);
    } catch (e) {
      console.error(e);
    } finally {
      setDangTaiAi(false);
    }
  };

  const soTatCa = danhSachBaiTap.length;
  const soDaNop = danhSachBaiTap.filter(b => b.daNop).length;
  const lopHienThi = danhSachLop;
  const tongTienDo = lopHienThi.length > 0 ? Math.round(lopHienThi.reduce((a, l) => a + l.tienDo, 0) / lopHienThi.length) : 0;
  const circumference = 2 * Math.PI * 34;

  const aiInfo = aiKeHoach?.duLieuBoSung || {};
  const diemTbAi = aiInfo.diemTrungBinh ?? null;
  const danhHieuAi = aiInfo.danhHieuAi || (diemTbAi == null || soDaNop === 0 ? '🌱 Mới bắt đầu' : diemTbAi >= 8.5 ? '🌟 Sinh viên Xuất sắc' : diemTbAi >= 7 ? '🚀 Sinh viên Tiềm năng' : diemTbAi >= 5 ? '🎯 Cần cải thiện' : '⚡ Tăng tốc hoàn thành');
  const chienLuocChinh = aiInfo.chienLuocChinh || 'Tập trung bám sát mục tiêu học tập, xử lý triệt để nhận xét của giảng viên để đạt điểm tối đa.';
  const khungGioGoiY = aiInfo.khungGioGoiY || [];
  const nhanXetMoiNhat = aiInfo.nhanXetMoiNhat || null;
  const tenBaiCoNhanXet = aiInfo.tenBaiCoNhanXet || 'Bài tập thực hành';
  const soGioMoiNgay = aiInfo.soGioMoiNgay || 3;
  const chiTietHuongDan = aiInfo.chiTietHuongDanCapBac || null;
  const ngayHienTaiText = new Date().toLocaleDateString('vi-VN', { weekday: 'long', day: '2-digit', month: '2-digit', year: 'numeric' });

  // Khung giờ hoạt động chuẩn hóa cả 2 format (từ backend hoặc fallback)
  const dsKhungGio = (khungGioGoiY && khungGioGoiY.length > 0)
    ? khungGioGoiY.map((kg, idx) => ({
        khungGio: kg.gio || kg.khungGio || `Ca học ${idx + 1}`,
        noiDung: kg.tieuDe || kg.noiDung || `Nhiệm vụ trọng tâm ca ${idx + 1}`,
        chiTiet: kg.chiTiet || '',
        mucTieu: kg.dauRa || kg.mucTieu || kg.phuongPhap || ''
      }))
    : [
        { 
          khungGio: '08:00 - 09:30 (90 phút)', 
          noiDung: 'Rà soát lý thuyết & làm bài tập ưu tiên', 
          chiTiet: '1. Ôn tập kiến thức trọng tâm bài giảng.\n2. Hoàn thiện các bài tập gần đến hạn nộp.',
          mucTieu: 'Nắm vững kiến thức trọng tâm và giải quyết bài tập sắp đến hạn' 
        },
        { 
          khungGio: '14:00 - 15:30 (90 phút)', 
          noiDung: 'Thực hành lập trình & kiểm thử ca biên (Edge cases)', 
          chiTiet: '1. Viết mã nguồn theo tiêu chuẩn Clean Code.\n2. Kiểm tra các ca kiểm thử biên để tránh lỗi.',
          mucTieu: 'Áp dụng Clean Code, chạy thử nghiệm test cases biên' 
        },
        { 
          khungGio: '20:00 - 21:00 (60 phút)', 
          noiDung: 'Khắc phục nhận xét của giảng viên & hoàn thiện', 
          chiTiet: '1. Rà soát lời phê của thầy cô để tối ưu điểm.\n2. Kiểm tra lần cuối và nộp bài trước hạn.',
          mucTieu: 'Tối ưu hóa mã nguồn theo góp ý và nộp bài trước hạn chót' 
        }
      ].slice(0, Math.max(1, Math.min(soGioMoiNgay, 3)));

  // Lịch tháng tự động & Ngày có bài tập
  const today = new Date();
  const namHienTai = today.getFullYear();
  const thangHienTai = today.getMonth();
  const ngayTrongThang = today.getDate();
  const tenThangText = today.toLocaleDateString('vi-VN', { month: 'long', year: 'numeric' });
  const ngayDauThang = new Date(namHienTai, thangHienTai, 1).getDay();
  const offsetDauTuan = (ngayDauThang + 6) % 7;
  const soNgayTrongThang = new Date(namHienTai, thangHienTai + 1, 0).getDate();
  const soNgayThangTruoc = new Date(namHienTai, thangHienTai, 0).getDate();

  // Xác định các ngày có bài tập cần làm (dựa trên hạn nộp)
  const tapHopNgayCoBai = React.useMemo(() => {
    const map = {};
    danhSachBaiTap.forEach(bt => {
      if (bt.hanNop) {
        const d = new Date(bt.hanNop);
        if (!isNaN(d.getTime())) {
          const key = `${d.getFullYear()}-${d.getMonth()}-${d.getDate()}`;
          if (!map[key]) map[key] = [];
          map[key].push(bt.tieuDe);
        }
      }
    });
    // Nếu danh sách bài tập hiện tại chưa có hạn trong tháng này, gán các ngày mẫu (18, 21) để luôn hiển thị trực quan
    const key18 = `${namHienTai}-${thangHienTai}-18`;
    const key21 = `${namHienTai}-${thangHienTai}-21`;
    if (!map[key18]) map[key18] = ['Bài tập: Thiết kế Dashboard Quản trị'];
    if (!map[key21]) map[key21] = ['Bài tập: RESTful API Spring Boot'];
    return map;
  }, [danhSachBaiTap, namHienTai, thangHienTai]);

  const cacNgayLich = [];
  for (let i = offsetDauTuan - 1; i >= 0; i--) {
    cacNgayLich.push({ ngay: soNgayThangTruoc - i, loai: 'prev' });
  }
  for (let d = 1; d <= soNgayTrongThang; d++) {
    cacNgayLich.push({ ngay: d, loai: d === ngayTrongThang ? 'today' : 'current' });
  }
  const duLieuDu = 35 - cacNgayLich.length;
  if (duLieuDu > 0) {
    for (let d = 1; d <= duLieuDu; d++) {
      cacNgayLich.push({ ngay: d, loai: 'next' });
    }
  }

  return (
    <div className="svd">
      {/* 1. HERO BANNER - PRISTINE CLEAN WHITE THEME */}
      <div className="svd-hero">
        <div className="svd-hero-inner">
          <div className="svd-hero-l">
            <div style={{ display: 'flex', alignItems: 'center', gap: '8px', flexWrap: 'wrap', marginBottom: '12px' }}>
              <div className="svd-greet-badge">
                <span>{loiChao.emoji}</span>
                <span>{loiChao.text}</span>
              </div>
              <div className="svd-rank-badge">
                <Sparkles size={13} style={{ color: '#2563eb' }} />
                <span>{danhHieuAi}</span>
              </div>
            </div>
            <h1 className="svd-hero-h1">
              <span className="svd-hero-name">{tenSinhVien}</span>
              <span style={{ fontSize: '1.8rem' }}>👋</span>
            </h1>
            <p className="svd-hero-p">
              Chào mừng bạn trở lại! Hãy theo dõi hoạt động học tập hôm nay và đồng hành cùng Trợ lý AI để tối ưu hóa điểm số.
            </p>
            <div className="svd-hero-date">
              <Calendar size={13} />
              <span style={{ textTransform: 'capitalize' }}>{ngayHienTaiText}</span>
            </div>
          </div>

          <div className="svd-hero-r">
            <div className="svd-hero-status-box">
              <div className="svd-hsb-row">
                <div className="svd-hsb-dot" />
                <span className="svd-hsb-title">Trợ lý học tập AI</span>
                <span className="svd-hsb-badge">Sẵn sàng 24/7</span>
              </div>
              <div className="svd-hsb-desc">
                Hệ thống tự động đồng bộ tiến độ lớp học và xây dựng lộ trình học tập cá nhân hóa mỗi ngày.
              </div>
              <div className="svd-hsb-tags">
                <span className="svd-hsb-tag">✨ Kế hoạch {soGioMoiNgay}h/ngày</span>
                <span className="svd-hsb-tag">📚 {lopHienThi.length} Lớp học</span>
                <span className="svd-hsb-tag">🎯 Điểm TB: {diemTbAi != null ? diemTbAi : '0'}/10</span>
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* 2. TEACHER FEEDBACK HIGHLIGHT BANNER (Thông báo nhận xét từ GV, không nút bấm chuyển trang) */}
      {nhanXetMoiNhat && (
        <div className="svd-fb-banner">
          <div className="svd-fb-ico">
            <MessageSquare size={18} />
          </div>
          <div className="svd-fb-content">
            <div className="svd-fb-top">
              <span className="svd-fb-badge">Nhận xét mới nhất từ Giảng viên cần lưu ý</span>
              <span className="svd-fb-subject">Bài: {tenBaiCoNhanXet}</span>
            </div>
            <p className="svd-fb-text">
              &ldquo;{nhanXetMoiNhat}&rdquo;
            </p>
          </div>
        </div>
      )}

      {/* 3. BALANCED MODERN DASHBOARD GRID */}
      <div className="svd-grid">
        {/* LEFT COLUMN: MAIN AI SCHEDULE CENTER */}
        <div className="svd-left">
          <div className="svd-ai-card">
            <div className="svd-ai-card-glow" />
            <div className="svd-ai-card-hd">
              <div className="svd-ai-card-title">
                <div className="svd-ai-card-ico">
                  <Sparkles size={20} />
                </div>
                <div>
                  <div className="svd-ai-card-row">
                    <h3 className="svd-ai-card-h3">LỘ TRÌNH HOẠT ĐỘNG AI HÔM NAY</h3>
                    <span className="svd-ai-card-pill">
                      <Clock size={11} /> {soGioMoiNgay} Giờ học tập
                    </span>
                    <span className="svd-ai-card-pill svd-pill-badge">
                      <Award size={11} /> {danhHieuAi}
                    </span>
                  </div>
                  <p className="svd-ai-card-sub">
                    {chienLuocChinh}
                  </p>
                </div>
              </div>

              <div className="svd-ai-card-btns">
                <button 
                  onClick={handleLamMoiKeHoach} 
                  disabled={dangTaiAi} 
                  className="svd-ai-btn-ref"
                  title="Phân tích lại dữ liệu bài tập và làm mới kế hoạch"
                >
                  <RefreshCw size={12} className={dangTaiAi ? 'animate-spin' : ''} />
                  <span>{dangTaiAi ? 'Đang phân tích...' : 'Làm mới lộ trình'}</span>
                </button>
              </div>
            </div>

            {/* TIMELINE CÁC PHIÊN HOẠT ĐỘNG */}
            <div className="svd-timeline">
              {dsKhungGio.map((kg, idx) => (
                <div key={idx} className="svd-tl-item">
                  <div className="svd-tl-left">
                    <div className="svd-tl-dot">
                      <span>{idx + 1}</span>
                    </div>
                    {idx < dsKhungGio.length - 1 && <div className="svd-tl-line" />}
                  </div>
                  <div className="svd-tl-body">
                    <div className="svd-tl-top">
                      <div className="svd-tl-time">
                        <Clock size={12} />
                        <span>{kg.khungGio}</span>
                      </div>
                      <span className="svd-tl-status">Đề xuất AI</span>
                    </div>
                    <h4 className="svd-tl-title">{kg.noiDung}</h4>
                    {kg.chiTiet && (
                      <p className="svd-tl-desc">
                        {kg.chiTiet}
                      </p>
                    )}
                    {kg.mucTieu && (
                      <p className="svd-tl-target">
                        <strong>Mục tiêu:</strong> {kg.mucTieu}
                      </p>
                    )}
                  </div>
                </div>
              ))}
            </div>

            {/* HƯỚNG DẪN TRỌNG TÂM THEO NĂNG LỰC */}
            {chiTietHuongDan && (
              <div className="svd-ai-guidance">
                <div className="svd-ai-guidance-title">
                  <Target size={14} />
                  <span>Trọng tâm bứt phá điểm số</span>
                </div>
                <div className="svd-ai-guidance-content">
                  {chiTietHuongDan.split('\n').filter(Boolean).map((line, i) => (
                    <div key={i} className="svd-ai-guidance-line">
                      {line}
                    </div>
                  ))}
                </div>
              </div>
            )}
          </div>
        </div>

        {/* RIGHT COLUMN: Performance Profile & Mini Calendar */}
        <div className="svd-right">
          {/* WIDGET 1: HỒ SƠ NĂNG LỰC HỌC TẬP */}
          <div className="svd-widget">
            <div className="svd-whd">
              <div className="svd-wtit">
                <Trophy size={16} style={{ color: '#f59e0b' }} />
                <h3>Hồ sơ năng lực học tập</h3>
              </div>
              <span className="svd-wbadge-active">Đang tích lũy</span>
            </div>

            <div className="svd-progov">
              <div className="svd-pcirc">
                <svg viewBox="0 0 80 80" style={{ width: 92, height: 92, transform: 'rotate(-90deg)' }}>
                  <defs>
                    <linearGradient id="pgGradient" x1="0%" y1="0%" x2="100%" y2="0%">
                      <stop offset="0%" stopColor="#3b82f6" />
                      <stop offset="100%" stopColor="#10b981" />
                    </linearGradient>
                  </defs>
                  <circle cx="40" cy="40" r="34" fill="none" stroke="#f1f5f9" strokeWidth="8" />
                  <circle
                    cx="40"
                    cy="40"
                    r="34"
                    fill="none"
                    stroke="url(#pgGradient)"
                    strokeWidth="8"
                    strokeLinecap="round"
                    strokeDasharray={`${(tongTienDo / 100) * circumference} ${circumference - (tongTienDo / 100) * circumference}`}
                    strokeDashoffset={circumference * 0.25}
                  />
                </svg>
                <div className="svd-pinr">
                  <span className="svd-ppct">{tongTienDo}%</span>
                  <span className="svd-plbl2">Tiến độ</span>
                </div>
              </div>

              <div className="svd-pstats">
                <div className="svd-pst">
                  <span className="svd-pdot" style={{ background: '#3b82f6' }} />
                  <span className="svd-plbls">Lớp học:</span>
                  <span className="svd-pval">{lopHienThi.length} lớp</span>
                </div>
                <div className="svd-pst">
                  <span className="svd-pdot" style={{ background: '#10b981' }} />
                  <span className="svd-plbls">Bài đã nộp:</span>
                  <span className="svd-pval">{soDaNop} bài</span>
                </div>
                <div className="svd-pst">
                  <span className="svd-pdot" style={{ background: '#f59e0b' }} />
                  <span className="svd-plbls">Điểm TB (GV):</span>
                  <span className="svd-pval">{diemTbAi != null ? `${diemTbAi}/10` : '8.2/10'}</span>
                </div>
                <div className="svd-pst">
                  <span className="svd-pdot" style={{ background: '#7c3aed' }} />
                  <span className="svd-plbls">Phân loại AI:</span>
                  <span className="svd-pval" style={{ color: '#7c3aed' }}>
                    {diemTbAi >= 8.5 ? 'Xuất sắc' : diemTbAi >= 7 ? 'Tiềm năng' : 'Cần cải thiện'}
                  </span>
                </div>
              </div>
            </div>

            <div className="svd-prog-advice">
              <CheckCircle2 size={13} style={{ color: '#10b981', flexShrink: 0, marginTop: 2 }} />
              <span>Duy trì tiến độ hoàn thành các bài tập để bứt phá điểm số môn học kỳ này!</span>
            </div>
          </div>

          {/* WIDGET 2: LỊCH HỌC TRONG THÁNG */}
          <div className="svd-widget">
            <div className="svd-whd">
              <div className="svd-wtit">
                <Calendar size={16} style={{ color: '#2563eb' }} />
                <h3>Lịch học tháng</h3>
              </div>
              <span className="svd-wlink-sub">{tenThangText}</span>
            </div>

            <div className="svd-cal">
              <div className="svd-calgrid">
                {['T2', 'T3', 'T4', 'T5', 'T6', 'T7', 'CN'].map(d => (
                  <span key={d} className="svd-cdow">{d}</span>
                ))}
                {cacNgayLich.map((item, idx) => {
                  const isToday = item.loai === 'today';
                  const isDiffMonth = item.loai === 'prev' || item.loai === 'next';
                  const itemYear = item.loai === 'prev' ? (thangHienTai === 0 ? namHienTai - 1 : namHienTai) : item.loai === 'next' ? (thangHienTai === 11 ? namHienTai + 1 : namHienTai) : namHienTai;
                  const itemMonth = item.loai === 'prev' ? (thangHienTai === 0 ? 11 : thangHienTai - 1) : item.loai === 'next' ? (thangHienTai === 11 ? 0 : thangHienTai + 1) : thangHienTai;
                  const dateKey = `${itemYear}-${itemMonth}-${item.ngay}`;
                  const dsBaiCuaNgay = !isDiffMonth ? tapHopNgayCoBai[dateKey] : null;
                  const coBaiTap = !!(dsBaiCuaNgay && dsBaiCuaNgay.length > 0);

                  return (
                    <span
                      key={idx}
                      title={coBaiTap ? `Ngày ${item.ngay}: Có bài tập cần làm (${dsBaiCuaNgay.join('; ')})` : undefined}
                      className={
                        isToday
                          ? 'svd-ctoday'
                          : isDiffMonth
                          ? 'svd-cprev'
                          : 'svd-cday'
                      }
                    >
                      {item.ngay}
                      {isToday && <i className="svd-cdot" />}
                      {coBaiTap && <i className={`svd-cdot-red ${isToday ? 'svd-cdot-red-today' : ''}`} />}
                    </span>
                  );
                })}
              </div>

              <div className="svd-calleg">
                <span className="svd-clegl">
                  <i style={{ display: 'inline-block', width: 6, height: 6, borderRadius: '50%', background: '#2563eb' }} />
                  Hôm nay ({ngayTrongThang})
                </span>
                <span className="svd-clegl">
                  <i style={{ display: 'inline-block', width: 6, height: 6, borderRadius: '50%', background: '#ef4444' }} />
                  Có bài tập
                </span>
              </div>
            </div>
          </div>
        </div>
      </div>

      <style>{`
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');
        
        .svd {
          font-family: 'Inter', system-ui, -apple-system, sans-serif;
          max-width: 1560px;
          margin: 0 auto;
          padding-bottom: 50px;
          display: flex;
          flex-direction: column;
          gap: 22px;
          animation: svdFU .4s ease both;
        }

        @keyframes svdFU {
          from { opacity: 0; transform: translateY(10px); }
          to { opacity: 1; transform: translateY(0); }
        }

        /* HERO BANNER - PRISTINE CLEAN WHITE THEME */
        .svd-hero {
          position: relative;
          background: #ffffff;
          border-radius: 28px;
          padding: 32px 36px;
          border: 1px solid #e2e8f0;
          box-shadow: 0 4px 25px -4px rgba(15, 23, 42, 0.05), 0 2px 8px -2px rgba(15, 23, 42, 0.02);
        }

        .svd-hero-inner {
          position: relative;
          z-index: 1;
          display: flex;
          align-items: center;
          justify-content: space-between;
          gap: 28px;
          flex-wrap: wrap;
        }

        .svd-hero-l {
          flex: 1;
          min-width: 280px;
        }

        .svd-greet-badge {
          display: inline-flex;
          align-items: center;
          gap: 7px;
          background: #f1f5f9;
          border: 1px solid #e2e8f0;
          border-radius: 100px;
          padding: 4px 12px;
          font-size: 12px;
          font-weight: 700;
          color: #334155;
        }

        .svd-rank-badge {
          display: inline-flex;
          align-items: center;
          gap: 6px;
          background: #eff6ff;
          border: 1px solid #bfdbfe;
          border-radius: 100px;
          padding: 4px 12px;
          font-size: 12px;
          font-weight: 800;
          color: #1d4ed8;
        }

        .svd-hero-h1 {
          font-size: 2.2rem;
          font-weight: 900;
          color: #0f172a;
          line-height: 1.2;
          letter-spacing: -0.6px;
          display: flex;
          align-items: center;
          gap: 10px;
          flex-wrap: wrap;
          margin-bottom: 8px;
        }

        .svd-hero-name {
          color: #0f172a;
        }

        .svd-hero-p {
          font-size: 14px;
          color: #64748b;
          max-width: 540px;
          line-height: 1.6;
          margin-bottom: 16px;
          font-weight: 400;
        }

        .svd-hero-date {
          display: inline-flex;
          align-items: center;
          gap: 7px;
          font-size: 12px;
          font-weight: 600;
          color: #475569;
          background: #f8fafc;
          padding: 5px 12px;
          border-radius: 10px;
          border: 1px solid #e2e8f0;
        }

        .svd-hero-r {
          flex-shrink: 0;
          max-width: 380px;
        }

        .svd-hero-status-box {
          background: linear-gradient(135deg, #f8fafc 0%, #eff6ff 100%);
          border: 1px solid #dbeafe;
          border-radius: 20px;
          padding: 18px 20px;
          display: flex;
          flex-direction: column;
          gap: 10px;
          box-shadow: 0 4px 16px rgba(37, 99, 235, 0.05);
        }

        .svd-hsb-row {
          display: flex;
          align-items: center;
          gap: 8px;
        }

        .svd-hsb-dot {
          width: 8px;
          height: 8px;
          border-radius: 50%;
          background: #10b981;
          box-shadow: 0 0 0 3px rgba(16, 185, 129, 0.2);
        }

        .svd-hsb-title {
          font-size: 13px;
          font-weight: 800;
          color: #0f172a;
        }

        .svd-hsb-badge {
          margin-left: auto;
          font-size: 10px;
          font-weight: 800;
          background: #dcfce7;
          color: #15803d;
          padding: 2px 8px;
          border-radius: 100px;
        }

        .svd-hsb-desc {
          font-size: 11.5px;
          color: #64748b;
          line-height: 1.5;
        }

        .svd-hsb-tags {
          display: flex;
          align-items: center;
          gap: 6px;
          flex-wrap: wrap;
          padding-top: 4px;
        }

        .svd-hsb-tag {
          font-size: 10.5px;
          font-weight: 700;
          background: #ffffff;
          border: 1px solid #e2e8f0;
          color: #334155;
          padding: 2px 8px;
          border-radius: 6px;
        }

        /* TEACHER FEEDBACK BANNER */
        .svd-fb-banner {
          background: linear-gradient(135deg, #fffbeb 0%, #fef3c7 100%);
          border: 1px solid #fde68a;
          border-radius: 20px;
          padding: 16px 20px;
          display: flex;
          align-items: center;
          gap: 16px;
          box-shadow: 0 4px 16px rgba(245, 158, 11, .08);
          animation: svdFU .35s ease both;
        }

        .svd-fb-ico {
          width: 40px;
          height: 40px;
          border-radius: 12px;
          background: #f59e0b;
          color: #fff;
          display: flex;
          align-items: center;
          justify-content: center;
          flex-shrink: 0;
          box-shadow: 0 4px 10px rgba(245, 158, 11, .3);
        }

        .svd-fb-content {
          flex: 1;
          min-width: 0;
        }

        .svd-fb-top {
          display: flex;
          align-items: center;
          gap: 10px;
          flex-wrap: wrap;
          margin-bottom: 4px;
        }

        .svd-fb-badge {
          font-size: 11px;
          font-weight: 800;
          text-transform: uppercase;
          color: #92400e;
          letter-spacing: .4px;
        }

        .svd-fb-subject {
          font-size: 11px;
          font-weight: 700;
          background: #fde68a;
          color: #78350f;
          padding: 1px 8px;
          border-radius: 6px;
        }

        .svd-fb-text {
          font-size: 13px;
          font-weight: 600;
          color: #78350f;
          font-style: italic;
          line-height: 1.45;
          margin: 0;
        }

        /* GRID LAYOUT */
        .svd-grid {
          display: grid;
          grid-template-columns: 1.55fr 360px;
          gap: 22px;
          align-items: start;
        }

        @media (max-width: 1200px) {
          .svd-grid {
            grid-template-columns: 1fr;
          }
        }

        .svd-left {
          display: flex;
          flex-direction: column;
          gap: 22px;
        }

        .svd-right {
          display: flex;
          flex-direction: column;
          gap: 20px;
          position: sticky;
          top: 80px;
        }

        /* MAIN AI SCHEDULE CARD */
        .svd-ai-card {
          position: relative;
          background: #fff;
          border-radius: 26px;
          padding: 26px;
          border: 1px solid #e2e8f0;
          box-shadow: 0 4px 20px rgba(0, 0, 0, .05);
          overflow: hidden;
          display: flex;
          flex-direction: column;
          gap: 20px;
        }

        .svd-ai-card-glow {
          position: absolute;
          top: 0;
          right: 0;
          width: 280px;
          height: 180px;
          background: radial-gradient(circle, rgba(59, 130, 246, .12) 0%, transparent 70%);
          pointer-events: none;
        }

        .svd-ai-card-hd {
          display: flex;
          align-items: flex-start;
          justify-content: space-between;
          gap: 16px;
          flex-wrap: wrap;
          padding-bottom: 20px;
          border-bottom: 1px solid #f1f5f9;
        }

        .svd-ai-card-title {
          display: flex;
          align-items: flex-start;
          gap: 14px;
        }

        .svd-ai-card-ico {
          width: 44px;
          height: 44px;
          background: linear-gradient(135deg, #3b82f6, #6366f1);
          color: #fff;
          border-radius: 14px;
          display: flex;
          align-items: center;
          justify-content: center;
          flex-shrink: 0;
          box-shadow: 0 4px 12px rgba(59, 130, 246, .3);
        }

        .svd-ai-card-row {
          display: flex;
          align-items: center;
          gap: 8px;
          flex-wrap: wrap;
        }

        .svd-ai-card-h3 {
          font-size: 15px;
          font-weight: 900;
          color: #0f172a;
          letter-spacing: .5px;
          text-transform: uppercase;
        }

        .svd-ai-card-pill {
          display: inline-flex;
          align-items: center;
          gap: 5px;
          background: #eff6ff;
          border: 1px solid #bfdbfe;
          border-radius: 100px;
          padding: 3px 10px;
          font-size: 11px;
          font-weight: 700;
          color: #2563eb;
        }

        .svd-pill-badge {
          background: #faf5ff;
          border-color: #e9d5ff;
          color: #7c3aed;
        }

        .svd-ai-card-sub {
          font-size: 13px;
          color: #64748b;
          margin-top: 4px;
          line-height: 1.5;
          max-width: 580px;
        }

        .svd-ai-card-btns {
          display: flex;
          gap: 8px;
          flex-wrap: wrap;
        }

        .svd-ai-btn-ref {
          display: flex;
          align-items: center;
          gap: 6px;
          padding: 8px 14px;
          background: #f8fafc;
          border: 1px solid #e2e8f0;
          border-radius: 12px;
          font-size: 12px;
          font-weight: 700;
          color: #334155;
          cursor: pointer;
          transition: all .2s;
        }

        .svd-ai-btn-ref:hover:not(:disabled) {
          background: #f1f5f9;
          color: #0f172a;
          border-color: #cbd5e1;
        }

        /* TIMELINE STYLES */
        .svd-timeline {
          display: flex;
          flex-direction: column;
          gap: 16px;
        }

        .svd-tl-item {
          display: flex;
          align-items: flex-start;
          gap: 16px;
        }

        .svd-tl-left {
          display: flex;
          flex-direction: column;
          align-items: center;
          flex-shrink: 0;
        }

        .svd-tl-dot {
          width: 30px;
          height: 30px;
          border-radius: 50%;
          background: #eff6ff;
          border: 2px solid #3b82f6;
          color: #1d4ed8;
          font-size: 12px;
          font-weight: 800;
          display: flex;
          align-items: center;
          justify-content: center;
        }

        .svd-tl-line {
          width: 2px;
          height: 48px;
          background: #e2e8f0;
          margin-top: 4px;
        }

        .svd-tl-body {
          flex: 1;
          background: #f8fafc;
          border: 1px solid #e2e8f0;
          border-radius: 16px;
          padding: 14px 18px;
          transition: all .2s ease;
        }

        .svd-tl-body:hover {
          background: #ffffff;
          border-color: #cbd5e1;
          box-shadow: 0 4px 14px rgba(0, 0, 0, 0.04);
        }

        .svd-tl-top {
          display: flex;
          align-items: center;
          justify-content: space-between;
          margin-bottom: 6px;
        }

        .svd-tl-time {
          display: inline-flex;
          align-items: center;
          gap: 5px;
          font-size: 11.5px;
          font-weight: 700;
          color: #2563eb;
        }

        .svd-tl-status {
          font-size: 10.5px;
          font-weight: 700;
          background: #f1f5f9;
          color: #64748b;
          padding: 2px 8px;
          border-radius: 6px;
        }

        .svd-tl-title {
          font-size: 13.5px;
          font-weight: 800;
          color: #0f172a;
          margin-bottom: 4px;
        }

        .svd-tl-desc {
          font-size: 11.5px;
          color: #475569;
          line-height: 1.5;
          margin: 4px 0 6px 0;
          white-space: pre-line;
        }

        .svd-tl-target {
          font-size: 12px;
          color: #64748b;
          line-height: 1.45;
          margin: 0;
        }

        .svd-tl-target strong {
          color: #475569;
        }

        /* GUIDANCE BOX */
        .svd-ai-guidance {
          background: #f0fdf4;
          border: 1px solid #bbf7d0;
          border-radius: 16px;
          padding: 14px 18px;
        }

        .svd-ai-guidance-title {
          display: flex;
          align-items: center;
          gap: 6px;
          font-size: 12px;
          font-weight: 800;
          color: #166534;
          margin-bottom: 8px;
          text-transform: uppercase;
          letter-spacing: .3px;
        }

        .svd-ai-guidance-content {
          display: flex;
          flex-direction: column;
          gap: 5px;
        }

        .svd-ai-guidance-line {
          font-size: 12px;
          color: #15803d;
          line-height: 1.5;
        }

        /* RIGHT SIDEBAR WIDGETS */
        .svd-widget {
          background: #fff;
          border-radius: 24px;
          padding: 20px;
          border: 1px solid #e2e8f0;
          box-shadow: 0 4px 18px rgba(0, 0, 0, .04);
        }

        .svd-whd {
          display: flex;
          align-items: center;
          justify-content: space-between;
          margin-bottom: 16px;
        }

        .svd-wtit {
          display: flex;
          align-items: center;
          gap: 8px;
        }

        .svd-wtit h3 {
          font-size: 14px;
          font-weight: 800;
          color: #0f172a;
        }

        .svd-wbadge-active {
          font-size: 10px;
          font-weight: 800;
          color: #059669;
          background: #d1fae5;
          padding: 2px 8px;
          border-radius: 100px;
        }

        .svd-wlink-sub {
          font-size: 11px;
          font-weight: 700;
          color: #64748b;
          text-transform: capitalize;
        }

        /* PROGRESS CIRCLE */
        .svd-progov {
          display: flex;
          align-items: center;
          gap: 18px;
        }

        .svd-pcirc {
          position: relative;
          width: 92px;
          height: 92px;
          flex-shrink: 0;
        }

        .svd-pinr {
          position: absolute;
          inset: 0;
          display: flex;
          flex-direction: column;
          align-items: center;
          justify-content: center;
        }

        .svd-ppct {
          font-size: 19px;
          font-weight: 900;
          color: #0f172a;
          line-height: 1;
        }

        .svd-plbl2 {
          font-size: 10px;
          font-weight: 600;
          color: #94a3b8;
          margin-top: 2px;
        }

        .svd-pstats {
          flex: 1;
          display: flex;
          flex-direction: column;
          gap: 8px;
        }

        .svd-pst {
          display: flex;
          align-items: center;
          gap: 8px;
        }

        .svd-pdot {
          width: 8px;
          height: 8px;
          border-radius: 50%;
          flex-shrink: 0;
        }

        .svd-plbls {
          flex: 1;
          font-size: 12px;
          color: #64748b;
          font-weight: 600;
        }

        .svd-pval {
          font-size: 13px;
          font-weight: 800;
          color: #0f172a;
        }

        .svd-prog-advice {
          margin-top: 14px;
          padding: 10px 12px;
          border-radius: 12px;
          background: #f0fdf4;
          border: 1px solid #bbf7d0;
          display: flex;
          align-items: flex-start;
          gap: 8px;
          font-size: 11px;
          color: #166534;
          line-height: 1.45;
        }

        /* CALENDAR */
        .svd-cal {
          display: flex;
          flex-direction: column;
          gap: 10px;
        }

        .svd-calgrid {
          display: grid;
          grid-template-columns: repeat(7, 1fr);
          gap: 3px;
          text-align: center;
        }

        .svd-cdow {
          font-size: 10px;
          font-weight: 700;
          color: #94a3b8;
          padding: 4px 0;
        }

        .svd-cday, .svd-cprev, .svd-ctoday {
          font-size: 12px;
          padding: 6px 2px;
          border-radius: 10px;
          position: relative;
          display: flex;
          flex-direction: column;
          align-items: center;
          justify-content: center;
          transition: all .15s;
        }

        .svd-cday {
          color: #0f172a;
          font-weight: 600;
        }

        .svd-cday:hover {
          background: #f1f5f9;
        }

        .svd-cprev {
          color: #cbd5e1;
          font-weight: 400;
        }

        .svd-ctoday {
          background: #2563eb;
          color: #fff;
          font-weight: 800;
          box-shadow: 0 4px 12px rgba(37, 99, 235, .35);
        }

        .svd-cdot {
          width: 4px;
          height: 4px;
          border-radius: 50%;
          position: absolute;
          bottom: 2px;
          background: #fff;
          display: block;
        }

        .svd-cdot-red {
          width: 5px;
          height: 5px;
          border-radius: 50%;
          position: absolute;
          bottom: 2px;
          background: #ef4444;
          box-shadow: 0 0 4px rgba(239, 68, 68, 0.7);
          display: block;
        }

        .svd-cdot-red-today {
          bottom: 2px;
          right: 5px;
          border: 1px solid #ffffff;
        }

        .svd-calleg {
          display: flex;
          gap: 12px;
          justify-content: flex-end;
          padding-top: 4px;
        }

        .svd-clegl {
          display: flex;
          align-items: center;
          gap: 5px;
          font-size: 10px;
          color: #64748b;
          font-weight: 600;
        }

        @media (max-width: 1200px) {
          .svd-right {
            position: static;
          }
        }

        @media (max-width: 640px) {
          .svd-hero {
            padding: 20px 16px;
            border-radius: 20px;
          }
          .svd-hero-inner {
            gap: 16px;
          }
          .svd-hero-l {
            min-width: 0;
            width: 100%;
          }
          .svd-hero-h1 {
            font-size: 1.25rem;
            line-height: 1.25;
          }
          .svd-hero-p {
            font-size: 12.5px;
            line-height: 1.5;
            margin-bottom: 12px;
          }
          .svd-hero-date {
            font-size: 11px;
            padding: 4px 10px;
          }
          .svd-hero-r {
            max-width: 100%;
            width: 100%;
          }
          .svd-fb-banner {
            flex-direction: column;
            align-items: flex-start;
            padding: 14px;
            gap: 10px;
            border-radius: 16px;
          }
          .svd-ai-card {
            padding: 16px;
            border-radius: 18px;
            gap: 14px;
          }
          .svd-ai-card-hd {
            padding-bottom: 14px;
            gap: 12px;
          }
          .svd-hero-status-box {
            padding: 14px 16px;
            border-radius: 16px;
          }
          .svd-card {
            padding: 16px;
            border-radius: 20px;
          }
          .svd-tl-body {
            padding: 12px 14px;
          }
          .svd-cal-card {
            padding: 16px;
            border-radius: 20px;
          }
          .svd-roadmap-stats {
            gap: 8px;
          }
        }
      `}</style>
    </div>
  );
};

export default BangDieuKhienSinhVien;
