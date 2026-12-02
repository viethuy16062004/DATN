import React, { useState, useEffect } from 'react';
import { useNavigate, Link } from 'react-router-dom';
import { lopHocDichVu } from '../../dung_chung/dich_vu/lopHocDichVu';
import { aiDichVu } from '../../sinh_vien/dich_vu/aiDichVu';
import { dungXacThuc } from '../../dung_chung/kho_luu_tru/NguCanhXacThuc';
import { BANG_MAU_LOP_HOC } from '../thanh_phan/ModalChinhSuaLop';
import { layDanhXungGiaoVien } from '../../dung_chung/tien_ich/danhXung';
import { 
  ArrowLeft, 
  Sparkles, 
  Check, 
  Shuffle, 
  Users, 
  GraduationCap, 
  Send, 
  Eye, 
  Bot,
  Mail,
  KeyRound,
  Lock,
  AlertCircle,
  Plus
} from 'lucide-react';

const GOI_Y_MON_HOC = [
  'Web Fullstack',
  'Cấu trúc dữ liệu & GT',
  'Trí tuệ nhân tạo (AI)',
  'Lập trình Di động',
  'An toàn mạng',
  'Kiến trúc phần mềm'
];

export const TaoLopHoc = () => {
  const { nguoiDung } = dungXacThuc();
  const navigate = useNavigate();

  const [tenLop, setTenLop] = useState('');
  const [maLop, setMaLop] = useState('');
  const [moTa, setMoTa] = useState('');
  const [anhBia, setAnhBia] = useState(BANG_MAU_LOP_HOC[0].id);
  const [hocKy, setHocKy] = useState('Học kỳ 1 (2026 - 2027)');
  const [kichHoatAi, setKichHoatAi] = useState(true);
  const [choPhepMaLop, setChoPhepMaLop] = useState(true);

  const [dangXuLy, setDangXuLy] = useState(false);
  const [dangGoiAi, setDangGoiAi] = useState(false);
  const [loi, setLoi] = useState('');

  // Tự sinh mã lớp 6 ký tự
  useEffect(() => {
    taoMaLopNgauNhien();
  }, []);

  const taoMaLopNgauNhien = () => {
    const chars = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
    let res = '';
    for (let i = 0; i < 6; i++) {
      res += chars.charAt(Math.floor(Math.random() * chars.length));
    }
    setMaLop(res);
  };

  const handleAiTaoDeCuong = async () => {
    if (!tenLop.trim()) {
      alert('Vui lòng nhập tên lớp học trước để AI gợi ý mô tả!');
      return;
    }
    setDangGoiAi(true);
    try {
      const res = await aiDichVu.soanBaiTap({
        chuDe: tenLop.trim(),
        doKho: 'TRUNG_BINH',
        yeuCauBoSung: 'Soạn tóm tắt mục tiêu môn học và nội dung chính trong 3 câu ngắn gọn',
        tenMonHoc: tenLop.trim()
      });

      if (res.noiDung) {
        setMoTa(res.noiDung.slice(0, 350));
      }
    } catch (err) {
      console.error('Lỗi AI soạn mô tả:', err);
      alert('Không thể kết nối AI. Vui lòng thử lại.');
    } finally {
      setDangGoiAi(false);
    }
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!tenLop.trim()) {
      setLoi('Vui lòng nhập tên lớp học');
      return;
    }

    setDangXuLy(true);
    setLoi('');

    try {
      const res = await lopHocDichVu.taomoi({
        tenLop: tenLop.trim(),
        maLop: maLop.trim().toUpperCase() || undefined,
        moTa: moTa.trim(),
        anhBia: anhBia,
        choPhepMaLop: choPhepMaLop
      });

      navigate(`/giao-vien/lop/${res.id}`);
    } catch (err) {
      setLoi(err.response?.data?.thongDiep || 'Không thể tạo lớp học. Vui lòng thử lại.');
    } finally {
      setDangXuLy(false);
    }
  };

  const mauChon = BANG_MAU_LOP_HOC.find(m => m.id === anhBia) || BANG_MAU_LOP_HOC[0];

  return (
    <div className="max-w-6xl mx-auto space-y-5 pb-16">
      {/* Top Breadcrumb Link */}
      <Link
        to="/giao-vien/lop-hoc"
        className="inline-flex items-center gap-1.5 text-xs font-bold text-slate-500 hover:text-blue-600 transition"
      >
        <ArrowLeft className="w-4 h-4" />
        <span>Quay lại danh sách lớp học</span>
      </Link>

      <div className="grid grid-cols-1 lg:grid-cols-12 gap-6 items-start">
        
        {/* Left Form: Clean, concise & visual */}
        <div className="lg:col-span-7 bg-white rounded-3xl border border-slate-200/80 p-6 sm:p-7 shadow-xs space-y-6">
          <div>
            <h1 className="text-xl sm:text-2xl font-black text-slate-900 tracking-tight">
              Tạo Lớp Học Mới
            </h1>
            <p className="text-xs text-slate-500 mt-1">
              Thiết lập thông tin học phần và giao diện trực quan cho lớp học
            </p>
          </div>

          {loi && (
            <div className="p-3.5 rounded-2xl bg-rose-50 border border-rose-200 text-xs font-bold text-rose-700 flex items-center gap-2">
              <AlertCircle className="w-4 h-4 shrink-0" />
              <span>{loi}</span>
            </div>
          )}

          <form onSubmit={handleSubmit} className="space-y-5">
            {/* 1. Tên lớp học */}
            <div className="space-y-2">
              <label className="block text-xs font-bold text-slate-700">
                Tên lớp học / Học phần <span className="text-rose-500">*</span>
              </label>
              <input
                type="text"
                required
                placeholder="VD: Lập trình Web Fullstack React & Spring Boot"
                value={tenLop}
                onChange={(e) => setTenLop(e.target.value)}
                className="w-full px-4 py-2.5 text-xs font-bold bg-slate-50 border border-slate-200 rounded-xl focus:bg-white focus:border-blue-600 outline-none transition"
              />

              {/* Compact quick pills */}
              <div className="flex flex-wrap items-center gap-1.5 pt-1">
                <span className="text-[11px] text-slate-400 font-semibold mr-1">Gợi ý nhanh:</span>
                {GOI_Y_MON_HOC.map((mon) => (
                  <button
                    key={mon}
                    type="button"
                    onClick={() => setTenLop(mon)}
                    className={`px-2.5 py-1 rounded-lg text-[11px] font-semibold transition border ${
                      tenLop === mon 
                        ? 'bg-blue-600 text-white border-blue-600' 
                        : 'bg-slate-50 text-slate-600 border-slate-200 hover:bg-slate-100'
                    }`}
                  >
                    {mon}
                  </button>
                ))}
              </div>
            </div>

            {/* 2. Mã lớp & Học kỳ */}
            <div className="grid grid-cols-1 sm:grid-cols-2 gap-3 pt-1">
              <div>
                <div className="flex items-center justify-between mb-1.5">
                  <label className="text-xs font-bold text-slate-700">
                    Mã vào lớp <span className="text-rose-500">*</span>
                  </label>
                  <button
                    type="button"
                    onClick={taoMaLopNgauNhien}
                    className="inline-flex items-center gap-1 text-[11px] font-bold text-blue-600 hover:text-blue-800"
                  >
                    <Shuffle className="w-3 h-3" />
                    <span>Đổi mã</span>
                  </button>
                </div>
                <input
                  type="text"
                  required
                  placeholder="WEB2026"
                  value={maLop}
                  onChange={(e) => setMaLop(e.target.value.toUpperCase())}
                  className="w-full px-4 py-2.5 text-xs font-mono font-black text-blue-700 bg-slate-50 border border-slate-200 rounded-xl focus:bg-white focus:border-blue-600 outline-none transition uppercase tracking-wider"
                />
              </div>

              <div>
                <label className="block text-xs font-bold text-slate-700 mb-1.5">
                  Học kỳ
                </label>
                <select
                  value={hocKy}
                  onChange={(e) => setHocKy(e.target.value)}
                  className="w-full px-3.5 py-2.5 text-xs font-bold bg-slate-50 border border-slate-200 rounded-xl focus:bg-white focus:border-blue-600 outline-none transition"
                >
                  <option value="Học kỳ 1 (2026 - 2027)">Học kỳ 1 (2026 - 2027)</option>
                  <option value="Học kỳ 2 (2026 - 2027)">Học kỳ 2 (2026 - 2027)</option>
                  <option value="Học kỳ hè 2026">Học kỳ Hè 2026</option>
                </select>
              </div>
            </div>

            {/* 3. Mô tả học phần */}
            <div className="space-y-1.5 pt-1">
              <div className="flex items-center justify-between">
                <label className="text-xs font-bold text-slate-700">
                  Mô tả tóm tắt
                </label>
                <button
                  type="button"
                  onClick={handleAiTaoDeCuong}
                  disabled={dangGoiAi}
                  className="inline-flex items-center gap-1 px-2.5 py-1 rounded-lg bg-indigo-50 text-indigo-700 hover:bg-indigo-100 text-[11px] font-bold transition disabled:opacity-50"
                >
                  <Sparkles className="w-3 h-3 text-indigo-600" />
                  <span>{dangGoiAi ? 'AI đang soạn...' : '✨ AI gợi ý mô tả'}</span>
                </button>
              </div>

              <textarea
                rows="3"
                placeholder="Giới thiệu mục tiêu môn học, giáo trình hoặc dùng AI gợi ý..."
                value={moTa}
                onChange={(e) => setMoTa(e.target.value)}
                className="w-full px-4 py-2.5 text-xs font-medium bg-slate-50 border border-slate-200 rounded-xl focus:bg-white focus:border-blue-600 outline-none transition resize-none leading-relaxed"
              />
            </div>

            {/* 4. Chọn màu chủ đề */}
            <div className="space-y-2 pt-1">
              <label className="block text-xs font-bold text-slate-700">
                Màu sắc chủ đề
              </label>
              <div className="grid grid-cols-2 sm:grid-cols-3 gap-2">
                {BANG_MAU_LOP_HOC.map((mau) => {
                  const daChon = anhBia === mau.id;
                  return (
                    <button
                      key={mau.id}
                      type="button"
                      onClick={() => setAnhBia(mau.id)}
                      className={`p-2 rounded-xl border text-left transition flex items-center gap-2 ${
                        daChon 
                          ? 'border-blue-600 ring-2 ring-blue-500/20 bg-blue-50/40' 
                          : 'border-slate-200 hover:bg-slate-50'
                      }`}
                    >
                      <div className={`w-6 h-6 rounded-lg ${mau.bg} shrink-0 flex items-center justify-center text-white shadow-xs`}>
                        {daChon && <Check className="w-3.5 h-3.5 stroke-[3]" />}
                      </div>
                      <span className="text-[11px] font-bold text-slate-700 truncate">{mau.ten}</span>
                    </button>
                  );
                })}
              </div>
            </div>

            {/* 5. Quyền tham gia lớp học */}
            <div className="space-y-2 pt-1">
              <label className="block text-xs font-bold text-slate-700">
                Quyền tham gia lớp học
              </label>
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-2.5">
                <button
                  type="button"
                  onClick={() => setChoPhepMaLop(true)}
                  className={`p-3 rounded-2xl border text-left transition flex items-start gap-2.5 ${
                    choPhepMaLop
                      ? 'border-blue-600 bg-blue-50/60 ring-2 ring-blue-500/20 shadow-xs'
                      : 'border-slate-200 hover:bg-slate-50'
                  }`}
                >
                  <div className={`p-2 rounded-xl shrink-0 ${choPhepMaLop ? 'bg-blue-600 text-white' : 'bg-slate-100 text-slate-600'}`}>
                    <KeyRound className="w-4 h-4" />
                  </div>
                  <div className="space-y-0.5 min-w-0">
                    <p className="text-xs font-bold text-slate-800">Tự do qua Mã lớp</p>
                    <p className="text-[11px] text-slate-500 leading-snug">Sinh viên có mã hoặc link mời đều có thể tham gia ngay.</p>
                  </div>
                </button>

                <button
                  type="button"
                  onClick={() => setChoPhepMaLop(false)}
                  className={`p-3 rounded-2xl border text-left transition flex items-start gap-2.5 ${
                    !choPhepMaLop
                      ? 'border-amber-600 bg-amber-50/60 ring-2 ring-amber-500/20 shadow-xs'
                      : 'border-slate-200 hover:bg-slate-50'
                  }`}
                >
                  <div className={`p-2 rounded-xl shrink-0 ${!choPhepMaLop ? 'bg-amber-600 text-white' : 'bg-slate-100 text-slate-600'}`}>
                    <Lock className="w-4 h-4" />
                  </div>
                  <div className="space-y-0.5 min-w-0">
                    <p className="text-xs font-bold text-slate-800">Chỉ giới hạn Email</p>
                    <p className="text-[11px] text-slate-500 leading-snug">Chỉ sinh viên được giảng viên thêm Email mới được vào lớp.</p>
                  </div>
                </button>
              </div>
            </div>

            {/* Trợ lý AI */}
            <div className="p-3 rounded-2xl bg-slate-50 border border-slate-200/80">
              <label className="flex items-center justify-between cursor-pointer">
                <span className="text-xs font-bold text-slate-700 flex items-center gap-1.5">
                  <Bot className="w-4 h-4 text-blue-600" />
                  <span>Kích hoạt Trợ giảng AI 24/7 cho lớp</span>
                </span>
                <input
                  type="checkbox"
                  checked={kichHoatAi}
                  onChange={(e) => setKichHoatAi(e.target.checked)}
                  className="w-4 h-4 accent-blue-600 rounded cursor-pointer"
                />
              </label>
            </div>

            {/* Submit Action */}
            <div className="flex items-center justify-end gap-3 pt-3 border-t border-slate-100">
              <Link
                to="/giao-vien/lop-hoc"
                className="px-4 py-2.5 rounded-xl text-xs font-bold text-slate-600 hover:bg-slate-100 transition"
              >
                Hủy bỏ
              </Link>

              <button
                type="submit"
                disabled={dangXuLy}
                className="inline-flex items-center gap-2 px-6 py-2.5 rounded-xl bg-blue-600 hover:bg-blue-700 text-white text-xs font-black shadow-md shadow-blue-600/20 transition active:scale-95 disabled:opacity-50"
              >
                <Plus className="w-4 h-4" />
                <span>{dangXuLy ? 'Đang tạo...' : 'Khởi Tạo Lớp Học'}</span>
              </button>
            </div>
          </form>
        </div>

        {/* Right Side: Live Classroom Preview & Joining Methods */}
        <div className="lg:col-span-5 space-y-4 sticky top-20">
          <div className="flex items-center gap-1.5 text-xs font-bold text-slate-500 uppercase tracking-wider">
            <Eye className="w-4 h-4 text-blue-600" />
            <span>Xem trước thẻ lớp học</span>
          </div>

          {/* Visual Classroom Card */}
          <div className="rounded-3xl overflow-hidden bg-white border border-slate-200 shadow-sm hover:shadow-md transition">
            <div className={`p-5 text-white ${mauChon.bg} space-y-2`}>
              <div className="flex items-center justify-between">
                <span className="px-2.5 py-0.5 rounded-full bg-white/20 backdrop-blur-xs text-[10px] font-black uppercase">
                  {hocKy}
                </span>
                <div className="flex items-center gap-1.5">
                  <span className={`text-[10px] font-bold px-2 py-0.5 rounded-full ${choPhepMaLop ? 'bg-emerald-500/30 text-white' : 'bg-amber-400 text-amber-950 font-black'}`}>
                    {choPhepMaLop ? 'Tự do qua mã' : 'Chỉ giới hạn Email'}
                  </span>
                  <span className="px-2.5 py-0.5 rounded-full bg-amber-400 text-amber-950 text-[10px] font-black font-mono">
                    Mã: {maLop || 'XXXXXX'}
                  </span>
                </div>
              </div>

              <h3 className="text-base font-black tracking-tight leading-snug line-clamp-2">
                {tenLop || 'Tên lớp học của bạn sẽ hiển thị tại đây'}
              </h3>
              <p className="text-xs text-white/80 font-medium">
                Giảng viên: {layDanhXungGiaoVien(nguoiDung)} {nguoiDung?.hoTen || 'Giảng viên'}
              </p>
            </div>

            <div className="p-4 space-y-3">
              <p className="text-xs text-slate-500 line-clamp-2 leading-relaxed">
                {moTa || 'Mô tả học phần tóm tắt sẽ xuất hiện tại đây...'}
              </p>

              <div className="flex items-center justify-between pt-2 border-t border-slate-100 text-xs text-slate-600 font-semibold">
                <div className="flex items-center gap-1.5">
                  <Users className="w-4 h-4 text-blue-600" />
                  <span>0 sinh viên</span>
                </div>
                <div className="flex items-center gap-1.5">
                  <GraduationCap className="w-4 h-4 text-emerald-600" />
                  <span>0 bài tập</span>
                </div>
              </div>

              {kichHoatAi && (
                <div className="p-2.5 rounded-xl bg-indigo-50 border border-indigo-100 flex items-center gap-2 text-indigo-900 text-[11px] font-bold">
                  <Sparkles className="w-3.5 h-3.5 text-indigo-600 shrink-0" />
                  <span>Trợ giảng AI Sư phạm 24/7 đã bật</span>
                </div>
              )}
            </div>
          </div>

          {/* Clean Student Enrollment Guide (Compact, visual, replaces verbose tip box) */}
          <div className="p-4 rounded-3xl bg-slate-50 border border-slate-200/80 space-y-3">
            <span className="text-xs font-bold text-slate-800 uppercase tracking-wider block">
              2 Cách Sinh Viên Vào Lớp
            </span>

            <div className="space-y-2 text-xs">
              <div className="flex items-start gap-2.5 p-2.5 rounded-xl bg-white border border-slate-200/60 shadow-2xs">
                <KeyRound className="w-4 h-4 text-blue-600 shrink-0 mt-0.5" />
                <div>
                  <p className="font-bold text-slate-800">1. Nhập Mã Lớp</p>
                  <p className="text-[11px] text-slate-500 mt-0.5">Sinh viên nhập mã <strong className="text-blue-600 font-mono">{maLop}</strong> hoặc mở liên kết mời để vào lớp.</p>
                </div>
              </div>

              <div className="flex items-start gap-2.5 p-2.5 rounded-xl bg-white border border-slate-200/60 shadow-2xs">
                <Mail className="w-4 h-4 text-emerald-600 shrink-0 mt-0.5" />
                <div>
                  <p className="font-bold text-slate-800">2. Giảng Viên Thêm Qua Email</p>
                  <p className="text-[11px] text-slate-500 mt-0.5">Hệ thống tự gửi thông báo đến sinh viên, sinh viên chỉ cần bấm thông báo để xác nhận tham gia.</p>
                </div>
              </div>
            </div>
          </div>

        </div>

      </div>
    </div>
  );
};

export default TaoLopHoc;
