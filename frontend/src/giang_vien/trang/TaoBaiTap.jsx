import React, { useState, useEffect, useMemo } from 'react';
import { useNavigate, useSearchParams, Link } from 'react-router-dom';
import { lopHocDichVu } from '../../dung_chung/dich_vu/lopHocDichVu';
import { baiTapDichVu } from '../dich_vu/baiTapDichVu';
import { aiDichVu } from '../../sinh_vien/dich_vu/aiDichVu';
import { tepTinDichVu } from '../../dung_chung/dich_vu/tepTinDichVu';
import { NoiDungBaiTapCard } from '../../dung_chung/thanh_phan/NoiDungBaiTapCard';
import { 
  ArrowLeft, 
  FileText, 
  Send, 
  Calendar, 
  Award, 
  Paperclip, 
  Sparkles, 
  Eye, 
  Edit3, 
  Upload, 
  Trash2, 
  CheckCircle2,
  HelpCircle,
  Clock,
  Layers,
  Zap,
  Bold,
  Code,
  List,
  Target,
  Terminal,
  BookOpen,
  Check,
  Search,
  X,
  Filter
} from 'lucide-react';

export const TaoBaiTap = () => {
  const [searchParams] = useSearchParams();
  const lopHocIdParam = searchParams.get('lopHocId');

  const [danhSachLop, setDanhSachLop] = useState([]);
  const [danhSachLopChon, setDanhSachLopChon] = useState(lopHocIdParam ? [lopHocIdParam] : []);
  const [tuKhoaLop, setTuKhoaLop] = useState('');
  const [boLocTrangThaiLop, setBoLocTrangThaiLop] = useState('TAT_CA'); // 'TAT_CA' | 'DA_CHON' | 'CHUA_CHON'
  const [tieuDe, setTieuDe] = useState('');
  const [noiDung, setNoiDung] = useState('');
  const [hanNop, setHanNop] = useState('');
  const [diemToiDa, setDiemToiDa] = useState(10);
  const [tepDinhKem, setTepDinhKem] = useState('');
  const [dangXuLy, setDangXuLy] = useState(false);
  const [loi, setLoi] = useState('');
  const [cheDoXemTruoc, setCheDoXemTruoc] = useState(false); // false = Soạn thảo, true = Xem dạng tài liệu đẹp

  // AI Assistant State
  const [moPanelAi, setMoPanelAi] = useState(false);
  const [chuDeAi, setChuDeAi] = useState('');
  const [doKhoAi, setDoKhoAi] = useState('TRUNG_BINH');
  const [yeuCauThemAi, setYeuCauThemAi] = useState('');
  const [dangGoiAi, setDangGoiAi] = useState(false);

  // File Upload State
  const [dangTaiFile, setDangTaiFile] = useState(false);
  const [thongTinFile, setThongTinFile] = useState(null);

  const navigate = useNavigate();

  useEffect(() => {
    lopHocDichVu.layDanhSach().then(ds => {
      setDanhSachLop(ds || []);
      if (ds && ds.length > 0) {
        if (lopHocIdParam) {
          setDanhSachLopChon([lopHocIdParam]);
        } else {
          setDanhSachLopChon([ds[0].id.toString()]);
        }
      }
    }).catch(console.error);

    // Mặc định hạn nộp: 7 ngày tới lúc 23:59
    datHanNopNhanh(7);
  }, [lopHocIdParam]);

  const toggleChonLop = (id) => {
    const idStr = id.toString();
    setDanhSachLopChon(prev => {
      if (prev.includes(idStr)) {
        if (prev.length === 1) {
          alert('Cần chọn ít nhất 1 lớp học để giao bài tập');
          return prev;
        }
        return prev.filter(x => x !== idStr);
      } else {
        return [...prev, idStr];
      }
    });
  };

  // Danh sách lớp sau khi áp dụng tìm kiếm & bộ lọc
  const danhSachLopHienThi = useMemo(() => {
    return danhSachLop.filter((l) => {
      // 1. Lọc theo từ khóa tìm kiếm (tên lớp hoặc mã lớp)
      if (tuKhoaLop.trim()) {
        const query = tuKhoaLop.trim().toLowerCase();
        const matchTen = (l.tenLop || '').toLowerCase().includes(query);
        const matchMa = (l.maLop || '').toLowerCase().includes(query);
        if (!matchTen && !matchMa) return false;
      }

      // 2. Lọc theo trạng thái đã chọn / chưa chọn
      const isSelected = danhSachLopChon.includes(l.id.toString());
      if (boLocTrangThaiLop === 'DA_CHON' && !isSelected) return false;
      if (boLocTrangThaiLop === 'CHUA_CHON' && isSelected) return false;

      return true;
    });
  }, [danhSachLop, tuKhoaLop, boLocTrangThaiLop, danhSachLopChon]);

  const handleChonTatCaLop = () => {
    const mucTieu = (tuKhoaLop.trim() || boLocTrangThaiLop !== 'TAT_CA') ? danhSachLopHienThi : danhSachLop;
    const targetIds = mucTieu.map(l => l.id.toString());
    setDanhSachLopChon(prev => Array.from(new Set([...prev, ...targetIds])));
  };

  const handleBoChonTatCa = () => {
    if (danhSachLop.length > 0) {
      setDanhSachLopChon([danhSachLop[0].id.toString()]);
    }
  };

  const datHanNopNhanh = (soNgay) => {
    const d = new Date();
    d.setDate(d.getDate() + soNgay);
    d.setHours(23, 59, 0, 0);
    // Convert to local datetime-local string
    const offset = d.getTimezoneOffset();
    const localDate = new Date(d.getTime() - offset * 60 * 1000);
    setHanNop(localDate.toISOString().slice(0, 16));
  };

  const [thongBaoAi, setThongBaoAi] = useState('');

  const handleChayAiSoanBai = async () => {
    if (!chuDeAi.trim()) {
      alert('Vui lòng nhập chủ đề bài tập để AI biên soạn!');
      return;
    }
    setDangGoiAi(true);
    setThongBaoAi('');
    try {
      const lopChon = danhSachLop.find(l => danhSachLopChon.includes(l.id.toString()));
      const res = await aiDichVu.soanBaiTap({
        chuDe: chuDeAi.trim(),
        doKho: doKhoAi,
        yeuCauBoSung: yeuCauThemAi.trim(),
        tenMonHoc: lopChon?.tenLop || 'Công nghệ Thông tin'
      });

      if (res) {
        if (res.tieuDe) setTieuDe(res.tieuDe);
        if (res.noiDung) setNoiDung(res.noiDung);
        if (res.diemToiDa) setDiemToiDa(res.diemToiDa);
        if (res.soNgayGoiY) datHanNopNhanh(res.soNgayGoiY);
        setCheDoXemTruoc(true); // Hiển thị ngay dạng tài liệu trực quan đẹp mắt
        setThongBaoAi('🎉 AI đã biên soạn đề bài & rubric chấm điểm thành công! Giao diện tài liệu chuẩn đã được tạo bên dưới.');
      }

      setMoPanelAi(false);
    } catch (err) {
      console.error('Lỗi AI soạn bài:', err);
      alert('Không thể kết nối AI: ' + (err.response?.data?.thongDiep || 'Vui lòng khởi động lại backend để áp dụng endpoint mới.'));
    } finally {
      setDangGoiAi(false);
    }
  };

  const handleUploadFile = async (e) => {
    const file = e.target.files?.[0];
    if (!file) return;

    setDangTaiFile(true);
    try {
      const res = await tepTinDichVu.taiLen(file);
      setTepDinhKem(res.url);
      setThongTinFile(res);
    } catch (err) {
      alert('Tải tệp đính kèm thất bại: ' + (err.response?.data?.thongDiep || err.message));
    } finally {
      setDangTaiFile(false);
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (danhSachLopChon.length === 0 || !tieuDe.trim() || !noiDung.trim() || !hanNop) {
      setLoi('Vui lòng chọn ít nhất một lớp học và điền đầy đủ các thông tin bắt buộc');
      return;
    }

    setDangXuLy(true);
    setLoi('');

    try {
      await baiTapDichVu.taomoi({
        lopHocId: Number(danhSachLopChon[0]),
        danhSachLopHocId: danhSachLopChon.map(Number),
        tieuDe: tieuDe.trim(),
        noiDung: noiDung.trim(),
        hanNop: new Date(hanNop).toISOString(),
        diemToiDa: Number(diemToiDa),
        tepDinhKem: tepDinhKem.trim() || null
      });

      if (danhSachLopChon.length === 1) {
        navigate(`/giao-vien/lop/${danhSachLopChon[0]}`);
      } else {
        navigate('/giao-vien');
      }
    } catch (err) {
      setLoi(err.response?.data?.thongDiep || 'Không thể tạo bài tập');
    } finally {
      setDangXuLy(false);
    }
  };

  const lopDauTienId = danhSachLopChon.length > 0 ? danhSachLopChon[0] : null;

  return (
    <div className="max-w-4xl mx-auto space-y-6 pb-12">
      {/* Back Link */}
      <Link
        to={lopDauTienId ? `/giao-vien/lop/${lopDauTienId}` : '/giao-vien'}
        className="inline-flex items-center gap-2 text-sm font-semibold text-slate-500 hover:text-blue-600 transition"
      >
        <ArrowLeft className="w-4 h-4" />
        <span>Quay lại</span>
      </Link>

      {/* Main Container */}
      <div className="rounded-3xl bg-white p-6 sm:p-8 border border-slate-200/80 shadow-sm space-y-6">
        
        {/* Header with AI Assistant Button */}
        <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4 pb-5 border-b border-slate-100">
          <div className="flex items-center gap-3.5">
            <div className="flex h-12 w-12 items-center justify-center rounded-2xl bg-blue-50 text-blue-600 shadow-xs">
              <FileText className="w-6 h-6" />
            </div>
            <div>
              <h1 className="text-2xl font-bold text-slate-800 tracking-tight">
                Giao bài tập
              </h1>
              <p className="text-sm text-slate-500 mt-0.5">
                Tạo bài tập và phân bổ đến các lớp học
              </p>
            </div>
          </div>

          <button
            type="button"
            onClick={() => setMoPanelAi(!moPanelAi)}
            className="inline-flex items-center gap-2 px-4 py-2.5 rounded-xl bg-gradient-to-r from-indigo-600 to-blue-600 hover:from-indigo-700 hover:to-blue-700 text-white text-sm font-semibold shadow-sm transition active:scale-95"
          >
            <Sparkles className="w-4 h-4 text-amber-300" />
            <span>AI Soạn đề</span>
          </button>
        </div>

        {/* AI Assistant Modal / Accordion Drawer */}
        {moPanelAi && (
          <div className="rounded-2xl bg-indigo-50/70 p-5 border border-indigo-100 space-y-4 animate-in fade-in duration-200">
            <div className="flex items-center justify-between">
              <div className="flex items-center gap-2">
                <Sparkles className="w-4 h-4 text-indigo-600" />
                <h3 className="text-sm font-bold text-indigo-900">
                  AI Soạn đề tự động
                </h3>
              </div>
              <button
                type="button"
                onClick={() => setMoPanelAi(false)}
                className="text-xs font-semibold text-indigo-600 hover:text-indigo-800"
              >
                Đóng
              </button>
            </div>

            <div className="grid grid-cols-1 sm:grid-cols-2 gap-3.5">
              <div>
                <label className="block text-xs font-bold text-slate-700 mb-1">
                  Chủ đề bài tập <span className="text-rose-500">*</span>
                </label>
                <input
                  type="text"
                  placeholder="Ví dụ: Xây dựng REST API Quản lý thư viện..."
                  value={chuDeAi}
                  onChange={(e) => setChuDeAi(e.target.value)}
                  className="w-full px-3.5 py-2.5 text-sm bg-white border border-indigo-200 rounded-xl focus:border-indigo-600 outline-none shadow-2xs"
                />
              </div>

              <div>
                <label className="block text-xs font-bold text-slate-700 mb-1">
                  Mức độ khó
                </label>
                <select
                  value={doKhoAi}
                  onChange={(e) => setDoKhoAi(e.target.value)}
                  className="w-full px-3.5 py-2.5 text-sm bg-white border border-indigo-200 rounded-xl focus:border-indigo-600 outline-none shadow-2xs"
                >
                  <option value="CO_BAN">Cơ bản</option>
                  <option value="TRUNG_BINH">Trung bình</option>
                  <option value="NANG_CAO">Nâng cao</option>
                </select>
              </div>
            </div>

            <div>
              <label className="block text-xs font-bold text-slate-700 mb-1">
                Yêu cầu bổ sung (tùy chọn)
              </label>
              <input
                type="text"
                placeholder="Ví dụ: Sử dụng Spring Boot, có mã hóa mật khẩu..."
                value={yeuCauThemAi}
                onChange={(e) => setYeuCauThemAi(e.target.value)}
                className="w-full px-3.5 py-2.5 text-sm bg-white border border-indigo-200 rounded-xl focus:border-indigo-600 outline-none shadow-2xs"
              />
            </div>

            <div className="flex justify-end pt-1">
              <button
                type="button"
                onClick={handleChayAiSoanBai}
                disabled={dangGoiAi}
                className="inline-flex items-center gap-2 px-5 py-2.5 rounded-xl bg-indigo-600 hover:bg-indigo-700 text-white text-sm font-bold shadow-sm transition disabled:opacity-50"
              >
                {dangGoiAi ? (
                  <>
                    <div className="w-4 h-4 border-2 border-white border-t-transparent rounded-full animate-spin" />
                    <span>Đang soạn đề...</span>
                  </>
                ) : (
                  <>
                    <Zap className="w-4 h-4" />
                    <span>Tạo đề bài ngay</span>
                  </>
                )}
              </button>
            </div>
          </div>
        )}

        {thongBaoAi && (
          <div className="p-3.5 text-sm font-semibold text-emerald-800 bg-emerald-50 border border-emerald-200 rounded-2xl flex items-center justify-between">
            <span>{thongBaoAi}</span>
            <button type="button" onClick={() => setThongBaoAi('')} className="text-emerald-600 hover:text-emerald-900 ml-2">✕</button>
          </div>
        )}

        {loi && (
          <div className="p-3.5 text-sm text-rose-700 bg-rose-50 border border-rose-200 rounded-2xl">
            {loi}
          </div>
        )}

        <form onSubmit={handleSubmit} className="space-y-6">
          {/* Multi-Class Selection */}
          <div className="space-y-3.5 p-4 sm:p-5 rounded-2xl bg-slate-50 border border-slate-200">
            <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-2.5 pb-2 border-b border-slate-200/70">
              <div className="flex items-center gap-2">
                <Layers className="w-5 h-5 text-blue-600" />
                <label className="text-sm font-bold text-slate-800">
                  Lớp nhận bài tập <span className="text-rose-500">*</span>
                </label>
                <span className="px-2.5 py-0.5 rounded-full bg-blue-100 text-blue-800 text-xs font-bold">
                  Đã chọn {danhSachLopChon.length}/{danhSachLop.length}
                </span>
              </div>

              <div className="flex items-center gap-2">
                <button
                  type="button"
                  onClick={handleChonTatCaLop}
                  className="px-3 py-1.5 text-xs font-bold rounded-lg bg-blue-50 text-blue-700 hover:bg-blue-100 border border-blue-200 transition"
                >
                  {(tuKhoaLop.trim() || boLocTrangThaiLop !== 'TAT_CA') 
                    ? `Chọn ${danhSachLopHienThi.length} lớp đang lọc`
                    : 'Chọn tất cả'}
                </button>
                <button
                  type="button"
                  onClick={handleBoChonTatCa}
                  className="px-3 py-1.5 text-xs font-bold rounded-lg bg-white text-slate-600 hover:bg-slate-100 border border-slate-200 transition"
                >
                  Chỉ chọn 1 lớp
                </button>
              </div>
            </div>

            {/* Search & Filter */}
            <div className="flex flex-col sm:flex-row items-stretch sm:items-center justify-between gap-2.5">
              <div className="relative flex-1">
                <Search className="w-4 h-4 text-slate-400 absolute left-3.5 top-1/2 -translate-y-1/2" />
                <input
                  type="text"
                  value={tuKhoaLop}
                  onChange={(e) => setTuKhoaLop(e.target.value)}
                  placeholder="Tìm theo tên lớp hoặc mã lớp..."
                  className="w-full pl-10 pr-9 py-2 text-sm bg-white border border-slate-200 rounded-xl focus:border-blue-600 outline-none transition placeholder:text-slate-400"
                />
                {tuKhoaLop && (
                  <button
                    type="button"
                    onClick={() => setTuKhoaLop('')}
                    className="absolute right-3 top-1/2 -translate-y-1/2 p-0.5 rounded text-slate-400 hover:text-slate-700"
                  >
                    <X className="w-4 h-4" />
                  </button>
                )}
              </div>

              <div className="flex items-center gap-1 bg-slate-200/70 p-1 rounded-xl shrink-0">
                <button
                  type="button"
                  onClick={() => setBoLocTrangThaiLop('TAT_CA')}
                  className={`px-3 py-1 rounded-lg text-xs font-bold transition ${
                    boLocTrangThaiLop === 'TAT_CA'
                      ? 'bg-white text-blue-700 shadow-2xs'
                      : 'text-slate-600 hover:text-slate-900'
                  }`}
                >
                  Tất cả ({danhSachLop.length})
                </button>
                <button
                  type="button"
                  onClick={() => setBoLocTrangThaiLop('DA_CHON')}
                  className={`px-3 py-1 rounded-lg text-xs font-bold transition ${
                    boLocTrangThaiLop === 'DA_CHON'
                      ? 'bg-white text-blue-700 shadow-2xs'
                      : 'text-slate-600 hover:text-slate-900'
                  }`}
                >
                  Đã chọn ({danhSachLopChon.length})
                </button>
                <button
                  type="button"
                  onClick={() => setBoLocTrangThaiLop('CHUA_CHON')}
                  className={`px-3 py-1 rounded-lg text-xs font-bold transition ${
                    boLocTrangThaiLop === 'CHUA_CHON'
                      ? 'bg-white text-blue-700 shadow-2xs'
                      : 'text-slate-600 hover:text-slate-900'
                  }`}
                >
                  Chưa chọn ({Math.max(0, danhSachLop.length - danhSachLopChon.length)})
                </button>
              </div>
            </div>

            {/* List of Classes */}
            {danhSachLop.length === 0 ? (
              <div className="p-4 text-center text-sm text-slate-400">
                Đang tải danh sách lớp học...
              </div>
            ) : danhSachLopHienThi.length === 0 ? (
              <div className="py-6 px-4 text-center rounded-2xl bg-white border border-dashed border-slate-200 space-y-2">
                <p className="text-sm font-bold text-slate-600">Không tìm thấy lớp học phù hợp</p>
                <button
                  type="button"
                  onClick={() => { setTuKhoaLop(''); setBoLocTrangThaiLop('TAT_CA'); }}
                  className="px-3 py-1.5 rounded-lg bg-blue-50 text-blue-700 text-xs font-bold hover:bg-blue-100 transition"
                >
                  Hiện tất cả lớp
                </button>
              </div>
            ) : (
              <div className="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 gap-2.5">
                {danhSachLopHienThi.map((l) => {
                  const isSelected = danhSachLopChon.includes(l.id.toString());
                  return (
                    <div
                      key={l.id}
                      onClick={() => toggleChonLop(l.id)}
                      className={`p-3.5 rounded-2xl border text-left cursor-pointer transition flex items-center justify-between gap-2.5 select-none ${
                        isSelected
                          ? 'border-blue-600 bg-blue-50/80 shadow-xs ring-1 ring-blue-600/30'
                          : 'border-slate-200 bg-white hover:border-slate-300 hover:bg-slate-50/60'
                      }`}
                    >
                      <div className="min-w-0 flex-1">
                        <p className={`text-sm font-bold truncate ${isSelected ? 'text-blue-950' : 'text-slate-800'}`}>
                          {l.tenLop}
                        </p>
                        <div className="flex items-center gap-2 mt-0.5 text-xs text-slate-500">
                          <span>Mã: <strong className="font-mono text-slate-700">{l.maLop}</strong></span>
                          {l.soLuongSinhVien !== undefined && (
                            <span>• {l.soLuongSinhVien} SV</span>
                          )}
                        </div>
                      </div>

                      <div className={`w-5 h-5 rounded-lg flex items-center justify-center shrink-0 transition ${
                        isSelected
                          ? 'bg-blue-600 text-white'
                          : 'border-2 border-slate-300 bg-white'
                      }`}>
                        {isSelected && <Check className="w-3.5 h-3.5 stroke-[3]" />}
                      </div>
                    </div>
                  );
                })}
              </div>
            )}
          </div>

          {/* Title input */}
          <div>
            <label className="block text-sm font-bold text-slate-800 mb-2">
              Tiêu đề bài tập <span className="text-rose-500">*</span>
            </label>
            <input
              type="text"
              required
              placeholder="Nhập tiêu đề bài tập..."
              value={tieuDe}
              onChange={(e) => setTieuDe(e.target.value)}
              className="w-full px-4 py-2.5 text-sm font-semibold bg-slate-50 border border-slate-200 rounded-xl focus:bg-white focus:border-blue-600 outline-none transition"
            />
          </div>

          {/* Content Editor with Preview Switch */}
          <div className="space-y-3">
            <div className="flex items-center justify-between gap-2">
              <label className="text-sm font-bold text-slate-800 flex items-center gap-2">
                <BookOpen className="w-4 h-4 text-blue-600" />
                <span>Nội dung bài tập</span> <span className="text-rose-500">*</span>
              </label>

              {/* View Switch Buttons */}
              <div className="flex items-center bg-slate-100 p-1 rounded-xl border border-slate-200">
                <button
                  type="button"
                  onClick={() => setCheDoXemTruoc(false)}
                  className={`flex items-center gap-1.5 px-3 py-1.5 text-xs font-bold rounded-lg transition ${
                    !cheDoXemTruoc 
                      ? 'bg-white text-slate-900 shadow-xs' 
                      : 'text-slate-600 hover:text-slate-900'
                  }`}
                >
                  <Edit3 className="w-3.5 h-3.5" />
                  <span>Soạn thảo</span>
                </button>
                <button
                  type="button"
                  onClick={() => setCheDoXemTruoc(true)}
                  className={`flex items-center gap-1.5 px-3 py-1.5 text-xs font-bold rounded-lg transition ${
                    cheDoXemTruoc 
                      ? 'bg-blue-600 text-white shadow-xs' 
                      : 'text-slate-600 hover:text-slate-900'
                  }`}
                >
                  <Eye className="w-3.5 h-3.5" />
                  <span>Xem trước</span>
                </button>
              </div>
            </div>

            {/* Visual View Mode */}
            {cheDoXemTruoc ? (
              <div className="space-y-3">
                {noiDung ? (
                  <div>
                    <NoiDungBaiTapCard
                      noiDung={noiDung}
                      tieuDe={tieuDe || 'Chi tiết đề bài thực hành'}
                      diemToiDa={diemToiDa}
                      hanNop={hanNop}
                      tenLop={danhSachLop.filter(l => danhSachLopChon.includes(l.id.toString())).map(l => l.tenLop).join(', ') || 'Lớp học'}
                    />
                    <div className="mt-3 flex justify-end">
                      <button
                        type="button"
                        onClick={() => setCheDoXemTruoc(false)}
                        className="inline-flex items-center gap-1.5 px-4 py-2 rounded-xl bg-slate-100 hover:bg-slate-200 text-slate-700 text-xs font-bold transition"
                      >
                        <Edit3 className="w-3.5 h-3.5" />
                        <span>Chỉnh sửa nội dung</span>
                      </button>
                    </div>
                  </div>
                ) : (
                  <div className="p-8 rounded-2xl bg-slate-50 border-2 border-dashed border-slate-200 text-center space-y-3">
                    <BookOpen className="w-8 h-8 text-slate-300 mx-auto" />
                    <p className="text-sm font-semibold text-slate-600">Chưa có nội dung đề bài</p>
                    <button
                      type="button"
                      onClick={() => setMoPanelAi(true)}
                      className="inline-flex items-center gap-1.5 px-4 py-2 rounded-xl bg-indigo-50 text-indigo-700 font-bold text-xs hover:bg-indigo-100 transition"
                    >
                      <Sparkles className="w-4 h-4" />
                      <span>Dùng AI Soạn đề</span>
                    </button>
                  </div>
                )}
              </div>
            ) : (
              /* Editor Mode with Helper Toolbar */
              <div className="space-y-2">
                <div className="flex flex-wrap items-center gap-1.5 p-2 bg-slate-50 rounded-xl border border-slate-200">
                  <span className="text-xs font-bold text-slate-400 px-1">Chèn nhanh:</span>
                  
                  <button
                    type="button"
                    onClick={() => setNoiDung(prev => (prev ? prev + '\n\n' : '') + '#### 1. Mục tiêu học tập\n- Nắm vững kiến thức nền tảng...\n- Tối ưu hiệu năng và xử lý ngoại lệ.')}
                    className="inline-flex items-center gap-1 px-2.5 py-1 rounded-lg bg-emerald-50 text-emerald-800 hover:bg-emerald-100 border border-emerald-200 text-xs font-semibold transition"
                  >
                    <Target className="w-3.5 h-3.5 text-emerald-600" />
                    <span>+ Mục tiêu</span>
                  </button>

                  <button
                    type="button"
                    onClick={() => setNoiDung(prev => (prev ? prev + '\n\n' : '') + '#### 2. Yêu cầu chi tiết\n- Viết mã nguồn sạch (Clean Code), có chú thích rõ ràng.\n- Cung cấp RESTful API đáp ứng các ca sử dụng.')}
                    className="inline-flex items-center gap-1 px-2.5 py-1 rounded-lg bg-blue-50 text-blue-800 hover:bg-blue-100 border border-blue-200 text-xs font-semibold transition"
                  >
                    <Code className="w-3.5 h-3.5 text-blue-600" />
                    <span>+ Yêu cầu</span>
                  </button>

                  <button
                    type="button"
                    onClick={() => setNoiDung(prev => (prev ? prev + '\n\n' : '') + '#### 3. Bộ dữ liệu mẫu & Test cases\n- Test Case 1: Đầu vào hợp lệ -> Kết quả mong đợi...\n- Test Case 2: Kiểm tra biên và xử lý lỗi.')}
                    className="inline-flex items-center gap-1 px-2.5 py-1 rounded-lg bg-purple-50 text-purple-800 hover:bg-purple-100 border border-purple-200 text-xs font-semibold transition"
                  >
                    <Terminal className="w-3.5 h-3.5 text-purple-600" />
                    <span>+ Test Case</span>
                  </button>

                  <button
                    type="button"
                    onClick={() => setNoiDung(prev => (prev ? prev + '\n\n' : '') + '#### 4. Thang điểm & Tiêu chí đánh giá\n- Hoàn thiện chức năng chính: 6.0 điểm\n- Xử lý ngoại lệ & Clean Code: 2.0 điểm\n- Báo cáo và kiểm thử: 2.0 điểm')}
                    className="inline-flex items-center gap-1 px-2.5 py-1 rounded-lg bg-amber-50 text-amber-900 hover:bg-amber-100 border border-amber-200 text-xs font-semibold transition"
                  >
                    <Award className="w-3.5 h-3.5 text-amber-600" />
                    <span>+ Thang điểm</span>
                  </button>

                  <div className="h-4 w-px bg-slate-200 mx-1 hidden sm:block" />

                  <button
                    type="button"
                    onClick={() => setNoiDung(prev => prev + ' **nội dung in đậm** ')}
                    className="p-1.5 rounded-lg bg-white hover:bg-slate-100 text-slate-700 border border-slate-200 text-xs font-bold transition"
                    title="In đậm"
                  >
                    <Bold className="w-3.5 h-3.5" />
                  </button>

                  <button
                    type="button"
                    onClick={() => setNoiDung(prev => (prev ? prev + '\n- ' : '- '))}
                    className="p-1.5 rounded-lg bg-white hover:bg-slate-100 text-slate-700 border border-slate-200 text-xs font-bold transition"
                    title="Gạch đầu dòng"
                  >
                    <List className="w-3.5 h-3.5" />
                  </button>
                </div>

                <textarea
                  required
                  rows="12"
                  placeholder="Nhập yêu cầu bài tập hoặc sử dụng AI để soạn đề..."
                  value={noiDung}
                  onChange={(e) => setNoiDung(e.target.value)}
                  className="w-full p-4 text-sm font-mono bg-slate-50 border border-slate-200 rounded-2xl focus:bg-white focus:border-blue-600 outline-none transition leading-relaxed resize-y"
                />
              </div>
            )}
          </div>

          {/* Deadline & Max Score */}
          <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
            <div>
              <div className="flex items-center justify-between mb-2">
                <label className="text-sm font-bold text-slate-800">
                  Thời hạn nộp <span className="text-rose-500">*</span>
                </label>
                <div className="flex items-center gap-1">
                  <button
                    type="button"
                    onClick={() => datHanNopNhanh(3)}
                    className="px-2 py-0.5 text-xs font-semibold bg-slate-100 hover:bg-blue-50 hover:text-blue-600 rounded-md transition"
                  >
                    +3 ngày
                  </button>
                  <button
                    type="button"
                    onClick={() => datHanNopNhanh(7)}
                    className="px-2 py-0.5 text-xs font-semibold bg-slate-100 hover:bg-blue-50 hover:text-blue-600 rounded-md transition"
                  >
                    +7 ngày
                  </button>
                  <button
                    type="button"
                    onClick={() => datHanNopNhanh(14)}
                    className="px-2 py-0.5 text-xs font-semibold bg-slate-100 hover:bg-blue-50 hover:text-blue-600 rounded-md transition"
                  >
                    +14 ngày
                  </button>
                </div>
              </div>
              <input
                type="datetime-local"
                required
                value={hanNop}
                onChange={(e) => setHanNop(e.target.value)}
                className="w-full px-4 py-2.5 text-sm bg-slate-50 border border-slate-200 rounded-xl focus:bg-white focus:border-blue-600 outline-none transition"
              />
            </div>

            <div>
              <label className="block text-sm font-bold text-slate-800 mb-2">
                Điểm tối đa <span className="text-rose-500">*</span>
              </label>
              <input
                type="number"
                min="1"
                max="100"
                step="0.5"
                required
                value={diemToiDa}
                onChange={(e) => setDiemToiDa(e.target.value)}
                className="w-full px-4 py-2.5 text-sm font-bold bg-slate-50 border border-slate-200 rounded-xl focus:bg-white focus:border-blue-600 outline-none transition"
              />
            </div>
          </div>

          {/* File Upload Attachment */}
          <div>
            <label className="block text-sm font-bold text-slate-800 mb-2">
              Tệp đính kèm (tùy chọn)
            </label>
            <div className="flex items-center gap-3">
              <label className="cursor-pointer inline-flex items-center gap-2 px-4 py-2.5 rounded-xl border border-slate-200 bg-slate-50 hover:bg-slate-100 text-sm font-semibold text-slate-700 transition">
                <Upload className="w-4 h-4 text-blue-600" />
                <span>{dangTaiFile ? 'Đang tải...' : 'Tải tệp lên'}</span>
                <input
                  type="file"
                  onChange={handleUploadFile}
                  disabled={dangTaiFile}
                  className="hidden"
                />
              </label>

              <div className="flex-1">
                <input
                  type="text"
                  placeholder="Hoặc dán URL tệp đính kèm / repo..."
                  value={tepDinhKem}
                  onChange={(e) => setTepDinhKem(e.target.value)}
                  className="w-full px-4 py-2.5 text-sm font-mono bg-slate-50 border border-slate-200 rounded-xl focus:bg-white focus:border-blue-600 outline-none transition"
                />
              </div>

              {tepDinhKem && (
                <button
                  type="button"
                  onClick={() => { setTepDinhKem(''); setThongTinFile(null); }}
                  className="p-2.5 text-rose-600 hover:bg-rose-50 rounded-xl transition"
                  title="Xóa tệp đính kèm"
                >
                  <Trash2 className="w-4 h-4" />
                </button>
              )}
            </div>
          </div>

          {/* Submit Actions */}
          <div className="flex items-center justify-end gap-3 pt-5 border-t border-slate-100">
            <Link
              to={lopDauTienId ? `/giao-vien/lop/${lopDauTienId}` : '/giao-vien'}
              className="px-5 py-2.5 text-sm font-semibold text-slate-600 hover:bg-slate-100 rounded-xl transition"
            >
              Hủy
            </Link>

            <button
              type="submit"
              disabled={dangXuLy}
              className="inline-flex items-center gap-2 px-6 py-2.5 text-sm font-bold text-white bg-blue-600 hover:bg-blue-700 rounded-xl shadow-sm transition active:scale-95 disabled:opacity-50"
            >
              <Send className="w-4 h-4" />
              <span>{dangXuLy ? 'Đang giao...' : 'Giao bài tập'}</span>
            </button>
          </div>
        </form>
      </div>
    </div>
  );
};

export default TaoBaiTap;
