import React, { useState, useEffect, useMemo } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { lopHocDichVu } from '../../dung_chung/dich_vu/lopHocDichVu';
import { baiTapDichVu } from '../dich_vu/baiTapDichVu';
import { baiNopDichVu } from '../../sinh_vien/dich_vu/baiNopDichVu';
import { aiDichVu } from '../../sinh_vien/dich_vu/aiDichVu';
import { TheLopHoc } from '../../dung_chung/thanh_phan/TheLopHoc';
import { dungXacThuc } from '../../dung_chung/kho_luu_tru/NguCanhXacThuc';
import { layDanhXungGiaoVien } from '../../dung_chung/tien_ich/danhXung';
import { 
  Sparkles, 
  BookOpen, 
  Users, 
  FileText, 
  CheckSquare, 
  Plus, 
  ArrowRight, 
  Clock, 
  CheckCircle2, 
  X, 
  Search, 
  ChevronRight, 
  Calendar, 
  RefreshCw, 
  Award, 
  BarChart3, 
  Layers,
  GraduationCap
} from 'lucide-react';

export const BangDieuKhienGiaoVien = () => {
  const { nguoiDung } = dungXacThuc();
  const navigate = useNavigate();

  const [danhSachLop, setDanhSachLop] = useState([]);
  const [danhSachBaiTap, setDanhSachBaiTap] = useState([]);
  const [danhSachBaiNop, setDanhSachBaiNop] = useState([]);
  const [aiBaoCao, setAiBaoCao] = useState(null);
  const [dangTai, setDangTai] = useState(true);
  const [dangTaiAi, setDangTaiAi] = useState(false);
  const [tabHienTai, setTabHienTai] = useState('lop-hoc'); // 'lop-hoc', 'cho-cham', 'bai-tap'
  const [tuKhoaTimKiem, setTuKhoaTimKiem] = useState('');

  // Modal Tạo lớp học
  const [moModalTaoLop, setMoModalTaoLop] = useState(false);
  const [tenLopMoi, setTenLopMoi] = useState('');
  const [maLopMoi, setMaLopMoi] = useState('');
  const [moTaMoi, setMoTaMoi] = useState('');
  const [dangTaoLop, setDangTaoLop] = useState(false);
  const [loiTaoLop, setLoiTaoLop] = useState('');

  // Lời chào theo thời gian trong ngày (đồng bộ chuẩn sinh viên)
  const gioHienTai = new Date().getHours();
  const loiChao =
    gioHienTai >= 5 && gioHienTai < 12 ? { text: 'Chào buổi sáng', emoji: '☀️' } :
    gioHienTai >= 12 && gioHienTai < 18 ? { text: 'Chào buổi chiều', emoji: '🌤️' } :
    { text: 'Chào buổi tối', emoji: '🌙' };

  const danhXung = layDanhXungGiaoVien(nguoiDung);
  const tenGiangVien = nguoiDung?.hoTen || 'Giảng viên';
  const ngayHienTaiText = new Date().toLocaleDateString('vi-VN', { 
    weekday: 'long', 
    day: '2-digit', 
    month: '2-digit', 
    year: 'numeric' 
  });

  const taiDuLieu = async () => {
    try {
      const [dsLop, dsBt, dsBn] = await Promise.all([
        lopHocDichVu.layDanhSach(),
        baiTapDichVu.layDanhSach(),
        baiNopDichVu.layDanhSach(),
      ]);
      setDanhSachLop(dsLop || []);
      setDanhSachBaiTap(dsBt || []);
      setDanhSachBaiNop(dsBn || []);
      setDangTai(false);

      // Tổng hợp báo cáo tổng quan toàn bộ các lớp đang giảng dạy
      if (dsLop && dsLop.length > 0) {
        const tongBaiNop = dsBaiNop.length;
        const daCham = dsBaiNop.filter((bn) => bn.trangThai === 'DA_CHAM').length;
        const choCham = tongBaiNop - daCham;
        const dsDiem = dsBaiNop.map((bn) => bn.chamDiem?.diemSo).filter((d) => typeof d === 'number');
        const diemTB = dsDiem.length > 0 ? (dsDiem.reduce((a, b) => a + b, 0) / dsDiem.length).toFixed(1) : 'Chưa có';
        const tiLeCham = tongBaiNop > 0 ? Math.round((daCham / tongBaiNop) * 100) : 0;

        setAiBaoCao({
          tieuDe: `Báo cáo tổng quan toàn bộ ${dsLop.length} lớp học đang giảng dạy`,
          noiDung: [
            `#### 📈 Tổng Quan Toàn Bộ Hệ Thống Lớp Học`,
            `- **Tổng số lớp phụ trách**: ${dsLop.length} lớp`,
            `- **Tổng số bài tập đã giao**: ${dsBaiTap.length} bài`,
            `- **Tình hình bài nộp**: ${tongBaiNop} bài nộp (${daCham} đã chấm - ${tiLeCham}%, ${choCham} chờ chấm)`,
            `- **Điểm trung bình chung**: ${diemTB}${dsDiem.length > 0 ? ' / 10' : ''}`,
          ].join('\n'),
          danhSachGoiY: [
            choCham > 0
              ? `Ưu tiên chấm ${choCham} bài nộp đang chờ bằng AI Semantic Grading để sinh viên sớm nhận phản hồi.`
              : 'Tất cả bài nộp hiện tại đã được chấm điểm đầy đủ.',
            'Theo dõi các lớp có tỉ lệ nộp bài thấp để gửi thông báo nhắc nhở kịp thời.',
            'Truy cập mục "Xem báo cáo đầy đủ" để phân tích chi tiết từng lớp bằng Gemini AI.',
          ],
        });
      }
    } catch (err) {
      console.error('Lỗi tải dashboard giáo viên:', err);
      setDangTai(false);
    }
  };

  useEffect(() => {
    taiDuLieu();
  }, []);

  const handleLamMoiAi = async () => {
    if (danhSachLop.length === 0) return;
    setDangTaiAi(true);
    try {
      const tongBaiNop = danhSachBaiNop.length;
      const daCham = danhSachBaiNop.filter((bn) => bn.trangThai === 'DA_CHAM').length;
      const choCham = tongBaiNop - daCham;
      const dsDiem = danhSachBaiNop.map((bn) => bn.chamDiem?.diemSo).filter((d) => typeof d === 'number');
      const diemTB = dsDiem.length > 0 ? (dsDiem.reduce((a, b) => a + b, 0) / dsDiem.length).toFixed(1) : 'Chưa có';
      const tiLeCham = tongBaiNop > 0 ? Math.round((daCham / tongBaiNop) * 100) : 0;

      setAiBaoCao({
        tieuDe: `Báo cáo tổng quan toàn bộ ${danhSachLop.length} lớp học đang giảng dạy`,
        noiDung: [
          `#### 📈 Tổng Quan Toàn Bộ Hệ Thống Lớp Học`,
          `- **Tổng số lớp phụ trách**: ${danhSachLop.length} lớp`,
          `- **Tổng số bài tập đã giao**: ${danhSachBaiTap.length} bài`,
          `- **Tình hình bài nộp**: ${tongBaiNop} bài nộp (${daCham} đã chấm - ${tiLeCham}%, ${choCham} chờ chấm)`,
          `- **Điểm trung bình chung**: ${diemTB}${dsDiem.length > 0 ? ' / 10' : ''}`,
        ].join('\n'),
        danhSachGoiY: [
          choCham > 0
            ? `Ưu tiên chấm ${choCham} bài nộp đang chờ bằng AI Semantic Grading để sinh viên sớm nhận phản hồi.`
            : 'Tất cả bài nộp hiện tại đã được chấm điểm đầy đủ.',
          'Theo dõi các lớp có tỉ lệ nộp bài thấp để gửi thông báo nhắc nhở kịp thời.',
          'Truy cập mục "Xem báo cáo đầy đủ" để phân tích chi tiết từng lớp bằng Gemini AI.',
        ],
      });
    } finally {
      setDangTaiAi(false);
    }
  };

  const handleTaoLop = async (e) => {
    e.preventDefault();
    if (!tenLopMoi.trim()) {
      setLoiTaoLop('Vui lòng nhập tên lớp học');
      return;
    }
    setDangTaoLop(true);
    setLoiTaoLop('');
    try {
      const maLopTuDong = maLopMoi.trim() || 'LH' + Math.floor(100000 + Math.random() * 900000);
      await lopHocDichVu.taomoi({
        tenLop: tenLopMoi.trim(),
        maLop: maLopTuDong,
        moTa: moTaMoi.trim()
      });
      setMoModalTaoLop(false);
      setTenLopMoi('');
      setMaLopMoi('');
      setMoTaMoi('');
      taiDuLieu();
    } catch (err) {
      setLoiTaoLop(err.response?.data?.thongDiep || 'Không thể tạo lớp học. Vui lòng thử lại.');
    } finally {
      setDangTaoLop(false);
    }
  };

  const baiChuaCham = useMemo(() => {
    return danhSachBaiNop.filter(bn => bn.diemSo === null || bn.diemSo === undefined);
  }, [danhSachBaiNop]);

  const baiDaCham = useMemo(() => {
    return danhSachBaiNop.filter(bn => bn.diemSo !== null && bn.diemSo !== undefined);
  }, [danhSachBaiNop]);

  const tongSinhVien = useMemo(() => {
    return danhSachLop.reduce((acc, l) => acc + (l.soLuongSinhVien || 0), 0);
  }, [danhSachLop]);

  // Tỷ lệ hoàn thành chấm điểm
  const tyLeChamDiem = useMemo(() => {
    if (danhSachBaiNop.length === 0) return 100;
    return Math.round((baiDaCham.length / danhSachBaiNop.length) * 100);
  }, [danhSachBaiNop, baiDaCham]);

  const circumference = 2 * Math.PI * 34;

  const lopLoc = useMemo(() => {
    return danhSachLop.filter(l => 
      l.tenLop?.toLowerCase().includes(tuKhoaTimKiem.toLowerCase()) ||
      l.maLop?.toLowerCase().includes(tuKhoaTimKiem.toLowerCase())
    );
  }, [danhSachLop, tuKhoaTimKiem]);

  // Dữ liệu lịch tháng & Hạn nộp bài tập
  const today = new Date();
  const namHienTai = today.getFullYear();
  const thangHienTai = today.getMonth();
  const ngayTrongThang = today.getDate();
  const tenThangText = today.toLocaleDateString('vi-VN', { month: 'long', year: 'numeric' });
  const ngayDauThang = new Date(namHienTai, thangHienTai, 1).getDay();
  const offsetDauTuan = (ngayDauThang + 6) % 7;
  const soNgayTrongThang = new Date(namHienTai, thangHienTai + 1, 0).getDate();
  const soNgayThangTruoc = new Date(namHienTai, thangHienTai, 0).getDate();

  const tapHopNgayCoBai = useMemo(() => {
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
    return map;
  }, [danhSachBaiTap]);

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

  if (dangTai) {
    return (
      <div className="flex h-96 items-center justify-center">
        <div className="h-9 w-9 animate-spin rounded-full border-4 border-blue-600 border-t-transparent" />
      </div>
    );
  }

  return (
    <div className="gvd">
      {/* 1. HERO BANNER - PRISTINE CLEAN WHITE THEME (ĐỒNG BỘ CHUẨN SINH VIÊN) */}
      <div className="gvd-hero">
        <div className="gvd-hero-inner">
          <div className="gvd-hero-l">
            <div style={{ display: 'flex', alignItems: 'center', gap: '8px', flexWrap: 'wrap', marginBottom: '12px' }}>
              <div className="gvd-greet-badge">
                <span>{loiChao.emoji}</span>
                <span>{loiChao.text}</span>
              </div>
              <div className="gvd-rank-badge">
                <GraduationCap size={14} style={{ color: '#2563eb' }} />
                <span>Khoa Công Nghệ Thông Tin</span>
              </div>
            </div>

            <h1 className="gvd-hero-h1">
              <span className="gvd-hero-name">{danhXung} {tenGiangVien}</span>
              <span style={{ fontSize: '1.8rem' }}>👋</span>
            </h1>

            <p className="gvd-hero-p">
              Chào mừng {danhXung} trở lại! Hiện đang quản lý <strong style={{ color: '#0f172a' }}>{danhSachLop.length} lớp học</strong> với{' '}
              <strong style={{ color: '#0f172a' }}>{tongSinhVien} sinh viên</strong>. Hệ thống AI đang sẵn sàng hỗ trợ chấm điểm bán tự động và thống kê phổ điểm.
            </p>

            <div className="gvd-hero-actions-row">
              <button
                onClick={() => setMoModalTaoLop(true)}
                className="gvd-btn-primary"
              >
                <Plus size={15} strokeWidth={2.5} />
                <span>Tạo lớp học mới</span>
              </button>

              <Link
                to="/giao-vien/tao-bai-tap"
                className="gvd-btn-secondary"
              >
                <FileText size={15} />
                <span>Giao bài tập</span>
              </Link>

              <Link
                to="/giao-vien/ai-phan-tich"
                className="gvd-btn-accent"
              >
                <Sparkles size={15} />
                <span>AI Phân tích lớp</span>
              </Link>

              <div className="gvd-hero-date">
                <Calendar size={13} />
                <span style={{ textTransform: 'capitalize' }}>{ngayHienTaiText}</span>
              </div>
            </div>
          </div>

          <div className="gvd-hero-r">
            <div className="gvd-hero-status-box">
              <div className="gvd-hsb-row">
                <div className="gvd-hsb-dot" />
                <span className="gvd-hsb-title">Trợ lý Giảng dạy AI</span>
                <span className="gvd-hsb-badge">Sẵn sàng 24/7</span>
              </div>
              <div className="gvd-hsb-desc">
                Mô hình Gemini 1.5 Flash hỗ trợ phân tích rubric tiêu chí, gợi ý điểm số ngữ nghĩa và nhận diện học lực sinh viên theo thời gian thực.
              </div>
              <div className="gvd-hsb-tags">
                <span className="gvd-hsb-tag">✨ AI Semantic Grading</span>
                <span className="gvd-hsb-tag">📚 {danhSachLop.length} Lớp học</span>
                <span className="gvd-hsb-tag" style={{ color: baiChuaCham.length > 0 ? '#b45309' : '#15803d', background: baiChuaCham.length > 0 ? '#fef3c7' : '#ecfdf5' }}>
                  📝 {baiChuaCham.length} Chờ chấm
                </span>
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* 2. 4 STATS CARDS (ĐỒNG BỘ 4 THẺ THỐNG KÊ NHƯ SINH VIÊN) */}
      <div className="gvd-stats-grid">
        <div className="gvd-stat-card">
          <div className="gvd-sc-top">
            <span className="gvd-sc-lbl">LỚP PHỤ TRÁCH</span>
            <div className="gvd-sc-ico" style={{ background: '#eff6ff', color: '#2563eb' }}>
              <BookOpen size={20} />
            </div>
          </div>
          <div className="gvd-sc-body">
            <span className="gvd-sc-num">{danhSachLop.length}</span>
            <span className="gvd-sc-unit" style={{ color: '#2563eb' }}>lớp học</span>
          </div>
        </div>

        <div className="gvd-stat-card">
          <div className="gvd-sc-top">
            <span className="gvd-sc-lbl">TỔNG SINH VIÊN</span>
            <div className="gvd-sc-ico" style={{ background: '#eef2ff', color: '#4f46e5' }}>
              <Users size={20} />
            </div>
          </div>
          <div className="gvd-sc-body">
            <span className="gvd-sc-num" style={{ color: '#4f46e5' }}>{tongSinhVien}</span>
            <span className="gvd-sc-unit">học viên</span>
          </div>
        </div>

        <div className="gvd-stat-card">
          <div className="gvd-sc-top">
            <span className="gvd-sc-lbl">BÀI TẬP ĐÃ GIAO</span>
            <div className="gvd-sc-ico" style={{ background: '#ecfdf5', color: '#059669' }}>
              <FileText size={20} />
            </div>
          </div>
          <div className="gvd-sc-body">
            <span className="gvd-sc-num" style={{ color: '#059669' }}>{danhSachBaiTap.length}</span>
            <span className="gvd-sc-unit">chủ đề</span>
          </div>
        </div>

        <div className={`gvd-stat-card ${baiChuaCham.length > 0 ? 'gvd-stat-card-alert' : ''}`}>
          <div className="gvd-sc-top">
            <span className="gvd-sc-lbl" style={{ color: baiChuaCham.length > 0 ? '#b45309' : '#64748b' }}>
              BÀI NỘP CHỜ CHẤM
            </span>
            <div 
              className="gvd-sc-ico" 
              style={{ 
                background: baiChuaCham.length > 0 ? '#f59e0b' : '#f1f5f9', 
                color: baiChuaCham.length > 0 ? '#ffffff' : '#64748b',
                boxShadow: baiChuaCham.length > 0 ? '0 4px 12px rgba(245, 158, 11, .3)' : 'none'
              }}
            >
              <CheckSquare size={20} />
            </div>
          </div>
          <div className="gvd-sc-body">
            <span className="gvd-sc-num" style={{ color: baiChuaCham.length > 0 ? '#b45309' : '#0f172a' }}>
              {baiChuaCham.length}
            </span>
            {baiChuaCham.length > 0 ? (
              <span className="gvd-sc-badge-urgent">
                Cần chấm gấp
              </span>
            ) : (
              <span className="gvd-sc-unit" style={{ color: '#059669' }}>Đã hoàn tất</span>
            )}
          </div>
        </div>
      </div>

      {/* 3. BALANCED MODERN DASHBOARD GRID (CỘT CHÍNH 8 VÀ CỘT PHỤ 4) */}
      <div className="gvd-grid">
        {/* LEFT COLUMN: MAIN WORKSPACE (8 COLS) */}
        <div className="gvd-left">
          {/* AI CARD: ĐÁNH GIÁ CHẤT LƯỢNG LỚP HỌC */}
          <div className="gvd-ai-card">
            <div className="gvd-ai-card-glow" />
            <div className="gvd-ai-card-hd">
              <div className="gvd-ai-card-title">
                <div className="gvd-ai-card-ico">
                  <Sparkles size={22} />
                </div>
                <div>
                  <div className="gvd-ai-card-row">
                    <h3 className="gvd-ai-card-h3">AI TRỢ GIẢNG & PHÂN TÍCH CHẤT LƯỢNG LỚP HỌC</h3>
                    <span className="gvd-ai-card-pill">
                      <Layers size={11} /> {danhSachLop.length} Lớp học
                    </span>
                    <span className="gvd-ai-card-pill gvd-pill-badge">
                      <Award size={11} /> Đánh giá bán tự động
                    </span>
                  </div>
                  <p className="gvd-ai-card-sub">
                    Trợ lý Gemini tự động tổng hợp phổ điểm, phát hiện sinh viên cần trợ giúp và đề xuất kế hoạch giảng dạy tối ưu.
                  </p>
                </div>
              </div>

              <div className="gvd-ai-card-btns">
                <button
                  onClick={handleLamMoiAi}
                  disabled={dangTaiAi || danhSachLop.length === 0}
                  className="gvd-ai-btn-ref"
                  title="Phân tích lại dữ liệu lớp học"
                >
                  <RefreshCw size={12} className={dangTaiAi ? 'animate-spin' : ''} />
                  <span>{dangTaiAi ? 'Đang phân tích...' : 'Làm mới phân tích'}</span>
                </button>
              </div>
            </div>

            {/* NỘI DUNG PHÂN TÍCH AI */}
            {aiBaoCao ? (
              <div className="gvd-ai-content-box">
                <div className="gvd-ai-summary-header">
                  <div className="gvd-ai-summary-title">
                    <CheckCircle2 size={16} style={{ color: '#2563eb' }} />
                    <span style={{ fontWeight: 800, fontSize: 13, color: '#0f172a' }}>
                      {aiBaoCao.tieuDe || 'Báo cáo tổng quan tiến độ học tập'}
                    </span>
                  </div>
                  <Link
                    to="/giao-vien/ai-phan-tich"
                    className="gvd-ai-link-detail"
                  >
                    <span>Xem báo cáo đầy đủ</span>
                    <ChevronRight size={13} />
                  </Link>
                </div>

                <div className="gvd-ai-summary-text" style={{ display: 'flex', flexDirection: 'column', gap: 6 }}>
                  {String(aiBaoCao.noiDung || '')
                    .replace(/```[\s\S]*?```/g, '')
                    .split(/\n+|(?=#{2,4}\s)|(?=\s-\s\*\*)/)
                    .map((line) => line.trim())
                    .filter(Boolean)
                    .slice(0, 8)
                    .map((line, idx) => {
                      const isHeading = /^#{1,4}\s*/.test(line);
                      const isBullet = /^[-*]\s+/.test(line);
                      const clean = line.replace(/^#{1,4}\s*/, '').replace(/^[-*]\s+/, '').replace(/`/g, '');
                      const parts = clean.split(/(\*\*[^*]+\*\*)/g);
                      const rendered = parts.map((part, i) =>
                        part.startsWith('**') && part.endsWith('**') ? (
                          <strong key={i} style={{ color: '#0f172a', fontWeight: 700 }}>
                            {part.slice(2, -2)}
                          </strong>
                        ) : (
                          <span key={i}>{part}</span>
                        )
                      );
                      if (isHeading) {
                        return (
                          <div key={idx} style={{ fontSize: 13, fontWeight: 700, color: '#1e293b', marginTop: idx === 0 ? 0 : 4 }}>
                            {rendered}
                          </div>
                        );
                      }
                      if (isBullet) {
                        return (
                          <div key={idx} style={{ display: 'flex', alignItems: 'flex-start', gap: 8, paddingLeft: 4, fontSize: 13, color: '#334155', lineHeight: 1.5 }}>
                            <span style={{ color: '#3b82f6', fontWeight: 700 }}>•</span>
                            <div>{rendered}</div>
                          </div>
                        );
                      }
                      return (
                        <div key={idx} style={{ fontSize: 13, color: '#334155', lineHeight: 1.5 }}>
                          {rendered}
                        </div>
                      );
                    })}
                </div>

                {aiBaoCao.danhSachGoiY && aiBaoCao.danhSachGoiY.length > 0 && (
                  <div className="gvd-ai-suggestions">
                    <div style={{ fontSize: 11, fontWeight: 800, textTransform: 'uppercase', color: '#475569', letterSpacing: 0.5, marginBottom: 8 }}>
                      Đề xuất sư phạm từ Trợ lý AI:
                    </div>
                    <div className="gvd-ai-sug-list">
                      {aiBaoCao.danhSachGoiY.map((gy, idx) => (
                        <div key={idx} className="gvd-ai-sug-item">
                          <span className="gvd-ai-sug-num">{idx + 1}</span>
                          <span className="gvd-ai-sug-txt">{gy}</span>
                        </div>
                      ))}
                    </div>
                  </div>
                )}
              </div>
            ) : (
              <div className="gvd-ai-empty-box">
                <div className="gvd-ai-empty-ico">
                  <Sparkles size={20} />
                </div>
                <div>
                  <h4 style={{ fontSize: 13, fontWeight: 700, color: '#0f172a', marginBottom: 2 }}>
                    Hệ thống AI Gemini sẵn sàng hỗ trợ
                  </h4>
                  <p style={{ fontSize: 12, color: '#64748b' }}>
                    Chọn tính năng &quot;AI Phân tích lớp&quot; để tạo báo cáo sức khỏe lớp học, phát hiện các điểm nghẽn kiến thức và sinh lộ trình bổ trợ cho sinh viên.
                  </p>
                </div>
                <Link
                  to="/giao-vien/ai-phan-tich"
                  className="gvd-ai-empty-btn"
                >
                  <span>Mở phân tích AI</span>
                  <ArrowRight size={13} />
                </Link>
              </div>
            )}
          </div>

          {/* WORKSPACE AREA: TABS & SEARCH */}
          <div className="gvd-work-card">
            <div className="gvd-work-header">
              <div className="gvd-tabs-nav">
                <button
                  onClick={() => setTabHienTai('lop-hoc')}
                  className={`gvd-tab-btn ${tabHienTai === 'lop-hoc' ? 'gvd-tab-btn-active' : ''}`}
                >
                  <BookOpen size={15} />
                  <span>Lớp học phụ trách</span>
                  <span className="gvd-tab-badge">{danhSachLop.length}</span>
                </button>

                <button
                  onClick={() => setTabHienTai('cho-cham')}
                  className={`gvd-tab-btn ${tabHienTai === 'cho-cham' ? 'gvd-tab-btn-amber-active' : ''}`}
                >
                  <CheckSquare size={15} />
                  <span>Bài chờ chấm</span>
                  {baiChuaCham.length > 0 && (
                    <span className="gvd-tab-badge-amber">{baiChuaCham.length}</span>
                  )}
                </button>

                <button
                  onClick={() => setTabHienTai('bai-tap')}
                  className={`gvd-tab-btn ${tabHienTai === 'bai-tap' ? 'gvd-tab-btn-indigo-active' : ''}`}
                >
                  <FileText size={15} />
                  <span>Bài tập đã giao</span>
                  <span className="gvd-tab-badge">{danhSachBaiTap.length}</span>
                </button>
              </div>

              {tabHienTai === 'lop-hoc' && (
                <div className="gvd-search-wrap">
                  <Search size={14} className="gvd-search-ico" />
                  <input
                    type="text"
                    placeholder="Tìm theo tên hoặc mã lớp..."
                    value={tuKhoaTimKiem}
                    onChange={(e) => setTuKhoaTimKiem(e.target.value)}
                    className="gvd-search-input"
                  />
                </div>
              )}
            </div>

            {/* TAB CONTENT 1: LỚP HỌC */}
            {tabHienTai === 'lop-hoc' && (
              <div style={{ padding: '20px 24px' }}>
                {lopLoc.length === 0 ? (
                  <div className="gvd-empty-state">
                    <div className="gvd-empty-state-ico">
                      <BookOpen size={24} />
                    </div>
                    <h3 className="gvd-empty-state-title">
                      {tuKhoaTimKiem ? 'Không tìm thấy lớp học phù hợp' : 'Bạn chưa khởi tạo lớp học nào'}
                    </h3>
                    <p className="gvd-empty-state-desc">
                      Tạo lớp học mới để cung cấp mã mời cho sinh viên tham gia và phân công bài tập.
                    </p>
                    <button
                      onClick={() => setMoModalTaoLop(true)}
                      className="gvd-btn-primary"
                      style={{ marginTop: 12 }}
                    >
                      <Plus size={15} strokeWidth={2.5} />
                      <span>Tạo lớp học ngay</span>
                    </button>
                  </div>
                ) : (
                  <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-5">
                    {lopLoc.map((lop) => (
                      <TheLopHoc key={lop.id} lop={lop} />
                    ))}
                  </div>
                )}
              </div>
            )}

            {/* TAB CONTENT 2: BÀI NỘP CHỜ CHẤM */}
            {tabHienTai === 'cho-cham' && (
              <div style={{ padding: '20px 24px' }}>
                {baiChuaCham.length === 0 ? (
                  <div className="gvd-empty-state">
                    <div className="gvd-empty-state-ico" style={{ background: '#ecfdf5', color: '#059669' }}>
                      <CheckCircle2 size={24} />
                    </div>
                    <h3 className="gvd-empty-state-title">Tuyệt vời! Toàn bộ bài nộp đã được chấm điểm</h3>
                    <p className="gvd-empty-state-desc">Không còn bài nộp nào đang chờ duyệt chấm điểm.</p>
                  </div>
                ) : (
                  <div className="gvd-submission-list">
                    {baiChuaCham.map((bn) => (
                      <div key={bn.id} className="gvd-submission-item">
                        <div className="gvd-sub-info">
                          <div className="gvd-sub-student-row">
                            <span className="gvd-sub-student-name">{bn.sinhVien?.hoTen || 'Sinh viên'}</span>
                            <span className="gvd-sub-dot">•</span>
                            <span className="gvd-sub-class-badge">{bn.tenLop || 'Lớp học'}</span>
                          </div>
                          <p className="gvd-sub-title">{bn.tieuDeBaiTap}</p>
                          <div className="gvd-sub-meta">
                            <span className="gvd-sub-meta-item">
                              <Clock size={12} />
                              {new Date(bn.ngayNop).toLocaleString('vi-VN')}
                            </span>
                            {bn.tepNop && (
                              <span className="gvd-sub-file-badge">
                                Có tệp đính kèm
                              </span>
                            )}
                          </div>
                        </div>

                        <Link
                          to={`/giao-vien/bai-tap/${bn.baiTapId}`}
                          className="gvd-btn-grade-now"
                        >
                          <CheckSquare size={14} />
                          <span>Chấm điểm</span>
                          <ArrowRight size={14} />
                        </Link>
                      </div>
                    ))}
                  </div>
                )}
              </div>
            )}

            {/* TAB CONTENT 3: BÀI TẬP ĐÃ GIAO */}
            {tabHienTai === 'bai-tap' && (
              <div style={{ padding: '20px 24px' }}>
                <div style={{ display: 'flex', justifyContent: 'flex-end', marginBottom: 16 }}>
                  <Link
                    to="/giao-vien/tao-bai-tap"
                    className="gvd-btn-primary"
                  >
                    <Plus size={14} strokeWidth={2.5} />
                    <span>Tạo bài tập mới</span>
                  </Link>
                </div>

                {danhSachBaiTap.length === 0 ? (
                  <div className="gvd-empty-state">
                    <p className="gvd-empty-state-desc">Chưa có bài tập nào được tạo cho các lớp học.</p>
                  </div>
                ) : (
                  <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                    {danhSachBaiTap.map((bt) => (
                      <div key={bt.id} className="gvd-assignment-card">
                        <div className="gvd-as-top">
                          <div>
                            <span className="gvd-as-class-badge">
                              {bt.tenLop || 'Lớp học'}
                            </span>
                            <h4 className="gvd-as-title">{bt.tieuDe}</h4>
                          </div>
                          <span className="gvd-as-points">
                            {bt.diemToiDa || 10}đ
                          </span>
                        </div>

                        <p className="gvd-as-desc">
                          {bt.noiDung}
                        </p>

                        <div className="gvd-as-bottom">
                          <span className="gvd-as-deadline">
                            Hạn: {new Date(bt.hanNop).toLocaleString('vi-VN')}
                          </span>
                          <Link
                            to={`/giao-vien/bai-tap/${bt.id}`}
                            className="gvd-as-link"
                          >
                            <span>Xem bài nộp</span>
                            <ChevronRight size={14} />
                          </Link>
                        </div>
                      </div>
                    ))}
                  </div>
                )}
              </div>
            )}
          </div>
        </div>

        {/* RIGHT COLUMN: SIDEBAR WIDGETS (4 COLS) */}
        <div className="gvd-right">
          {/* WIDGET 1: TIẾN ĐỘ CHẤM ĐIỂM HỆ THỐNG */}
          <div className="gvd-widget">
            <div className="gvd-whd">
              <div className="gvd-wtit">
                <BarChart3 size={16} style={{ color: '#2563eb' }} />
                <h3>Tiến độ chấm điểm</h3>
              </div>
              <span className="gvd-wbadge-active">Hoạt động</span>
            </div>

            <div className="gvd-progov">
              <div className="gvd-pcirc">
                <svg width="92" height="92" viewBox="0 0 92 92" style={{ transform: 'rotate(-90deg)' }}>
                  <circle
                    cx="46"
                    cy="46"
                    r="34"
                    fill="none"
                    stroke="#f1f5f9"
                    strokeWidth="8"
                  />
                  <circle
                    cx="46"
                    cy="46"
                    r="34"
                    fill="none"
                    stroke="#2563eb"
                    strokeWidth="8"
                    strokeLinecap="round"
                    strokeDasharray={circumference}
                    strokeDashoffset={circumference * (1 - tyLeChamDiem / 100)}
                    style={{ transition: 'stroke-dashoffset 0.6s ease' }}
                  />
                </svg>
                <div className="gvd-pinr">
                  <span className="gvd-ppct">{tyLeChamDiem}%</span>
                  <span className="gvd-plbl2">Đã chấm</span>
                </div>
              </div>

              <div className="gvd-pstats">
                <div className="gvd-pst">
                  <span className="gvd-pdot" style={{ background: '#3b82f6' }} />
                  <span className="gvd-plbls">Lớp học:</span>
                  <span className="gvd-pval">{danhSachLop.length} lớp</span>
                </div>
                <div className="gvd-pst">
                  <span className="gvd-pdot" style={{ background: '#10b981' }} />
                  <span className="gvd-plbls">Tổng bài nộp:</span>
                  <span className="gvd-pval">{danhSachBaiNop.length} bài</span>
                </div>
                <div className="gvd-pst">
                  <span className="gvd-pdot" style={{ background: '#059669' }} />
                  <span className="gvd-plbls">Đã chấm:</span>
                  <span className="gvd-pval">{baiDaCham.length} bài</span>
                </div>
                <div className="gvd-pst">
                  <span className="gvd-pdot" style={{ background: '#f59e0b' }} />
                  <span className="gvd-plbls">Chờ chấm:</span>
                  <span className="gvd-pval" style={{ color: baiChuaCham.length > 0 ? '#b45309' : '#0f172a' }}>
                    {baiChuaCham.length} bài
                  </span>
                </div>
              </div>
            </div>

            <div className="gvd-prog-advice">
              <CheckCircle2 size={13} style={{ color: '#10b981', flexShrink: 0, marginTop: 2 }} />
              <span>
                {baiChuaCham.length > 0
                  ? `Còn ${baiChuaCham.length} bài nộp cần đánh giá. Trợ lý AI sẵn sàng chấm tự động!`
                  : 'Xuất sắc! Tất cả bài nộp của sinh viên đã được chấm điểm đầy đủ.'}
              </span>
            </div>
          </div>

          {/* WIDGET 2: LỊCH THÁNG & HẠN NỘP BÀI TẬP */}
          <div className="gvd-widget">
            <div className="gvd-whd">
              <div className="gvd-wtit">
                <Calendar size={16} style={{ color: '#2563eb' }} />
                <h3>Lịch giảng dạy & Hạn nộp</h3>
              </div>
              <span className="gvd-wlink-sub">{tenThangText}</span>
            </div>

            <div className="gvd-cal">
              <div className="gvd-calgrid">
                {['T2', 'T3', 'T4', 'T5', 'T6', 'T7', 'CN'].map(d => (
                  <span key={d} className="gvd-cdow">{d}</span>
                ))}
                {cacNgayLich.map((item, idx) => {
                  const isToday = item.loai === 'today';
                  const isDiffMonth = item.loai === 'prev' || item.loai === 'next';
                  const itemYear = item.loai === 'prev' ? (thangHienTai === 0 ? namHienTai - 1 : namHienTai) : item.loai === 'next' ? (thangHienTai === 11 ? namHienTai + 1 : namHienTai) : namHienTai;
                  const itemMonth = item.loai === 'prev' ? (thangHienTai === 0 ? 11 : thangHienTai - 1) : item.loai === 'next' ? (thangHienTai === 11 ? 0 : thangHienTai + 1) : thangHienTai;
                  const dateKey = `${itemYear}-${itemMonth}-${item.ngay}`;
                  const dsBaiCuaNgay = !isDiffMonth ? tapHopNgayCoBai[dateKey] : null;
                  const coHanBai = !!(dsBaiCuaNgay && dsBaiCuaNgay.length > 0);

                  return (
                    <span
                      key={idx}
                      title={coHanBai ? `Ngày ${item.ngay}: Hạn nộp bài tập (${dsBaiCuaNgay.join('; ')})` : undefined}
                      className={
                        isToday
                          ? 'gvd-ctoday'
                          : isDiffMonth
                          ? 'gvd-cprev'
                          : 'gvd-cday'
                      }
                    >
                      {item.ngay}
                      {isToday && <i className="gvd-cdot" />}
                      {coHanBai && <i className={`gvd-cdot-red ${isToday ? 'gvd-cdot-red-today' : ''}`} />}
                    </span>
                  );
                })}
              </div>

              <div className="gvd-calleg">
                <span className="gvd-clegl">
                  <i style={{ display: 'inline-block', width: 6, height: 6, borderRadius: '50%', background: '#2563eb' }} />
                  Hôm nay ({ngayTrongThang})
                </span>
                <span className="gvd-clegl">
                  <i style={{ display: 'inline-block', width: 6, height: 6, borderRadius: '50%', background: '#ef4444' }} />
                  Hạn nộp bài
                </span>
              </div>
            </div>
          </div>

          {/* WIDGET 3: THAO TÁC NHANH */}
          <div className="gvd-widget">
            <div className="gvd-whd">
              <div className="gvd-wtit">
                <Sparkles size={16} style={{ color: '#2563eb' }} />
                <h3>Thao tác quản trị nhanh</h3>
              </div>
            </div>

            <div className="gvd-quick-links">
              <button
                onClick={() => setMoModalTaoLop(true)}
                className="gvd-quick-btn"
              >
                <div className="gvd-qb-ico" style={{ background: '#eff6ff', color: '#2563eb' }}>
                  <Plus size={16} />
                </div>
                <div className="gvd-qb-txt">
                  <strong>Khởi tạo lớp học mới</strong>
                  <span>Tạo mã mời và cấu hình môn</span>
                </div>
                <ChevronRight size={14} style={{ color: '#94a3b8' }} />
              </button>

              <Link
                to="/giao-vien/tao-bai-tap"
                className="gvd-quick-btn"
              >
                <div className="gvd-qb-ico" style={{ background: '#ecfdf5', color: '#059669' }}>
                  <FileText size={16} />
                </div>
                <div className="gvd-qb-txt">
                  <strong>Giao bài tập mới</strong>
                  <span>Thiết lập rubric và hạn nộp</span>
                </div>
                <ChevronRight size={14} style={{ color: '#94a3b8' }} />
              </Link>

              <Link
                to="/giao-vien/sinh-vien"
                className="gvd-quick-btn"
              >
                <div className="gvd-qb-ico" style={{ background: '#eef2ff', color: '#4f46e5' }}>
                  <Users size={16} />
                </div>
                <div className="gvd-qb-txt">
                  <strong>Quản lý danh sách sinh viên</strong>
                  <span>Danh bạ và tình hình nộp bài</span>
                </div>
                <ChevronRight size={14} style={{ color: '#94a3b8' }} />
              </Link>

              <Link
                to="/giao-vien/ai-phan-tich"
                className="gvd-quick-btn"
              >
                <div className="gvd-qb-ico" style={{ background: '#faf5ff', color: '#7c3aed' }}>
                  <BarChart3 size={16} />
                </div>
                <div className="gvd-qb-txt">
                  <strong>AI Phân tích lớp học</strong>
                  <span>Phổ điểm & Đề xuất sư phạm</span>
                </div>
                <ChevronRight size={14} style={{ color: '#94a3b8' }} />
              </Link>
            </div>
          </div>
        </div>
      </div>

      {/* 4. MODAL: TẠO LỚP HỌC MỚI */}
      {moModalTaoLop && (
        <div className="fixed inset-0 z-50 flex items-center justify-center bg-slate-900/40 backdrop-blur-xs p-4">
          <div className="w-full max-w-md rounded-3xl bg-white p-6 shadow-2xl space-y-5 animate-in fade-in zoom-in-95 duration-150">
            <div className="flex items-center justify-between pb-3 border-b border-slate-100">
              <div className="flex items-center gap-2.5">
                <div className="p-2 rounded-xl bg-blue-50 text-blue-600">
                  <BookOpen className="w-5 h-5" />
                </div>
                <div>
                  <h3 className="text-base font-extrabold text-slate-800">Tạo lớp học mới</h3>
                  <p className="text-xs text-slate-400">Khởi tạo không gian học tập cho sinh viên</p>
                </div>
              </div>
              <button
                onClick={() => setMoModalTaoLop(false)}
                className="p-1 rounded-lg text-slate-400 hover:text-slate-600 hover:bg-slate-100 transition"
              >
                <X className="w-5 h-5" />
              </button>
            </div>

            {loiTaoLop && (
              <div className="p-3 text-xs font-semibold text-rose-700 bg-rose-50 border border-rose-200 rounded-xl">
                {loiTaoLop}
              </div>
            )}

            <form onSubmit={handleTaoLop} className="space-y-4">
              <div>
                <label className="block text-xs font-bold text-slate-700 mb-1">
                  Tên lớp học <span className="text-rose-500">*</span>
                </label>
                <input
                  type="text"
                  required
                  placeholder="Ví dụ: Lập trình Java Nâng Cao - Nhóm 02"
                  value={tenLopMoi}
                  onChange={(e) => setTenLopMoi(e.target.value)}
                  className="w-full px-3.5 py-2.5 text-xs font-medium bg-slate-50 border border-slate-200 rounded-xl focus:bg-white focus:border-blue-600 outline-none transition"
                />
              </div>

              <div>
                <label className="block text-xs font-bold text-slate-700 mb-1">
                  Mã lớp học (Tùy chọn - Tự động tạo nếu để trống)
                </label>
                <input
                  type="text"
                  placeholder="Ví dụ: JAVA2026_N02"
                  value={maLopMoi}
                  onChange={(e) => setMaLopMoi(e.target.value.toUpperCase())}
                  className="w-full px-3.5 py-2.5 text-xs font-mono font-medium bg-slate-50 border border-slate-200 rounded-xl focus:bg-white focus:border-blue-600 outline-none transition uppercase"
                />
              </div>

              <div>
                <label className="block text-xs font-bold text-slate-700 mb-1">
                  Mô tả học phần
                </label>
                <textarea
                  rows="3"
                  placeholder="Giới thiệu về mục tiêu môn học, giáo trình tham khảo..."
                  value={moTaMoi}
                  onChange={(e) => setMoTaMoi(e.target.value)}
                  className="w-full px-3.5 py-2.5 text-xs font-medium bg-slate-50 border border-slate-200 rounded-xl focus:bg-white focus:border-blue-600 outline-none transition resize-none"
                />
              </div>

              <div className="flex items-center justify-end gap-2 pt-3 border-t border-slate-100">
                <button
                  type="button"
                  onClick={() => setMoModalTaoLop(false)}
                  className="px-4 py-2.5 rounded-xl text-xs font-bold text-slate-600 hover:bg-slate-100 transition"
                >
                  Hủy bỏ
                </button>
                <button
                  type="submit"
                  disabled={dangTaoLop}
                  className="px-5 py-2.5 rounded-xl text-xs font-bold text-white bg-blue-600 hover:bg-blue-700 shadow-md shadow-blue-600/20 transition disabled:opacity-50"
                >
                  {dangTaoLop ? 'Đang tạo lớp...' : 'Tạo lớp học'}
                </button>
              </div>
            </form>
          </div>
        </div>
      )}

      {/* STYLED COMPONENTS - ĐỒNG BỘ 100% VISUAL THEME VỚI SINH VIÊN */}
      <style>{`
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');
        
        .gvd {
          font-family: 'Inter', system-ui, -apple-system, sans-serif;
          max-width: 1560px;
          margin: 0 auto;
          padding-bottom: 50px;
          display: flex;
          flex-direction: column;
          gap: 22px;
          animation: gvdFU .4s ease both;
        }

        @keyframes gvdFU {
          from { opacity: 0; transform: translateY(10px); }
          to { opacity: 1; transform: translateY(0); }
        }

        /* HERO BANNER - PRISTINE CLEAN WHITE THEME */
        .gvd-hero {
          position: relative;
          background: #ffffff;
          border-radius: 28px;
          padding: 32px 36px;
          border: 1px solid #e2e8f0;
          box-shadow: 0 4px 25px -4px rgba(15, 23, 42, 0.05), 0 2px 8px -2px rgba(15, 23, 42, 0.02);
        }

        .gvd-hero-inner {
          position: relative;
          z-index: 1;
          display: flex;
          align-items: center;
          justify-content: space-between;
          gap: 28px;
          flex-wrap: wrap;
        }

        .gvd-hero-l {
          flex: 1;
          min-width: 280px;
        }

        .gvd-greet-badge {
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

        .gvd-rank-badge {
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

        .gvd-hero-h1 {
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

        .gvd-hero-name {
          color: #0f172a;
        }

        .gvd-hero-p {
          font-size: 14px;
          color: #64748b;
          max-width: 600px;
          line-height: 1.6;
          margin-bottom: 18px;
          font-weight: 400;
        }

        .gvd-hero-actions-row {
          display: flex;
          align-items: center;
          gap: 10px;
          flex-wrap: wrap;
        }

        .gvd-btn-primary {
          display: inline-flex;
          align-items: center;
          gap: 7px;
          background: #2563eb;
          color: #ffffff;
          padding: 9px 18px;
          border-radius: 14px;
          font-size: 13px;
          font-weight: 700;
          border: none;
          cursor: pointer;
          transition: all .2s;
          box-shadow: 0 4px 14px rgba(37, 99, 235, .25);
        }

        .gvd-btn-primary:hover {
          background: #1d4ed8;
          transform: translateY(-1px);
        }

        .gvd-btn-secondary {
          display: inline-flex;
          align-items: center;
          gap: 7px;
          background: #f8fafc;
          color: #334155;
          padding: 9px 16px;
          border-radius: 14px;
          font-size: 13px;
          font-weight: 700;
          border: 1px solid #e2e8f0;
          text-decoration: none;
          transition: all .2s;
        }

        .gvd-btn-secondary:hover {
          background: #f1f5f9;
          color: #0f172a;
          border-color: #cbd5e1;
        }

        .gvd-btn-accent {
          display: inline-flex;
          align-items: center;
          gap: 7px;
          background: #eff6ff;
          color: #1d4ed8;
          padding: 9px 16px;
          border-radius: 14px;
          font-size: 13px;
          font-weight: 700;
          border: 1px solid #bfdbfe;
          text-decoration: none;
          transition: all .2s;
        }

        .gvd-btn-accent:hover {
          background: #dbeafe;
        }

        .gvd-hero-date {
          display: inline-flex;
          align-items: center;
          gap: 7px;
          font-size: 12px;
          font-weight: 600;
          color: #475569;
          background: #f8fafc;
          padding: 7px 14px;
          border-radius: 12px;
          border: 1px solid #e2e8f0;
          margin-left: auto;
        }

        .gvd-hero-r {
          flex-shrink: 0;
          max-width: 380px;
        }

        .gvd-hero-status-box {
          background: linear-gradient(135deg, #f8fafc 0%, #eff6ff 100%);
          border: 1px solid #dbeafe;
          border-radius: 20px;
          padding: 18px 20px;
          display: flex;
          flex-direction: column;
          gap: 10px;
          box-shadow: 0 4px 16px rgba(37, 99, 235, 0.05);
        }

        .gvd-hsb-row {
          display: flex;
          align-items: center;
          gap: 8px;
        }

        .gvd-hsb-dot {
          width: 8px;
          height: 8px;
          border-radius: 50%;
          background: #10b981;
          box-shadow: 0 0 0 3px rgba(16, 185, 129, 0.2);
        }

        .gvd-hsb-title {
          font-size: 13px;
          font-weight: 800;
          color: #0f172a;
        }

        .gvd-hsb-badge {
          margin-left: auto;
          font-size: 10px;
          font-weight: 800;
          background: #dcfce7;
          color: #15803d;
          padding: 2px 8px;
          border-radius: 100px;
        }

        .gvd-hsb-desc {
          font-size: 11.5px;
          color: #64748b;
          line-height: 1.5;
        }

        .gvd-hsb-tags {
          display: flex;
          align-items: center;
          gap: 6px;
          flex-wrap: wrap;
          padding-top: 4px;
        }

        .gvd-hsb-tag {
          font-size: 10.5px;
          font-weight: 700;
          background: #ffffff;
          border: 1px solid #e2e8f0;
          color: #334155;
          padding: 2px 8px;
          border-radius: 6px;
        }

        /* 4 STATS CARDS */
        .gvd-stats-grid {
          display: grid;
          grid-template-columns: repeat(4, 1fr);
          gap: 18px;
        }

        @media (max-width: 900px) {
          .gvd-stats-grid {
            grid-template-columns: repeat(2, 1fr);
            gap: 12px;
          }
        }

        @media (max-width: 500px) {
          .gvd-stats-grid {
            grid-template-columns: repeat(2, 1fr);
            gap: 10px;
          }
          .gvd-stat-card {
            padding: 14px;
            border-radius: 16px;
          }
          .gvd-sc-num {
            font-size: 22px;
          }
          .gvd-sc-ico {
            width: 32px;
            height: 32px;
            border-radius: 10px;
          }
        }

        .gvd-stat-card {
          background: #ffffff;
          border: 1px solid #e2e8f0;
          border-radius: 22px;
          padding: 20px 22px;
          box-shadow: 0 2px 10px rgba(0, 0, 0, .03);
          transition: all .2s;
        }

        .gvd-stat-card:hover {
          border-color: #cbd5e1;
          transform: translateY(-2px);
          box-shadow: 0 6px 20px rgba(0, 0, 0, .05);
        }

        .gvd-stat-card-alert {
          border-color: #fde68a;
          background: #fffdf5;
        }

        .gvd-sc-top {
          display: flex;
          align-items: center;
          justify-content: space-between;
          margin-bottom: 12px;
        }

        .gvd-sc-lbl {
          font-size: 11px;
          font-weight: 800;
          color: #94a3b8;
          letter-spacing: .5px;
        }

        .gvd-sc-ico {
          width: 40px;
          height: 40px;
          border-radius: 12px;
          display: flex;
          align-items: center;
          justify-content: center;
        }

        .gvd-sc-body {
          display: flex;
          align-items: baseline;
          gap: 8px;
        }

        .gvd-sc-num {
          font-size: 28px;
          font-weight: 900;
          color: #0f172a;
          line-height: 1;
        }

        .gvd-sc-unit {
          font-size: 12px;
          font-weight: 600;
          color: #64748b;
        }

        .gvd-sc-badge-urgent {
          font-size: 10px;
          font-weight: 800;
          background: #fee2e2;
          color: #b91c1c;
          padding: 2px 8px;
          border-radius: 6px;
          animation: pulse 2s infinite;
        }

        /* GRID LAYOUT: 1.55fr 360px */
        .gvd-grid {
          display: grid;
          grid-template-columns: 1.55fr 360px;
          gap: 22px;
          align-items: start;
        }

        @media (max-width: 1200px) {
          .gvd-grid {
            grid-template-columns: 1fr;
          }
        }

        .gvd-left {
          display: flex;
          flex-direction: column;
          gap: 22px;
        }

        .gvd-right {
          display: flex;
          flex-direction: column;
          gap: 20px;
          position: sticky;
          top: 80px;
        }

        /* AI CARD */
        .gvd-ai-card {
          position: relative;
          background: #ffffff;
          border-radius: 26px;
          padding: 24px 26px;
          border: 1px solid #e2e8f0;
          box-shadow: 0 4px 20px rgba(0, 0, 0, .05);
          overflow: hidden;
          display: flex;
          flex-direction: column;
          gap: 18px;
        }

        .gvd-ai-card-glow {
          position: absolute;
          top: 0;
          right: 0;
          width: 280px;
          height: 180px;
          background: radial-gradient(circle, rgba(59, 130, 246, .12) 0%, transparent 70%);
          pointer-events: none;
        }

        .gvd-ai-card-hd {
          display: flex;
          align-items: flex-start;
          justify-content: space-between;
          gap: 16px;
          flex-wrap: wrap;
          padding-bottom: 16px;
          border-bottom: 1px solid #f1f5f9;
        }

        .gvd-ai-card-title {
          display: flex;
          align-items: flex-start;
          gap: 14px;
        }

        .gvd-ai-card-ico {
          width: 44px;
          height: 44px;
          background: linear-gradient(135deg, #2563eb, #4f46e5);
          color: #fff;
          border-radius: 14px;
          display: flex;
          align-items: center;
          justify-content: center;
          flex-shrink: 0;
          box-shadow: 0 4px 12px rgba(37, 99, 235, .3);
        }

        .gvd-ai-card-row {
          display: flex;
          align-items: center;
          gap: 8px;
          flex-wrap: wrap;
        }

        .gvd-ai-card-h3 {
          font-size: 15px;
          font-weight: 900;
          color: #0f172a;
          letter-spacing: .5px;
          text-transform: uppercase;
        }

        .gvd-ai-card-pill {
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

        .gvd-pill-badge {
          background: #faf5ff;
          border-color: #e9d5ff;
          color: #7c3aed;
        }

        .gvd-ai-card-sub {
          font-size: 13px;
          color: #64748b;
          margin-top: 4px;
          line-height: 1.5;
          max-width: 620px;
        }

        .gvd-ai-card-btns {
          display: flex;
          gap: 8px;
          flex-wrap: wrap;
        }

        .gvd-ai-btn-ref {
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

        .gvd-ai-btn-ref:hover:not(:disabled) {
          background: #f1f5f9;
          color: #0f172a;
          border-color: #cbd5e1;
        }

        .gvd-ai-content-box {
          background: #f8fafc;
          border: 1px solid #e2e8f0;
          border-radius: 18px;
          padding: 16px 20px;
          display: flex;
          flex-direction: column;
          gap: 12px;
        }

        .gvd-ai-summary-header {
          display: flex;
          align-items: center;
          justify-content: space-between;
          gap: 12px;
          flex-wrap: wrap;
        }

        .gvd-ai-summary-title {
          display: flex;
          align-items: center;
          gap: 8px;
        }

        .gvd-ai-link-detail {
          font-size: 12px;
          font-weight: 700;
          color: #2563eb;
          text-decoration: none;
          display: inline-flex;
          align-items: center;
          gap: 4px;
          transition: all .15s;
        }

        .gvd-ai-link-detail:hover {
          color: #1d4ed8;
          text-decoration: underline;
        }

        .gvd-ai-summary-text {
          font-size: 13px;
          color: #334155;
          line-height: 1.6;
        }

        .gvd-ai-suggestions {
          border-top: 1px solid #e2e8f0;
          padding-top: 12px;
        }

        .gvd-ai-sug-list {
          display: flex;
          flex-direction: column;
          gap: 8px;
        }

        .gvd-ai-sug-item {
          display: flex;
          align-items: flex-start;
          gap: 10px;
          font-size: 12.5px;
          color: #1e293b;
          line-height: 1.5;
        }

        .gvd-ai-sug-num {
          width: 20px;
          height: 20px;
          border-radius: 6px;
          background: #eff6ff;
          color: #2563eb;
          font-size: 11px;
          font-weight: 800;
          display: flex;
          align-items: center;
          justify-content: center;
          flex-shrink: 0;
          margin-top: 1px;
        }

        .gvd-ai-empty-box {
          background: #f8fafc;
          border: 1px dashed #cbd5e1;
          border-radius: 18px;
          padding: 20px;
          display: flex;
          align-items: center;
          gap: 16px;
          flex-wrap: wrap;
        }

        .gvd-ai-empty-ico {
          width: 40px;
          height: 40px;
          border-radius: 12px;
          background: #eff6ff;
          color: #2563eb;
          display: flex;
          align-items: center;
          justify-content: center;
          flex-shrink: 0;
        }

        .gvd-ai-empty-btn {
          margin-left: auto;
          display: inline-flex;
          align-items: center;
          gap: 6px;
          padding: 8px 14px;
          background: #ffffff;
          border: 1px solid #cbd5e1;
          border-radius: 12px;
          font-size: 12px;
          font-weight: 700;
          color: #2563eb;
          text-decoration: none;
          transition: all .2s;
        }

        .gvd-ai-empty-btn:hover {
          background: #eff6ff;
          border-color: #bfdbfe;
        }

        /* WORKSPACE CARD & TABS */
        .gvd-work-card {
          background: #ffffff;
          border: 1px solid #e2e8f0;
          border-radius: 26px;
          box-shadow: 0 4px 20px rgba(0, 0, 0, .05);
          overflow: hidden;
        }

        .gvd-work-header {
          padding: 16px 24px;
          border-bottom: 1px solid #f1f5f9;
          display: flex;
          align-items: center;
          justify-content: space-between;
          gap: 16px;
          flex-wrap: wrap;
        }

        .gvd-tabs-nav {
          display: flex;
          align-items: center;
          gap: 8px;
          flex-wrap: wrap;
        }

        .gvd-tab-btn {
          display: inline-flex;
          align-items: center;
          gap: 8px;
          padding: 9px 16px;
          border-radius: 14px;
          font-size: 13px;
          font-weight: 700;
          color: #64748b;
          background: transparent;
          border: 1px solid transparent;
          cursor: pointer;
          transition: all .2s;
        }

        .gvd-tab-btn:hover {
          color: #0f172a;
          background: #f8fafc;
        }

        .gvd-tab-btn-active {
          color: #ffffff !important;
          background: #2563eb !important;
          box-shadow: 0 4px 12px rgba(37, 99, 235, .25);
        }

        .gvd-tab-btn-amber-active {
          color: #ffffff !important;
          background: #d97706 !important;
          box-shadow: 0 4px 12px rgba(217, 119, 6, .25);
        }

        .gvd-tab-btn-indigo-active {
          color: #ffffff !important;
          background: #4f46e5 !important;
          box-shadow: 0 4px 12px rgba(79, 70, 229, .25);
        }

        .gvd-tab-badge {
          font-size: 11px;
          font-weight: 800;
          padding: 2px 7px;
          border-radius: 100px;
          background: #eff6ff;
          color: #2563eb;
        }

        .gvd-tab-btn-active .gvd-tab-badge {
          background: rgba(255, 255, 255, 0.25);
          color: #ffffff;
        }

        .gvd-tab-badge-amber {
          font-size: 11px;
          font-weight: 800;
          padding: 2px 7px;
          border-radius: 100px;
          background: #fef3c7;
          color: #b45309;
        }

        .gvd-tab-btn-amber-active .gvd-tab-badge-amber {
          background: #ffffff;
          color: #b45309;
        }

        .gvd-search-wrap {
          position: relative;
          min-width: 240px;
        }

        .gvd-search-ico {
          position: absolute;
          left: 12px;
          top: 11px;
          color: #94a3b8;
        }

        .gvd-search-input {
          width: 100%;
          padding: 8px 14px 8px 36px;
          font-size: 12.5px;
          background: #f8fafc;
          border: 1px solid #e2e8f0;
          border-radius: 12px;
          outline: none;
          transition: all .2s;
        }

        .gvd-search-input:focus {
          background: #ffffff;
          border-color: #2563eb;
          box-shadow: 0 0 0 3px rgba(37, 99, 235, .1);
        }

        /* EMPTY STATE */
        .gvd-empty-state {
          padding: 40px 20px;
          text-align: center;
          display: flex;
          flex-direction: column;
          align-items: center;
          gap: 8px;
        }

        .gvd-empty-state-ico {
          width: 52px;
          height: 52px;
          border-radius: 16px;
          background: #eff6ff;
          color: #2563eb;
          display: flex;
          align-items: center;
          justify-content: center;
          margin-bottom: 4px;
        }

        .gvd-empty-state-title {
          font-size: 15px;
          font-weight: 800;
          color: #0f172a;
        }

        .gvd-empty-state-desc {
          font-size: 13px;
          color: #64748b;
          max-width: 380px;
        }

        /* SUBMISSION LIST */
        .gvd-submission-list {
          display: flex;
          flex-direction: column;
          gap: 10px;
        }

        .gvd-submission-item {
          background: #ffffff;
          border: 1px solid #e2e8f0;
          border-radius: 18px;
          padding: 16px 20px;
          display: flex;
          align-items: center;
          justify-content: space-between;
          gap: 16px;
          transition: all .2s;
        }

        .gvd-submission-item:hover {
          border-color: #cbd5e1;
          box-shadow: 0 4px 14px rgba(0, 0, 0, .03);
          transform: translateY(-1px);
        }

        .gvd-sub-info {
          flex: 1;
        }

        .gvd-sub-student-row {
          display: flex;
          align-items: center;
          gap: 8px;
          margin-bottom: 3px;
        }

        .gvd-sub-student-name {
          font-size: 14px;
          font-weight: 800;
          color: #0f172a;
        }

        .gvd-sub-dot {
          color: #cbd5e1;
        }

        .gvd-sub-class-badge {
          font-size: 11px;
          font-weight: 700;
          background: #eff6ff;
          color: #1d4ed8;
          padding: 2px 8px;
          border-radius: 6px;
        }

        .gvd-sub-title {
          font-size: 13px;
          color: #334155;
          font-weight: 600;
          margin-bottom: 4px;
        }

        .gvd-sub-meta {
          display: flex;
          align-items: center;
          gap: 12px;
          font-size: 11.5px;
          color: #94a3b8;
        }

        .gvd-sub-meta-item {
          display: flex;
          align-items: center;
          gap: 4px;
        }

        .gvd-sub-file-badge {
          background: #f1f5f9;
          color: #475569;
          padding: 1px 6px;
          border-radius: 4px;
          font-size: 10.5px;
          font-weight: 600;
        }

        .gvd-btn-grade-now {
          display: inline-flex;
          align-items: center;
          gap: 6px;
          background: #d97706;
          color: #ffffff;
          padding: 8px 16px;
          border-radius: 12px;
          font-size: 12.5px;
          font-weight: 700;
          text-decoration: none;
          transition: all .2s;
          box-shadow: 0 4px 12px rgba(217, 119, 6, .2);
          white-space: nowrap;
        }

        .gvd-btn-grade-now:hover {
          background: #b45309;
          transform: translateY(-1px);
        }

        /* ASSIGNMENT CARD */
        .gvd-assignment-card {
          background: #ffffff;
          border: 1px solid #e2e8f0;
          border-radius: 20px;
          padding: 18px 20px;
          display: flex;
          flex-direction: column;
          gap: 10px;
          transition: all .2s;
        }

        .gvd-assignment-card:hover {
          border-color: #bfdbfe;
          box-shadow: 0 4px 16px rgba(37, 99, 235, .06);
          transform: translateY(-1px);
        }

        .gvd-as-top {
          display: flex;
          align-items: flex-start;
          justify-content: space-between;
          gap: 12px;
        }

        .gvd-as-class-badge {
          font-size: 10.5px;
          font-weight: 800;
          text-transform: uppercase;
          color: #2563eb;
          background: #eff6ff;
          padding: 2px 7px;
          border-radius: 6px;
        }

        .gvd-as-title {
          font-size: 14px;
          font-weight: 800;
          color: #0f172a;
          margin-top: 4px;
        }

        .gvd-as-points {
          font-size: 12px;
          font-weight: 800;
          color: #64748b;
          background: #f1f5f9;
          padding: 3px 8px;
          border-radius: 8px;
          white-space: nowrap;
        }

        .gvd-as-desc {
          font-size: 12.5px;
          color: #64748b;
          line-height: 1.5;
          display: -webkit-box;
          -webkit-line-clamp: 2;
          -webkit-box-orient: vertical;
          overflow: hidden;
        }

        .gvd-as-bottom {
          display: flex;
          align-items: center;
          justify-content: space-between;
          padding-top: 10px;
          border-top: 1px solid #f1f5f9;
          font-size: 11.5px;
        }

        .gvd-as-deadline {
          color: #94a3b8;
        }

        .gvd-as-link {
          font-weight: 700;
          color: #2563eb;
          text-decoration: none;
          display: inline-flex;
          align-items: center;
          gap: 2px;
        }

        .gvd-as-link:hover {
          color: #1d4ed8;
          text-decoration: underline;
        }

        /* RIGHT WIDGETS */
        .gvd-widget {
          background: #ffffff;
          border: 1px solid #e2e8f0;
          border-radius: 24px;
          padding: 22px;
          box-shadow: 0 4px 18px rgba(0, 0, 0, .04);
        }

        .gvd-whd {
          display: flex;
          align-items: center;
          justify-content: space-between;
          margin-bottom: 16px;
        }

        .gvd-wtit {
          display: flex;
          align-items: center;
          gap: 8px;
        }

        .gvd-wtit h3 {
          font-size: 14px;
          font-weight: 800;
          color: #0f172a;
        }

        .gvd-wbadge-active {
          font-size: 10px;
          font-weight: 800;
          color: #059669;
          background: #d1fae5;
          padding: 2px 8px;
          border-radius: 100px;
        }

        .gvd-wlink-sub {
          font-size: 11px;
          font-weight: 700;
          color: #64748b;
          text-transform: capitalize;
        }

        /* PROGRESS CIRCLE */
        .gvd-progov {
          display: flex;
          align-items: center;
          gap: 18px;
        }

        .gvd-pcirc {
          position: relative;
          width: 92px;
          height: 92px;
          flex-shrink: 0;
        }

        .gvd-pinr {
          position: absolute;
          inset: 0;
          display: flex;
          flex-direction: column;
          align-items: center;
          justify-content: center;
        }

        .gvd-ppct {
          font-size: 19px;
          font-weight: 900;
          color: #0f172a;
          line-height: 1;
        }

        .gvd-plbl2 {
          font-size: 10px;
          font-weight: 600;
          color: #94a3b8;
          margin-top: 2px;
        }

        .gvd-pstats {
          flex: 1;
          display: flex;
          flex-direction: column;
          gap: 8px;
        }

        .gvd-pst {
          display: flex;
          align-items: center;
          gap: 8px;
        }

        .gvd-pdot {
          width: 8px;
          height: 8px;
          border-radius: 50%;
          flex-shrink: 0;
        }

        .gvd-plbls {
          flex: 1;
          font-size: 12px;
          color: #64748b;
          font-weight: 600;
        }

        .gvd-pval {
          font-size: 13px;
          font-weight: 800;
          color: #0f172a;
        }

        .gvd-prog-advice {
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
        .gvd-cal {
          display: flex;
          flex-direction: column;
          gap: 10px;
        }

        .gvd-calgrid {
          display: grid;
          grid-template-columns: repeat(7, 1fr);
          gap: 3px;
          text-align: center;
        }

        .gvd-cdow {
          font-size: 10px;
          font-weight: 700;
          color: #94a3b8;
          padding: 4px 0;
        }

        .gvd-cday, .gvd-cprev, .gvd-ctoday {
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

        .gvd-cday {
          color: #0f172a;
          font-weight: 600;
        }

        .gvd-cday:hover {
          background: #f1f5f9;
        }

        .gvd-cprev {
          color: #cbd5e1;
          font-weight: 400;
        }

        .gvd-ctoday {
          background: #2563eb;
          color: #fff;
          font-weight: 800;
          box-shadow: 0 4px 12px rgba(37, 99, 235, .35);
        }

        .gvd-cdot {
          width: 4px;
          height: 4px;
          border-radius: 50%;
          position: absolute;
          bottom: 2px;
          background: #fff;
          display: block;
        }

        .gvd-cdot-red {
          width: 5px;
          height: 5px;
          border-radius: 50%;
          position: absolute;
          bottom: 2px;
          background: #ef4444;
          box-shadow: 0 0 4px rgba(239, 68, 68, 0.7);
          display: block;
        }

        .gvd-cdot-red-today {
          bottom: 2px;
          right: 5px;
          border: 1px solid #ffffff;
        }

        .gvd-calleg {
          display: flex;
          gap: 12px;
          justify-content: flex-end;
          padding-top: 4px;
        }

        .gvd-clegl {
          display: flex;
          align-items: center;
          gap: 5px;
          font-size: 10px;
          color: #64748b;
          font-weight: 600;
        }

        /* QUICK ACTIONS */
        .gvd-quick-links {
          display: flex;
          flex-direction: column;
          gap: 8px;
        }

        .gvd-quick-btn {
          display: flex;
          align-items: center;
          gap: 12px;
          padding: 10px 12px;
          background: #f8fafc;
          border: 1px solid #e2e8f0;
          border-radius: 14px;
          text-decoration: none;
          color: inherit;
          cursor: pointer;
          transition: all .2s;
          width: 100%;
          text-align: left;
        }

        .gvd-quick-btn:hover {
          background: #ffffff;
          border-color: #cbd5e1;
          box-shadow: 0 3px 10px rgba(0, 0, 0, .03);
          transform: translateX(2px);
        }

        .gvd-qb-ico {
          width: 34px;
          height: 34px;
          border-radius: 10px;
          display: flex;
          align-items: center;
          justify-content: center;
          flex-shrink: 0;
        }

        .gvd-qb-txt {
          flex: 1;
          display: flex;
          flex-direction: column;
        }

        .gvd-qb-txt strong {
          font-size: 12.5px;
          font-weight: 700;
          color: #0f172a;
        }

        .gvd-qb-txt span {
          font-size: 11px;
          color: #64748b;
        }

        @media (max-width: 1200px) {
          .gvd-right {
            position: static;
          }
        }

        @media (max-width: 640px) {
          .gvd-hero {
            padding: 18px 16px;
            border-radius: 20px;
          }
          .gvd-hero-inner {
            gap: 14px;
          }
          .gvd-hero-l {
            min-width: 0;
            width: 100%;
          }
          .gvd-hero-h1 {
            font-size: 1.25rem;
            line-height: 1.25;
          }
          .gvd-hero-p {
            font-size: 12.5px;
            line-height: 1.5;
            margin-bottom: 12px;
          }
          .gvd-hero-actions-row {
            gap: 8px;
          }
          .gvd-btn-primary,
          .gvd-btn-secondary,
          .gvd-btn-ai {
            padding: 8px 12px;
            font-size: 12px;
            border-radius: 10px;
          }
          .gvd-hero-date {
            font-size: 11px;
            padding: 5px 10px;
          }
          .gvd-hero-r {
            max-width: 100%;
            width: 100%;
          }
          .gvd-hero-status-box {
            padding: 14px 16px;
            border-radius: 16px;
          }
          .gvd-stats-grid {
            grid-template-columns: repeat(2, 1fr);
            gap: 10px;
          }
          .gvd-stat-card {
            padding: 14px;
            border-radius: 16px;
          }
          .gvd-ai-card {
            padding: 18px 16px;
            border-radius: 20px;
          }
          .gvd-card-hd {
            padding: 14px 16px;
          }
          .gvd-class-grid {
            grid-template-columns: 1fr;
            padding: 14px 16px;
          }
          .gvd-sub-row {
            padding: 12px 16px;
            flex-wrap: wrap;
            gap: 10px;
          }
          .gvd-cal-card {
            padding: 16px;
            border-radius: 20px;
          }
        }
      `}</style>
    </div>
  );
};

export default BangDieuKhienGiaoVien;
