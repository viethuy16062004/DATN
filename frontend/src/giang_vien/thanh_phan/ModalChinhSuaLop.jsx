import React, { useState, useEffect } from 'react';
import { 
  X, 
  Check, 
  Sparkles, 
  Save, 
  BookOpen, 
  Palette, 
  Layers,
  AlertCircle,
  KeyRound,
  Lock,
  MailCheck
} from 'lucide-react';
import { lopHocDichVu } from '../../dung_chung/dich_vu/lopHocDichVu';

export const BANG_MAU_LOP_HOC = [
  { 
    id: 'from-blue-600 via-blue-700 to-indigo-800', 
    ten: 'Xanh Công Nghệ', 
    bg: 'bg-gradient-to-r from-blue-600 via-blue-700 to-indigo-800'
  },
  { 
    id: 'from-emerald-600 via-teal-700 to-cyan-800', 
    ten: 'Xanh Ngọc Thuật Toán', 
    bg: 'bg-gradient-to-r from-emerald-600 via-teal-700 to-cyan-800'
  },
  { 
    id: 'from-violet-600 via-purple-700 to-indigo-900', 
    ten: 'Tím Trí Tuệ AI', 
    bg: 'bg-gradient-to-r from-violet-600 via-purple-700 to-indigo-900'
  },
  { 
    id: 'from-amber-500 via-orange-600 to-rose-700', 
    ten: 'Cam Sáng Tạo', 
    bg: 'bg-gradient-to-r from-amber-500 via-orange-600 to-rose-700'
  },
  { 
    id: 'from-rose-600 via-pink-600 to-purple-700', 
    ten: 'Hồng Đồ Họa', 
    bg: 'bg-gradient-to-r from-rose-600 via-pink-600 to-purple-700'
  },
  { 
    id: 'from-slate-800 via-slate-900 to-zinc-950', 
    ten: 'Đen Hệ Thống', 
    bg: 'bg-gradient-to-r from-slate-800 via-slate-900 to-zinc-950'
  }
];

export const ModalChinhSuaLop = ({ mo, onDong, lop, onCapNhatThanhCong }) => {
  const [tenLop, setTenLop] = useState('');
  const [moTa, setMoTa] = useState('');
  const [anhBia, setAnhBia] = useState(BANG_MAU_LOP_HOC[0].id);
  const [choPhepMaLop, setChoPhepMaLop] = useState(true);
  const [dangLuu, setDangLuu] = useState(false);
  const [loi, setLoi] = useState('');

  useEffect(() => {
    if (lop) {
      setTenLop(lop.tenLop || '');
      setMoTa(lop.moTa || '');
      setAnhBia(lop.anhBia || BANG_MAU_LOP_HOC[0].id);
      setChoPhepMaLop(lop.choPhepMaLop !== false);
      setLoi('');
    }
  }, [lop, mo]);

  if (!mo || !lop) return null;

  const handleSubmit = async (e) => {
    e.preventDefault();
    if (!tenLop.trim()) {
      setLoi('Vui lòng nhập tên lớp học');
      return;
    }

    setDangLuu(true);
    setLoi('');

    try {
      const res = await lopHocDichVu.capNhat(lop.id, {
        tenLop: tenLop.trim(),
        moTa: moTa.trim(),
        anhBia: anhBia,
        choPhepMaLop: choPhepMaLop
      });
      if (onCapNhatThanhCong) {
        onCapNhatThanhCong(res);
      }
      onDong();
    } catch (err) {
      setLoi(err.response?.data?.thongDiep || 'Không thể cập nhật thông tin lớp học');
    } finally {
      setDangLuu(false);
    }
  };

  const mauChon = BANG_MAU_LOP_HOC.find(m => m.id === anhBia) || BANG_MAU_LOP_HOC[0];

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-900/60 backdrop-blur-xs animate-in fade-in duration-150">
      <div className="w-full max-w-xl max-h-[90vh] overflow-y-auto bg-white rounded-3xl shadow-2xl border border-slate-200 animate-in zoom-in-95 duration-150">
        {/* Header */}
        <div className="sticky top-0 z-10 flex items-center justify-between px-6 py-4 border-b border-slate-100 bg-white/95 backdrop-blur-xs">
          <div className="flex items-center gap-2.5">
            <div className="w-8 h-8 rounded-xl bg-blue-100 text-blue-600 flex items-center justify-center">
              <BookOpen className="w-4 h-4" />
            </div>
            <div>
              <h3 className="text-base font-black text-slate-800">Chỉnh Sửa Lớp Học</h3>
              <p className="text-xs text-slate-500 font-medium">Mã lớp: <strong className="text-blue-600 font-mono">{lop.maLop}</strong></p>
            </div>
          </div>
          <button
            onClick={onDong}
            className="w-8 h-8 rounded-xl text-slate-400 hover:text-slate-600 hover:bg-slate-200/60 flex items-center justify-center transition"
          >
            <X className="w-4 h-4" />
          </button>
        </div>

        {/* Form */}
        <form onSubmit={handleSubmit} className="p-6 space-y-5">
          {loi && (
            <div className="p-3.5 rounded-2xl bg-rose-50 border border-rose-200 text-xs font-bold text-rose-700 flex items-center gap-2">
              <AlertCircle className="w-4 h-4 shrink-0" />
              <span>{loi}</span>
            </div>
          )}

          {/* Class Name */}
          <div className="space-y-1.5">
            <label className="block text-xs font-bold text-slate-700">
              Tên lớp học / Học phần <span className="text-rose-500">*</span>
            </label>
            <input
              type="text"
              required
              value={tenLop}
              onChange={(e) => setTenLop(e.target.value)}
              placeholder="VD: Lập trình Web Fullstack React & Spring Boot"
              className="w-full px-4 py-2.5 text-xs font-bold bg-slate-50 border border-slate-200 rounded-xl focus:bg-white focus:border-blue-600 outline-none transition"
            />
          </div>

          {/* Enrollment Mode: Tự do qua mã VS Giới hạn bởi Email */}
          <div className="space-y-2">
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
                  <p className="text-[11px] text-slate-500 leading-snug">Chỉ sinh viên được giảng viên add Email mới được vào lớp.</p>
                </div>
              </button>
            </div>
          </div>

          {/* Description */}
          <div className="space-y-1.5">
            <label className="block text-xs font-bold text-slate-700">
              Mô tả học phần
            </label>
            <textarea
              rows="3"
              value={moTa}
              onChange={(e) => setMoTa(e.target.value)}
              placeholder="Nhập thông tin giới thiệu, đề cương môn học..."
              className="w-full px-4 py-2.5 text-xs font-medium bg-slate-50 border border-slate-200 rounded-xl focus:bg-white focus:border-blue-600 outline-none transition resize-none leading-relaxed"
            />
          </div>

          {/* Theme Color */}
          <div className="space-y-2">
            <label className="block text-xs font-bold text-slate-700">
              Chủ đề màu sắc ảnh bìa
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

          {/* Preview Box */}
          <div className="space-y-1.5 pt-1">
            <span className="text-[11px] font-bold text-slate-400 uppercase tracking-wider">Xem trước thẻ hiển thị:</span>
            <div className={`p-4 rounded-2xl text-white ${mauChon.bg} shadow-sm space-y-1.5`}>
              <div className="flex items-center justify-between">
                <span className="text-[10px] font-black uppercase tracking-wider px-2 py-0.5 rounded-md bg-white/20 backdrop-blur-xs">
                  Mã: {lop.maLop}
                </span>
                <span className={`text-[10px] font-bold px-2 py-0.5 rounded-md ${choPhepMaLop ? 'bg-emerald-500/30 text-emerald-100' : 'bg-amber-400 text-amber-950 font-black'}`}>
                  {choPhepMaLop ? 'Tự do qua mã' : 'Chỉ giới hạn Email'}
                </span>
              </div>
              <h4 className="text-sm font-black truncate">{tenLop || 'Tên lớp học'}</h4>
              <p className="text-[11px] text-white/80 line-clamp-1">{moTa || 'Mô tả lớp học...'}</p>
            </div>
          </div>

          {/* Actions */}
          <div className="flex items-center justify-end gap-2.5 pt-3 border-t border-slate-100">
            <button
              type="button"
              onClick={onDong}
              className="px-4 py-2.5 rounded-xl text-xs font-bold text-slate-600 hover:bg-slate-100 transition"
            >
              Hủy bỏ
            </button>
            <button
              type="submit"
              disabled={dangLuu}
              className="inline-flex items-center gap-1.5 px-6 py-2.5 rounded-xl bg-blue-600 hover:bg-blue-700 text-white text-xs font-black shadow-md shadow-blue-600/20 transition active:scale-95 disabled:opacity-50"
            >
              <Save className="w-4 h-4" />
              <span>{dangLuu ? 'Đang lưu...' : 'Lưu Thay Đổi'}</span>
            </button>
          </div>
        </form>
      </div>
    </div>
  );
};
export default ModalChinhSuaLop;
