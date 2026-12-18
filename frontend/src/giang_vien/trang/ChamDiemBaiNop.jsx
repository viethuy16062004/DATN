import React, { useState, useEffect } from 'react';
import { useParams, Link } from 'react-router-dom';
import * as XLSX from 'xlsx';
import { baiTapDichVu } from '../dich_vu/baiTapDichVu';
import { baiNopDichVu } from '../../sinh_vien/dich_vu/baiNopDichVu';
import { chamDiemDichVu } from '../dich_vu/chamDiemDichVu';
import { aiDichVu } from '../../sinh_vien/dich_vu/aiDichVu';
import { layDanhXungGiaoVien } from '../../dung_chung/tien_ich/danhXung';
import {
  ArrowLeft,
  CheckCircle2,
  Award,
  ExternalLink,
  Clock,
  Save,
  FileText,
  User,
  AlertCircle,
  Image as ImageIcon,
  File,
  Eye,
  Download,
  Sparkles,
  ChevronLeft,
  ChevronRight,
  Search,
  Filter,
  Zap,
  Check,
  UploadCloud,
  Trash2,
  BookOpen,
  Target,
  Calendar,
  Layers,
  HelpCircle,
  RefreshCw,
  Plus,
  Compass,
  CheckSquare,
  FileSpreadsheet
} from 'lucide-react';

export const ChamDiemBaiNop = () => {
  const { id } = useParams(); // baiTapId
  const [baiTap, setBaiTap] = useState(null);
  const [danhSachBaiNop, setDanhSachBaiNop] = useState([]);
  const [baiNopChon, setBaiNopChon] = useState(null);

  // Form State
  const [diemSo, setDiemSo] = useState('');
  const [nhanXet, setNhanXet] = useState('');
  const [chiTietTieuChi, setChiTietTieuChi] = useState([]);
  const [dangLuu, setDangLuu] = useState(false);
  const [thongBao, setThongBao] = useState({ loai: '', thongDiep: '' });
  const [dangTai, setDangTai] = useState(true);

  // Teacher Benchmark File state
  const [fileGiaoVien, setFileGiaoVien] = useState(null);
  const [noiDungFileGv, setNoiDungFileGv] = useState('');
  const [dangDocFile, setDangDocFile] = useState(false);
  const [hienNoiDungFileGv, setHienNoiDungFileGv] = useState(false);
  const [tieuChiBoSung, setTieuChiBoSung] = useState('');

  // AI State
  const [dangGoiAi, setDangGoiAi] = useState(false);
  const [dangTaoKeHoach, setDangTaoKeHoach] = useState(false);
  const [aiGoiY, setAiGoiY] = useState(null);

  // Filters & Search
  const [boLocTrangThai, setBoLocTrangThai] = useState('ALL'); // 'ALL', 'CHUA_CHAM', 'DA_CHAM'
  const [tuKhoaTimKiem, setTuKhoaTimKiem] = useState('');

  const taiDuLieu = async () => {
    try {
      const [bt, dsBn] = await Promise.all([
        baiTapDichVu.layChiTiet(id),
        baiNopDichVu.layDanhSach(id),
      ]);
      setBaiTap(bt);
      setDanhSachBaiNop(dsBn || []);
      if (dsBn && dsBn.length > 0) {
        chonBaiNop(dsBn[0]);
      }
    } catch (err) {
      console.error('Lỗi tải bài nộp:', err);
    } finally {
      setDangTai(false);
    }
  };

  useEffect(() => {
    taiDuLieu();
  }, [id]);

  const chonBaiNop = (bn) => {
    setBaiNopChon(bn);
    setDiemSo(bn.diemSo !== null && bn.diemSo !== undefined ? bn.diemSo.toString() : '');
    setNhanXet(bn.nhanXet || '');

    // Parse tiêu chí nếu có
    if (bn.chiTietTieuChi) {
      try {
        const parsed = JSON.parse(bn.chiTietTieuChi);
        setChiTietTieuChi(Array.isArray(parsed) ? parsed : []);
      } catch (e) {
        setChiTietTieuChi([]);
      }
    } else {
      setChiTietTieuChi([]);
    }

    setThongBao({ loai: '', thongDiep: '' });
    setAiGoiY(null);
  };

  // Đọc file tải lên của giáo viên (tự động đọc nội dung file văn bản, mã nguồn, excel)
  const handleChonFileGiaoVien = async (e) => {
    const file = e.target.files?.[0];
    if (!file) return;

    setFileGiaoVien(file);
    setDangDocFile(true);

    try {
      const tenFile = file.name.toLowerCase();

      if (tenFile.endsWith('.xlsx') || tenFile.endsWith('.xls')) {
        // Đọc qua thư viện XLSX
        const reader = new FileReader();
        reader.onload = (evt) => {
          try {
            const data = new Uint8Array(evt.target.result);
            const workbook = XLSX.read(data, { type: 'array' });
            let allText = '';
            workbook.SheetNames.forEach((sheetName) => {
              const worksheet = workbook.Sheets[sheetName];
              const csv = XLSX.utils.sheet_to_csv(worksheet);
              allText += `=== Sheet: ${sheetName} ===\n${csv}\n\n`;
            });
            setNoiDungFileGv(allText.trim());
            setDangDocFile(false);
          } catch (err) {
            console.error('Lỗi parse file Excel:', err);
            setNoiDungFileGv(`File Excel: ${file.name} (${(file.size / 1024).toFixed(1)} KB)`);
            setDangDocFile(false);
          }
        };
        reader.readAsArrayBuffer(file);
      } else if (/\.(pdf|doc|zip|rar|7z|png|jpg|jpeg)$/i.test(file.name)) {
        // Không dùng readAsText cho tệp nhị phân để tránh sinh ký tự rác
        setNoiDungFileGv('');
        setDangDocFile(false);
      } else {
        // Đọc text/code thuần (.txt, .java, .py, .js, .sql, .md, ...)
        const reader = new FileReader();
        reader.onload = (evt) => {
          const content = evt.target.result;
          setNoiDungFileGv(typeof content === 'string' ? content : `Tệp tin: ${file.name}`);
          setDangDocFile(false);
        };
        reader.onerror = () => {
          setNoiDungFileGv(`Tệp tin: ${file.name} (${(file.size / 1024).toFixed(1)} KB)`);
          setDangDocFile(false);
        };
        reader.readAsText(file);
      }
    } catch (err) {
      console.error('Lỗi đọc file:', err);
      setNoiDungFileGv(`Tệp tin: ${file.name}`);
      setDangDocFile(false);
    }
  };

  const handleXoaFileGiaoVien = () => {
    setFileGiaoVien(null);
    setNoiDungFileGv('');
    setHienNoiDungFileGv(false);
  };

  // AI Gợi ý chấm bài chi tiết & Đọc file
  const handleGoiAiChamDiem = async () => {
    if (!baiNopChon) return;
    setDangGoiAi(true);
    setThongBao({ loai: '', thongDiep: '' });

    try {
      const res = await aiDichVu.goiYChamDiem({
        baiNopId: baiNopChon.id,
        tieuChiBoSung: tieuChiBoSung.trim(),
        noiDungFileGiaoVien: noiDungFileGv.trim(),
        tenFileGiaoVien: fileGiaoVien?.name || '',
        noiDungFileSinhVien: baiNopChon.noiDung || ''
      });

      setAiGoiY(res);

      if (res.diemGoiY !== undefined && res.diemGoiY !== null) {
        setDiemSo(res.diemGoiY.toString());
      }
      if (res.nhanXetGiaoVien) {
        setNhanXet(res.nhanXetGiaoVien);
      } else if (res.nhanXetChiTiet) {
        setNhanXet(res.nhanXetChiTiet);
      }
      if (res.tieuChiRubric && Array.isArray(res.tieuChiRubric)) {
        setChiTietTieuChi(res.tieuChiRubric);
      }

      setThongBao({
        loai: 'thanh-cong',
        thongDiep: fileGiaoVien 
          ? `⚡ AI đã đọc file "${fileGiaoVien.name}", đối chiếu bài làm và gợi ý nhận xét chi tiết thành công!`
          : '⚡ AI đã phân tích bài nộp và gợi ý nhận xét chi tiết thành công!'
      });
    } catch (err) {
      console.error('Lỗi AI chấm bài:', err);
      setThongBao({ loai: 'loi', thongDiep: 'Không thể kết nối AI gợi ý chấm điểm. Vui lòng thử lại.' });
    } finally {
      setDangGoiAi(false);
    }
  };

  // Cập nhật điểm cho từng tiêu chí rubric
  const handleCapNhatDiemTieuChi = (index, diemMoi) => {
    const val = parseFloat(diemMoi);
    const updated = [...chiTietTieuChi];
    updated[index] = { ...updated[index], diemDat: isNaN(val) ? 0 : val };
    setChiTietTieuChi(updated);

    // Tự động tính tổng điểm theo rubric
    const tong = updated.reduce((acc, curr) => acc + (parseFloat(curr.diemDat) || 0), 0);
    const diemToiDa = baiTap?.diemToiDa || 10;
    const diemTongLamTron = Math.round(Math.min(diemToiDa, tong) * 10) / 10;
    setDiemSo(diemTongLamTron.toString());
  };

  // Chèn nhận xét nhanh
  const handleChenNhanXet = (doanText) => {
    if (!doanText) return;
    setNhanXet(prev => prev ? `${prev}\n• ${doanText}` : `• ${doanText}`);
  };

  // Lưu điểm & Kế hoạch
  const handleLuuDiem = async (e) => {
    e?.preventDefault();
    if (!baiNopChon) return;

    const diem = parseFloat(diemSo);
    if (isNaN(diem) || diem < 0 || diem > (baiTap?.diemToiDa || 10)) {
      setThongBao({ loai: 'loi', thongDiep: `Điểm số phải từ 0 đến ${baiTap?.diemToiDa || 10}` });
      return;
    }

    setDangLuu(true);
    setThongBao({ loai: '', thongDiep: '' });

    try {
      const payload = {
        baiNopId: baiNopChon.id,
        diemSo: diem,
        nhanXet: nhanXet.trim(),
        chiTietTieuChi: JSON.stringify(chiTietTieuChi),
        danhGiaNangLuc: aiGoiY?.danhGiaNangLuc || baiNopChon.danhGiaNangLuc || '',
        keHoachHocTap: aiGoiY?.keHoachHocTap || baiNopChon.keHoachHocTap || ''
      };

      const res = await chamDiemDichVu.chamDiem(payload);

      setThongBao({
        loai: 'thanh-cong',
        thongDiep: '🎉 Đã lưu điểm và nhận xét chi tiết cho bài nộp thành công! Kế hoạch học tập đã được gửi cho sinh viên.'
      });

      // Update local state
      setDanhSachBaiNop(prev => prev.map(bn =>
        bn.id === baiNopChon.id
          ? {
              ...bn,
              diemSo: res.diemSo,
              nhanXet: res.nhanXet,
              chiTietTieuChi: res.chiTietTieuChi,
              danhGiaNangLuc: res.danhGiaNangLuc,
              keHoachHocTap: res.keHoachHocTap,
              trangThai: 'DA_CHAM'
            }
          : bn
      ));

      setBaiNopChon(prev => ({
        ...prev,
        diemSo: res.diemSo,
        nhanXet: res.nhanXet,
        chiTietTieuChi: res.chiTietTieuChi,
        danhGiaNangLuc: res.danhGiaNangLuc,
        keHoachHocTap: res.keHoachHocTap,
        trangThai: 'DA_CHAM'
      }));
    } catch (err) {
      setThongBao({ loai: 'loi', thongDiep: err.response?.data?.thongDiep || 'Lỗi khi lưu điểm' });
    } finally {
      setDangLuu(false);
    }
  };

  const handleChuyenSinhVien = (huong) => {
    if (!baiNopChon) return;
    const danhSach = dsLoc;
    const currentIndex = danhSach.findIndex(bn => bn.id === baiNopChon.id);
    if (currentIndex === -1) return;

    const nextIndex = currentIndex + huong;
    if (nextIndex >= 0 && nextIndex < danhSach.length) {
      chonBaiNop(danhSach[nextIndex]);
    }
  };

  const dsLoc = danhSachBaiNop.filter(bn => {
    const matchSearch = bn.sinhVien?.hoTen?.toLowerCase().includes(tuKhoaTimKiem.toLowerCase()) ||
                        bn.sinhVien?.email?.toLowerCase().includes(tuKhoaTimKiem.toLowerCase());
    if (!matchSearch) return false;
    if (boLocTrangThai === 'CHUA_CHAM') return bn.diemSo === null || bn.diemSo === undefined;
    if (boLocTrangThai === 'DA_CHAM') return bn.diemSo !== null && bn.diemSo !== undefined;
    return true;
  });

  const daChamCount = danhSachBaiNop.filter(bn => bn.diemSo !== null && bn.diemSo !== undefined).length;
  const isImg = baiNopChon?.tepNop?.match(/\.(jpeg|jpg|gif|png|webp)$/i);

  if (dangTai) {
    return (
      <div className="flex h-96 items-center justify-center">
        <div className="h-9 w-9 animate-spin rounded-full border-4 border-blue-600 border-t-transparent" />
      </div>
    );
  }

  return (
    <div className="space-y-6 max-w-7xl mx-auto pb-16">
      {/* Header */}
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4 pb-4 border-b border-slate-200">
        <div className="flex items-center gap-3">
          <Link
            to={baiTap?.lopHocId ? `/giao-vien/lop/${baiTap.lopHocId}` : '/giao-vien'}
            className="p-2.5 rounded-2xl text-slate-400 hover:text-slate-800 hover:bg-slate-100 transition shadow-xs"
          >
            <ArrowLeft className="w-5 h-5" />
          </Link>
          <div>
            <div className="flex items-center gap-2">
              <span className="px-2.5 py-0.5 text-[11px] font-extrabold rounded-md bg-blue-50 text-blue-700 border border-blue-100">
                {baiTap?.tenLop || 'Lớp học'}
              </span>
              <span className="text-xs text-slate-400 flex items-center gap-1 font-medium">
                <Clock className="w-3.5 h-3.5" />
                Hạn nộp: {new Date(baiTap?.hanNop).toLocaleString('vi-VN')}
              </span>
            </div>
            <h1 className="text-xl sm:text-2xl font-black text-slate-800 tracking-tight mt-0.5">
              Chấm điểm chi tiết: {baiTap?.tieuDe}
            </h1>
          </div>
        </div>

        {/* Stats badge */}
        <div className="flex items-center gap-3">
          <div className="px-4 py-2 rounded-2xl bg-white border border-slate-200 shadow-xs text-xs font-bold text-slate-600 flex items-center gap-2">
            <span className="w-2.5 h-2.5 rounded-full bg-blue-600 animate-pulse" />
            <span>Tiến độ chấm:</span>
            <strong className="text-blue-600 font-black text-sm">{daChamCount}</strong>
            <span className="text-slate-400">/</span>
            <span>{danhSachBaiNop.length} bài nộp</span>
          </div>
        </div>
      </div>

      {/* Main Dual Workspace */}
      <div className="grid grid-cols-1 lg:grid-cols-12 gap-6">

        {/* Left Side: Student List & Filter (4 cols) */}
        <div className="lg:col-span-4 space-y-4">
          <div className="rounded-3xl bg-white p-4 border border-slate-200/90 shadow-xs space-y-3 lg:sticky lg:top-20">
            {/* Search */}
            <div className="relative">
              <Search className="w-4 h-4 text-slate-400 absolute left-3 top-2.5" />
              <input
                type="text"
                placeholder="Tìm tên hoặc email sinh viên..."
                value={tuKhoaTimKiem}
                onChange={(e) => setTuKhoaTimKiem(e.target.value)}
                className="w-full pl-9 pr-3 py-2 text-xs font-medium bg-slate-50 border border-slate-200 rounded-xl focus:border-blue-600 focus:bg-white outline-none transition"
              />
            </div>

            {/* Filter Tabs */}
            <div className="grid grid-cols-3 gap-1 bg-slate-100 p-1 rounded-xl text-[11px] font-bold">
              <button
                onClick={() => setBoLocTrangThai('ALL')}
                className={`py-1.5 rounded-lg transition ${
                  boLocTrangThai === 'ALL' ? 'bg-white text-slate-900 shadow-2xs' : 'text-slate-500 hover:text-slate-800'
                }`}
              >
                Tất cả ({danhSachBaiNop.length})
              </button>
              <button
                onClick={() => setBoLocTrangThai('CHUA_CHAM')}
                className={`py-1.5 rounded-lg transition ${
                  boLocTrangThai === 'CHUA_CHAM' ? 'bg-white text-amber-700 shadow-2xs font-extrabold' : 'text-slate-500 hover:text-slate-800'
                }`}
              >
                Chưa chấm ({danhSachBaiNop.length - daChamCount})
              </button>
              <button
                onClick={() => setBoLocTrangThai('DA_CHAM')}
                className={`py-1.5 rounded-lg transition ${
                  boLocTrangThai === 'DA_CHAM' ? 'bg-white text-emerald-700 shadow-2xs font-extrabold' : 'text-slate-500 hover:text-slate-800'
                }`}
              >
                Đã chấm ({daChamCount})
              </button>
            </div>

            {/* Student List */}
            <div className="divide-y divide-slate-100 max-h-72 lg:max-h-[calc(100vh-280px)] overflow-y-auto no-scrollbar pt-1 space-y-1">
              {dsLoc.length === 0 ? (
                <div className="py-12 text-center text-xs text-slate-400">
                  Không tìm thấy bài nộp nào phù hợp
                </div>
              ) : (
                dsLoc.map((bn) => {
                  const daCham = bn.diemSo !== null && bn.diemSo !== undefined;
                  const isSelected = baiNopChon?.id === bn.id;

                  return (
                    <button
                      key={bn.id}
                      onClick={() => chonBaiNop(bn)}
                      className={`w-full text-left p-3 rounded-2xl transition flex items-center justify-between gap-3 ${
                        isSelected
                          ? 'bg-blue-50/90 border border-blue-200 shadow-2xs'
                          : 'hover:bg-slate-50 border border-transparent'
                      }`}
                    >
                      <div className="flex items-center gap-2.5 min-w-0">
                        <div className={`w-8 h-8 rounded-full flex items-center justify-center text-xs font-black shrink-0 ${
                          daCham ? 'bg-emerald-100 text-emerald-700' : 'bg-amber-100 text-amber-700'
                        }`}>
                          {bn.sinhVien?.hoTen?.charAt(0) || 'S'}
                        </div>
                        <div className="min-w-0">
                          <p className={`text-xs font-bold truncate ${isSelected ? 'text-blue-900' : 'text-slate-800'}`}>
                            {bn.sinhVien?.hoTen}
                          </p>
                          <p className="text-[10px] text-slate-400 truncate">
                            {new Date(bn.ngayNop).toLocaleDateString('vi-VN', { hour: '2-digit', minute: '2-digit' })}
                          </p>
                        </div>
                      </div>

                      <div className="shrink-0 text-right">
                        {daCham ? (
                          <span className="px-2 py-0.5 text-xs font-extrabold rounded-md bg-emerald-100 text-emerald-800">
                            {bn.diemSo}đ
                          </span>
                        ) : (
                          <span className="px-1.5 py-0.5 text-[10px] font-bold rounded-md bg-amber-100 text-amber-800">
                            Chờ chấm
                          </span>
                        )}
                      </div>
                    </button>
                  );
                })
              )}
            </div>
          </div>
        </div>

        {/* Right Side: Smart Grading Workspace (8 cols) */}
        <div className="lg:col-span-8 space-y-6">
          {!baiNopChon ? (
            <div className="p-16 rounded-3xl bg-white border border-slate-200 text-center text-xs text-slate-400">
              Vui lòng chọn một sinh viên từ danh sách bên trái để chấm bài
            </div>
          ) : (
            <>
              {/* Active Student Header Bar */}
              <div className="rounded-3xl bg-white p-5 border border-slate-200/90 shadow-xs flex flex-col sm:flex-row sm:items-center justify-between gap-4">
                <div className="flex items-center gap-3">
                  <div className="w-12 h-12 rounded-2xl bg-gradient-to-tr from-blue-600 to-indigo-600 text-white flex items-center justify-center text-lg font-black shadow-md shadow-blue-500/20">
                    {baiNopChon.sinhVien?.hoTen?.charAt(0) || 'S'}
                  </div>
                  <div>
                    <div className="flex items-center gap-2">
                      <h2 className="text-base font-black text-slate-900">
                        {baiNopChon.sinhVien?.hoTen}
                      </h2>
                      {baiNopChon.diemSo !== null && baiNopChon.diemSo !== undefined ? (
                        <span className="px-2 py-0.5 text-[10px] font-extrabold rounded-md bg-emerald-100 text-emerald-800">
                          Đã chấm: {baiNopChon.diemSo}đ
                        </span>
                      ) : (
                        <span className="px-2 py-0.5 text-[10px] font-bold rounded-md bg-amber-100 text-amber-800">
                          Chưa chấm
                        </span>
                      )}
                    </div>
                    <p className="text-xs text-slate-400 mt-0.5">
                      {baiNopChon.sinhVien?.email} • Nộp bài: {new Date(baiNopChon.ngayNop).toLocaleString('vi-VN')}
                    </p>
                  </div>
                </div>

                {/* Prev / Next navigation */}
                <div className="flex items-center gap-2">
                  <button
                    onClick={() => handleChuyenSinhVien(-1)}
                    className="p-2 rounded-xl border border-slate-200 hover:bg-slate-50 text-slate-600 transition flex items-center gap-1 text-xs font-bold"
                    title="Sinh viên trước"
                  >
                    <ChevronLeft className="w-4 h-4" />
                    <span>Trước</span>
                  </button>
                  <button
                    onClick={() => handleChuyenSinhVien(1)}
                    className="p-2 rounded-xl border border-slate-200 hover:bg-slate-50 text-slate-600 transition flex items-center gap-1 text-xs font-bold"
                    title="Sinh viên kế tiếp"
                  >
                    <span>Kế tiếp</span>
                    <ChevronRight className="w-4 h-4" />
                  </button>
                </div>
              </div>

              {/* Notification Banner */}
              {thongBao.thongDiep && (
                <div className={`p-4 text-xs font-bold rounded-2xl flex items-center justify-between ${
                  thongBao.loai === 'thanh-cong'
                    ? 'bg-emerald-50 text-emerald-800 border border-emerald-200'
                    : 'bg-rose-50 text-rose-800 border border-rose-200'
                }`}>
                  <div className="flex items-center gap-2">
                    {thongBao.loai === 'thanh-cong' ? <CheckCircle2 className="w-4 h-4 text-emerald-600" /> : <AlertCircle className="w-4 h-4 text-rose-600" />}
                    <span>{thongBao.thongDiep}</span>
                  </div>
                  <button onClick={() => setThongBao({ loai: '', thongDiep: '' })} className="text-xs hover:underline">
                    Đóng
                  </button>
                </div>
              )}

              {/* 1. Student Submission Box */}
              <div className="rounded-2xl sm:rounded-3xl bg-white p-4 sm:p-6 border border-slate-200/90 shadow-xs space-y-4">
                <div className="flex items-center justify-between pb-3 border-b border-slate-100">
                  <div className="flex items-center gap-2">
                    <BookOpen className="w-4 h-4 text-blue-600" />
                    <span className="text-xs font-extrabold text-slate-800 uppercase tracking-wider">
                      Bài nộp của sinh viên
                    </span>
                  </div>

                  {baiNopChon.tepNop && (
                    <a
                      href={baiNopChon.tepNop}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="inline-flex items-center gap-1.5 px-3 py-1.5 text-xs font-bold text-blue-700 bg-blue-50 hover:bg-blue-100 rounded-xl transition"
                    >
                      <Download className="w-3.5 h-3.5" />
                      <span>Xem / Tải tệp đính kèm ({baiNopChon.tepNop.split('/').pop()})</span>
                    </a>
                  )}
                </div>

                {/* Text Content */}
                <div className="p-4 rounded-2xl bg-slate-50 border border-slate-200/80 font-mono text-xs text-slate-800 whitespace-pre-wrap leading-relaxed max-h-56 overflow-y-auto">
                  {baiNopChon.noiDung || (
                    <span className="text-slate-400 italic font-sans">Sinh viên không để lại ghi chú giải trình. Vui lòng kiểm tra tệp đính kèm.</span>
                  )}
                </div>

                {/* Image Preview if applicable */}
                {isImg && (
                  <div className="rounded-2xl border border-slate-200 overflow-hidden bg-slate-900/5 p-3">
                    <p className="text-[11px] font-bold text-slate-500 mb-2 px-1">Ảnh bài làm đính kèm:</p>
                    <img
                      src={baiNopChon.tepNop}
                      alt="Ảnh bài nộp"
                      className="max-h-80 w-auto mx-auto rounded-xl object-contain shadow-sm"
                    />
                  </div>
                )}
              </div>

              {/* 2. AI DUAL FILE READING & SMART GRADING ASSISTANT */}
              <div className="rounded-3xl bg-gradient-to-br from-indigo-950 via-slate-900 to-blue-950 p-6 text-white shadow-xl space-y-5">
                <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-3 pb-3 border-b border-white/10">
                  <div className="flex items-center gap-3">
                    <div className="p-2.5 rounded-2xl bg-gradient-to-tr from-amber-400 to-orange-500 text-slate-950 shadow-md">
                      <Sparkles className="w-5 h-5 font-black" />
                    </div>
                    <div>
                      <h3 className="text-base font-black text-white flex items-center gap-2">
                        <span>AI Tự Động Đọc Cả 2 File & Đối Chiếu Nhận Xét Chi Tiết</span>
                        <span className="px-2 py-0.5 text-[9px] font-black uppercase tracking-wider rounded-md bg-amber-400 text-slate-950">
                          Dual-File Grader
                        </span>
                      </h3>
                      <p className="text-xs text-slate-300 mt-0.5">
                        Tự động đọc <strong>File bài tập của giáo viên</strong> và <strong>File đáp án của sinh viên</strong> để đối chiếu từng hàm, từng yêu cầu và đưa ra nhận xét chi tiết.
                      </p>
                    </div>
                  </div>
                </div>

                {/* 2 Files Status Display Grid */}
                <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                  {/* File 1: Teacher's Assignment / Benchmark File */}
                  <div className="p-4 rounded-2xl bg-white/10 border border-white/15 space-y-3">
                    <div className="flex items-center justify-between">
                      <span className="text-xs font-bold text-amber-300 uppercase tracking-wide flex items-center gap-1.5">
                        <FileText className="w-4 h-4" />
                        <span>1. File Bài Tập / Đáp Án Của GV</span>
                      </span>
                      {noiDungFileGv ? (
                        <span className="text-[10px] font-extrabold text-emerald-400 flex items-center gap-1">
                          <Check className="w-3 h-3" /> Đã đọc {noiDungFileGv.length} ký tự
                        </span>
                      ) : (
                        baiTap?.tepDinhKem && (
                          <span className="text-[10px] font-bold text-blue-300">
                            Có sẵn từ đề bài
                          </span>
                        )
                      )}
                    </div>

                    {fileGiaoVien ? (
                      <div className="p-2.5 rounded-xl bg-black/30 border border-white/10 flex items-center justify-between gap-2">
                        <div className="min-w-0">
                          <p className="text-xs font-bold text-white truncate">{fileGiaoVien.name}</p>
                          <p className="text-[10px] text-slate-400">
                            {(fileGiaoVien.size / 1024).toFixed(1)} KB • {dangDocFile ? 'Đang đọc...' : 'Đã nạp nội dung cho AI'}
                          </p>
                        </div>
                        <div className="flex items-center gap-1 shrink-0">
                          <button
                            type="button"
                            onClick={() => setHienNoiDungFileGv(!hienNoiDungFileGv)}
                            className="p-1 rounded-lg bg-white/10 hover:bg-white/20 text-slate-200 transition"
                            title="Xem trước"
                          >
                            <Eye className="w-3.5 h-3.5" />
                          </button>
                          <button
                            type="button"
                            onClick={handleXoaFileGiaoVien}
                            className="p-1 rounded-lg bg-rose-500/20 hover:bg-rose-500/30 text-rose-300 transition"
                            title="Xóa tệp"
                          >
                            <Trash2 className="w-3.5 h-3.5" />
                          </button>
                        </div>
                      </div>
                    ) : (
                      <div className="space-y-2">
                        {baiTap?.tepDinhKem ? (
                          <div className="p-2.5 rounded-xl bg-blue-500/20 border border-blue-400/30 flex items-center justify-between gap-2">
                            <div className="min-w-0">
                              <p className="text-xs font-bold text-blue-200 truncate">
                                {baiTap.tepDinhKem.split('/').pop()}
                              </p>
                              <p className="text-[10px] text-blue-300/80">Tệp đính kèm theo đề bài của {layDanhXungGiaoVien(baiTap?.lopHoc?.giaoVien)}</p>
                            </div>
                            <a
                              href={baiTap.tepDinhKem}
                              target="_blank"
                              rel="noreferrer"
                              className="p-1 text-blue-300 hover:text-white transition"
                              title="Tải tệp"
                            >
                              <Download className="w-3.5 h-3.5" />
                            </a>
                          </div>
                        ) : (
                          <p className="text-[11px] text-slate-400 italic">Chưa có tệp đính kèm ở đề bài.</p>
                        )}

                        <label className="border border-dashed border-white/25 hover:border-amber-400/60 rounded-xl p-2.5 flex items-center justify-center gap-2 cursor-pointer bg-white/5 hover:bg-white/10 transition text-center">
                          <input
                            type="file"
                            onChange={handleChonFileGiaoVien}
                            accept=".pdf,.doc,.docx,.txt,.java,.py,.js,.ts,.cpp,.c,.sql,.html,.css,.json,.md,.xlsx,.xls,image/*"
                            className="hidden"
                          />
                          <UploadCloud className="w-4 h-4 text-amber-300" />
                          <span className="text-[11px] font-bold text-slate-200">
                            {baiTap?.tepDinhKem ? 'Tải tệp đáp án / rubric khác' : 'Tải tệp bài tập / đáp án của GV'}
                          </span>
                        </label>
                      </div>
                    )}

                    {hienNoiDungFileGv && (
                      <div className="p-2.5 rounded-xl bg-black/50 border border-white/10 max-h-32 overflow-y-auto font-mono text-[10px] text-slate-300 leading-relaxed whitespace-pre-wrap">
                        {noiDungFileGv}
                      </div>
                    )}
                  </div>

                  {/* File 2: Student's Submission File */}
                  <div className="p-4 rounded-2xl bg-white/10 border border-white/15 space-y-3">
                    <div className="flex items-center justify-between">
                      <span className="text-xs font-bold text-emerald-300 uppercase tracking-wide flex items-center gap-1.5">
                        <FileText className="w-4 h-4" />
                        <span>2. File Đáp Án / Bài Làm Của SV</span>
                      </span>
                      {baiNopChon.tepNop && (
                        <span className="text-[10px] font-extrabold text-emerald-400">
                          Tệp sinh viên nộp
                        </span>
                      )}
                    </div>

                    {baiNopChon.tepNop ? (
                      <div className="p-2.5 rounded-xl bg-black/30 border border-white/10 flex items-center justify-between gap-2">
                        <div className="min-w-0">
                          <p className="text-xs font-bold text-white truncate">
                            {baiNopChon.tepNop.split('/').pop()}
                          </p>
                          <p className="text-[10px] text-slate-400">
                            Sinh viên: {baiNopChon.sinhVien?.hoTen}
                          </p>
                        </div>
                        <a
                          href={baiNopChon.tepNop}
                          target="_blank"
                          rel="noreferrer"
                          className="p-1.5 rounded-lg bg-white/10 hover:bg-white/20 text-slate-200 transition"
                          title="Tải / Xem tệp sinh viên nộp"
                        >
                          <Download className="w-3.5 h-3.5" />
                        </a>
                      </div>
                    ) : (
                      <div className="p-3 rounded-xl bg-white/5 border border-white/10 text-center text-xs text-slate-400">
                        Sinh viên nộp văn bản giải trình trực tiếp (không đính kèm file)
                      </div>
                    )}

                    {/* Quick text excerpt */}
                    {baiNopChon.noiDung && (
                      <div className="p-2.5 rounded-xl bg-black/40 border border-white/10 max-h-24 overflow-y-auto font-mono text-[10px] text-slate-300 leading-relaxed whitespace-pre-wrap">
                        {baiNopChon.noiDung.length > 200 ? baiNopChon.noiDung.substring(0, 200) + '...' : baiNopChon.noiDung}
                      </div>
                    )}
                  </div>
                </div>

                {/* Additional criteria & Action button */}
                <div className="pt-2 border-t border-white/10 flex flex-col sm:flex-row sm:items-center justify-between gap-3">
                  <div className="flex-1">
                    <input
                      type="text"
                      placeholder="Ghi chú thêm tiêu chí riêng nếu có (Ví dụ: Chấm gắt phần bắt ngoại lệ, trừ điểm nếu không có comment...)"
                      value={tieuChiBoSung}
                      onChange={(e) => setTieuChiBoSung(e.target.value)}
                      className="w-full px-3.5 py-2 text-xs bg-white/10 border border-white/15 rounded-xl text-white placeholder-slate-400 focus:outline-none focus:border-amber-400 transition"
                    />
                  </div>

                  <button
                    type="button"
                    onClick={handleGoiAiChamDiem}
                    disabled={dangGoiAi || dangDocFile}
                    className="py-2.5 px-6 rounded-2xl bg-gradient-to-r from-amber-400 via-orange-400 to-amber-500 hover:from-amber-500 hover:to-orange-500 text-slate-950 font-black text-xs shadow-lg shadow-amber-400/20 transition active:scale-98 disabled:opacity-50 flex items-center justify-center gap-2 shrink-0"
                  >
                    {dangGoiAi ? (
                      <>
                        <div className="w-4 h-4 border-2 border-slate-950 border-t-transparent rounded-full animate-spin" />
                        <span>AI đang tự động đọc 2 file & đối chiếu...</span>
                      </>
                    ) : (
                      <>
                        <Zap className="w-4 h-4 fill-slate-950" />
                        <span>AI Đọc Cả 2 File & Gợi Ý Nhận Xét Chi Tiết</span>
                      </>
                    )}
                  </button>
                </div>
              </div>

              {/* 3. AI DETAILED ASSESSMENT BREAKDOWN (Rubric & Specific Feedback Suggestions) */}
              {(aiGoiY || chiTietTieuChi.length > 0) && (
                <div className="rounded-3xl bg-white p-6 border border-slate-200/90 shadow-xs space-y-6 animate-fadeIn">
                  <div className="flex items-center justify-between pb-3 border-b border-slate-100">
                    <div className="flex items-center gap-2">
                      <Layers className="w-5 h-5 text-blue-600" />
                      <h3 className="text-sm font-black text-slate-800 uppercase tracking-wider">
                        Phân Tích Tiêu Chí Chấm Điểm Chi Tiết (Rubric Assessment)
                      </h3>
                    </div>
                    {aiGoiY?.daDocFileGiaoVien && (
                      <span className="px-2.5 py-1 text-[10px] font-extrabold rounded-lg bg-emerald-50 text-emerald-700 border border-emerald-200">
                        Đối chiếu từ file: {aiGoiY.tenFileGiaoVien}
                      </span>
                    )}
                  </div>

                  {/* Rubric Criteria Grid */}
                  <div className="space-y-3">
                    {chiTietTieuChi.map((tc, idx) => (
                      <div
                        key={tc.id || idx}
                        className="p-4 rounded-2xl bg-slate-50 border border-slate-200/80 space-y-2 hover:border-blue-200 transition"
                      >
                        <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-2">
                          <div className="flex items-center gap-2">
                            <span className="w-6 h-6 rounded-lg bg-blue-100 text-blue-700 font-extrabold text-xs flex items-center justify-center shrink-0">
                              {idx + 1}
                            </span>
                            <span className="text-xs font-black text-slate-800">{tc.ten}</span>
                          </div>

                          <div className="flex items-center gap-2 shrink-0">
                            <span className="text-xs font-bold text-slate-500">Điểm đạt:</span>
                            <input
                              type="number"
                              step="0.25"
                              min="0"
                              max={tc.diemToiDa || 10}
                              value={tc.diemDat !== undefined ? tc.diemDat : ''}
                              onChange={(e) => handleCapNhatDiemTieuChi(idx, e.target.value)}
                              className="w-16 px-2 py-1 text-xs font-extrabold text-blue-700 bg-white border border-slate-300 rounded-lg text-center outline-none focus:border-blue-600"
                            />
                            <span className="text-xs font-bold text-slate-400">/ {tc.diemToiDa}đ</span>
                          </div>
                        </div>

                        <p className="text-xs text-slate-600 leading-relaxed pl-8">
                          {tc.nhanXet}
                        </p>
                      </div>
                    ))}
                  </div>

                  {/* Highlights & Specific Errors */}
                  <div className="grid grid-cols-1 md:grid-cols-2 gap-4 pt-2">
                    {/* Strengths */}
                    <div className="p-4 rounded-2xl bg-emerald-50/70 border border-emerald-200/80 space-y-2.5">
                      <h4 className="text-xs font-extrabold text-emerald-900 flex items-center gap-1.5 uppercase tracking-wide">
                        <CheckCircle2 className="w-4 h-4 text-emerald-600" />
                        <span>Điểm làm tốt (Ưu điểm)</span>
                      </h4>
                      <div className="space-y-1.5 text-xs text-emerald-950">
                        {aiGoiY?.uuDiem?.map((item, i) => (
                          <div key={i} className="flex items-start justify-between gap-2 group">
                            <span>• {item}</span>
                            <button
                              type="button"
                              onClick={() => handleChenNhanXet(`Ưu điểm: ${item}`)}
                              className="shrink-0 p-1 rounded-md text-[10px] font-bold text-emerald-700 hover:bg-emerald-200 transition opacity-80 group-hover:opacity-100"
                              title="Thêm vào nhận xét chính"
                            >
                              <Plus className="w-3.5 h-3.5" />
                            </button>
                          </div>
                        )) || <span className="text-slate-400 italic">Đang cập nhật...</span>}
                      </div>
                    </div>

                    {/* Specific Errors / Needed fixes */}
                    <div className="p-4 rounded-2xl bg-rose-50/70 border border-rose-200/80 space-y-2.5">
                      <h4 className="text-xs font-extrabold text-rose-900 flex items-center gap-1.5 uppercase tracking-wide">
                        <AlertCircle className="w-4 h-4 text-rose-600" />
                        <span>Lỗi sai & Điểm cần khắc phục</span>
                      </h4>
                      <div className="space-y-1.5 text-xs text-rose-950">
                        {aiGoiY?.loiSaiCuThe?.map((item, i) => (
                          <div key={i} className="flex items-start justify-between gap-2 group">
                            <span>• {item}</span>
                            <button
                              type="button"
                              onClick={() => handleChenNhanXet(`Cần khắc phục: ${item}`)}
                              className="shrink-0 p-1 rounded-md text-[10px] font-bold text-rose-700 hover:bg-rose-200 transition opacity-80 group-hover:opacity-100"
                              title="Thêm vào nhận xét chính"
                            >
                              <Plus className="w-3.5 h-3.5" />
                            </button>
                          </div>
                        )) || <span className="text-slate-400 italic">Đang cập nhật...</span>}
                      </div>
                    </div>
                  </div>
                </div>
              )}

              {/* 4. TEACHER FINAL GRADE & FEEDBACK FORM */}
              <form onSubmit={handleLuuDiem} className="rounded-3xl bg-white p-6 border border-slate-200/90 shadow-xs space-y-5">
                <div className="flex items-center justify-between pb-3 border-b border-slate-100">
                  <h3 className="text-sm font-black text-slate-800 uppercase tracking-wider flex items-center gap-2">
                    <Award className="w-4 h-4 text-blue-600" />
                    <span>Điểm Số & Nhận Xét Của Giảng Viên</span>
                  </h3>
                  <span className="text-xs font-bold text-slate-400">
                    Thang điểm tối đa: {baiTap?.diemToiDa || 10}đ
                  </span>
                </div>

                {/* Score & Quick buttons */}
                <div>
                  <label className="block text-xs font-bold text-slate-700 mb-2">
                    Điểm số công nhận <span className="text-rose-500">*</span>
                  </label>
                  <div className="flex flex-wrap items-center gap-3">
                    <input
                      type="number"
                      step="0.25"
                      min="0"
                      max={baiTap?.diemToiDa || 10}
                      required
                      placeholder="0.0"
                      value={diemSo}
                      onChange={(e) => setDiemSo(e.target.value)}
                      className="w-32 px-4 py-2.5 text-lg font-black text-blue-700 bg-slate-50 border border-slate-200 rounded-xl focus:bg-white focus:border-blue-600 outline-none transition"
                    />

                    {/* Quick grade buttons */}
                    <div className="flex flex-wrap items-center gap-1.5">
                      {[10, 9.5, 9, 8.5, 8, 7.5, 7, 6, 5, 0].map((score) => (
                        <button
                          key={score}
                          type="button"
                          onClick={() => setDiemSo(score.toString())}
                          className={`px-2.5 py-1.5 rounded-lg text-xs font-bold transition ${
                            diemSo === score.toString()
                              ? 'bg-blue-600 text-white shadow-2xs font-extrabold'
                              : 'bg-slate-100 text-slate-600 hover:bg-slate-200'
                          }`}
                        >
                          {score}
                        </button>
                      ))}
                    </div>
                  </div>
                </div>

                {/* Feedback textarea */}
                <div>
                  <div className="flex items-center justify-between mb-1.5">
                    <label className="block text-xs font-bold text-slate-700">
                      Nhận xét & Lời khuyên dành cho sinh viên
                    </label>
                    {aiGoiY?.nhanXetGiaoVien && (
                      <button
                        type="button"
                        onClick={() => setNhanXet(aiGoiY.nhanXetGiaoVien)}
                        className="text-[11px] font-bold text-blue-600 hover:underline flex items-center gap-1"
                      >
                        <Zap className="w-3 h-3" />
                        <span>Dùng nhận xét sư phạm mẫu của AI</span>
                      </button>
                    )}
                  </div>
                  <textarea
                    rows="4"
                    placeholder="Nhập nhận xét chi tiết, khen ngợi ưu điểm hoặc chỉ rõ các lỗi cần sửa..."
                    value={nhanXet}
                    onChange={(e) => setNhanXet(e.target.value)}
                    className="w-full px-4 py-3 text-xs font-medium bg-slate-50 border border-slate-200 rounded-2xl focus:bg-white focus:border-blue-600 outline-none transition resize-y leading-relaxed"
                  />
                </div>

                {/* Submit button */}
                <div className="flex items-center justify-end gap-3 pt-4 border-t border-slate-100">
                  <button
                    type="submit"
                    disabled={dangLuu}
                    className="inline-flex items-center gap-2 px-8 py-3 rounded-2xl bg-gradient-to-r from-blue-600 to-indigo-600 hover:from-blue-700 hover:to-indigo-700 text-white text-xs font-black shadow-lg shadow-blue-500/20 transition active:scale-95 disabled:opacity-50"
                  >
                    <Save className="w-4 h-4" />
                    <span>{dangLuu ? 'Đang lưu kết quả...' : 'Lưu Điểm & Nhận Xét Chi Tiết'}</span>
                  </button>
                </div>
              </form>
            </>
          )}
        </div>

      </div>
    </div>
  );
};

export default ChamDiemBaiNop;
