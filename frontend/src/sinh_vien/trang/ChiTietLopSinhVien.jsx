import React, { useState, useEffect } from 'react';
import { useParams, Link, useNavigate } from 'react-router-dom';
import { lopHocDichVu } from '../../dung_chung/dich_vu/lopHocDichVu';
import { baiTapDichVu } from '../../giang_vien/dich_vu/baiTapDichVu';
import { TheBaiTap } from '../../dung_chung/thanh_phan/TheBaiTap';
import { ModalXacNhanRoiLop } from '../thanh_phan/ModalXacNhanRoiLop';
import { layDanhXungGiaoVien } from '../../dung_chung/tien_ich/danhXung';
import { 
  BookOpen, 
  Users, 
  FileText, 
  ArrowLeft, 
  Copy, 
  Check, 
  KeyRound, 
  GraduationCap, 
  ChevronRight,
  Sparkles,
  LogOut
} from 'lucide-react';

export const ChiTietLopSinhVien = () => {
  const { id } = useParams();
  const navigate = useNavigate();
  const [lop, setLop] = useState(null);
  const [danhSachBaiTap, setDanhSachBaiTap] = useState([]);
  const [thanhVien, setThanhVien] = useState([]);
  const [tabHienTai, setTabHienTai] = useState('bai-tap');
  const [dangTai, setDangTai] = useState(true);
  const [daCopy, setDaCopy] = useState(false);
  const [moModalRoiLop, setMoModalRoiLop] = useState(false);

  useEffect(() => {
    const taiDuLieu = async () => {
      try {
        const [l, dsBt, tv] = await Promise.all([
          lopHocDichVu.layChiTiet(id),
          baiTapDichVu.layDanhSach(id),
          lopHocDichVu.layThanhVien(id),
        ]);
        setLop(l);
        setDanhSachBaiTap(dsBt || []);
        setThanhVien(tv || []);
      } catch (err) {
        console.error('Lỗi tải chi tiết lớp học:', err);
      } finally {
        setDangTai(false);
      }
    };

    taiDuLieu();
  }, [id]);

  const handleCopyMa = () => {
    if (lop?.maLop) {
      navigator.clipboard.writeText(lop.maLop);
      setDaCopy(true);
      setTimeout(() => setDaCopy(false), 2000);
    }
  };

  if (dangTai) {
    return (
      <div className="flex h-96 items-center justify-center">
        <div className="h-8 w-8 animate-spin rounded-full border-4 border-blue-600 border-t-transparent" />
      </div>
    );
  }

  if (!lop) {
    return (
      <div className="p-12 text-center text-slate-500 bg-white rounded-3xl border border-slate-200">
        <h3 className="text-base font-bold text-slate-800 mb-2">Không tìm thấy thông tin lớp học</h3>
        <Link to="/sinh-vien" className="text-xs font-bold text-blue-600 hover:underline">
          ← Quay lại Bảng điều khiển
        </Link>
      </div>
    );
  }

  const danhXungGv = layDanhXungGiaoVien(lop.giaoVien);

  return (
    <div className="max-w-7xl mx-auto space-y-6 pb-12 font-sans">
      {/* 1. TOP BREADCRUMB */}
      <div className="flex items-center justify-between gap-4 flex-wrap">
        <Link
          to="/sinh-vien"
          className="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-xl bg-white hover:bg-slate-50 text-slate-600 hover:text-blue-600 text-xs font-bold border border-slate-200/80 shadow-2xs transition"
        >
          <ArrowLeft className="w-3.5 h-3.5" />
          <span>Quay lại Bảng điều khiển</span>
        </Link>

        <div className="flex items-center gap-2 text-xs font-semibold text-slate-400">
          <span>Không gian học tập</span>
          <ChevronRight className="w-3.5 h-3.5" />
          <span className="text-slate-700 font-bold">#{lop.id}</span>
          <span className="text-slate-300">•</span>
          <span className="px-2 py-0.5 rounded-md bg-blue-50 text-blue-700 font-mono text-[11px] font-bold">
            {lop.maLop}
          </span>
        </div>
      </div>

      {/* 2. CLASSROOM HERO CARD - PRISTINE CLEAN WHITE THEME */}
      <div className="relative overflow-hidden rounded-3xl bg-white border border-slate-200/90 shadow-sm">
        {/* Decorative accent top bar */}
        <div className="h-2 w-full bg-gradient-to-r from-blue-600 via-indigo-600 to-sky-500" />
        
        {/* Ambient glow */}
        <div className="absolute top-0 right-0 w-80 h-80 bg-gradient-to-br from-blue-50/70 via-indigo-50/40 to-transparent rounded-full blur-3xl pointer-events-none" />

        <div className="relative z-10 p-6 sm:p-8 space-y-5">
          {/* Top badges & Actions */}
          <div className="flex items-center justify-between gap-3 flex-wrap">
            <div className="flex items-center gap-2 flex-wrap">
              <span className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-emerald-50 text-emerald-800 border border-emerald-200/80 text-xs font-bold">
                <KeyRound className="w-3.5 h-3.5 text-emerald-600" />
                <span>Lớp học trực tuyến</span>
              </span>

              <button
                onClick={handleCopyMa}
                className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full bg-blue-50 hover:bg-blue-100/80 text-blue-700 border border-blue-200/80 text-xs font-bold transition active:scale-95"
                title="Sao chép mã lớp học"
              >
                {daCopy ? <Check className="w-3.5 h-3.5 text-blue-600" /> : <Copy className="w-3.5 h-3.5 text-blue-600" />}
                <span>Mã lớp: <strong>{lop.maLop}</strong></span>
                {daCopy && <span className="text-[10px] text-blue-800 font-extrabold">(Đã chép)</span>}
              </button>
            </div>

            <button
              onClick={() => setMoModalRoiLop(true)}
              className="inline-flex items-center gap-1.5 px-3.5 py-1.5 rounded-xl bg-white hover:bg-rose-50 text-slate-500 hover:text-rose-600 border border-slate-200 hover:border-rose-200 text-xs font-bold transition active:scale-95"
              title="Rời khỏi lớp học này"
            >
              <LogOut className="w-3.5 h-3.5" />
              <span>Rời lớp học</span>
            </button>
          </div>

          {/* Title & Description */}
          <div className="space-y-2">
            <h1 className="text-2xl sm:text-3xl font-black text-slate-900 tracking-tight leading-snug">
              {lop.tenLop}
            </h1>
            <p className="text-xs sm:text-sm text-slate-600 max-w-3xl leading-relaxed">
              {lop.moTa || 'Lớp học trực tuyến tương tác cao tích hợp trợ lý AI học tập 24/7.'}
            </p>
          </div>

          {/* Quick stats footer */}
          <div className="grid grid-cols-1 sm:grid-cols-3 gap-3 pt-4 border-t border-slate-100">
            <div className="flex items-center gap-3 p-3 rounded-2xl bg-slate-50/80 border border-slate-100">
              <div className="w-10 h-10 rounded-xl bg-blue-100/80 text-blue-700 flex items-center justify-center shrink-0">
                <Users className="w-5 h-5" />
              </div>
              <div>
                <span className="text-[10px] font-bold text-slate-400 uppercase tracking-wider">Thành viên lớp</span>
                <p className="text-base font-black text-slate-900">{thanhVien.length} sinh viên</p>
              </div>
            </div>

            <div className="flex items-center gap-3 p-3 rounded-2xl bg-slate-50/80 border border-slate-100">
              <div className="w-10 h-10 rounded-xl bg-indigo-100/80 text-indigo-700 flex items-center justify-center shrink-0">
                <FileText className="w-5 h-5" />
              </div>
              <div>
                <span className="text-[10px] font-bold text-slate-400 uppercase tracking-wider">Bài tập cần làm</span>
                <p className="text-base font-black text-slate-900">{danhSachBaiTap.length} bài tập</p>
              </div>
            </div>

            <div className="flex items-center gap-3 p-3 rounded-2xl bg-slate-50/80 border border-slate-100">
              <div className="w-10 h-10 rounded-xl bg-emerald-100/80 text-emerald-700 flex items-center justify-center shrink-0">
                <GraduationCap className="w-5 h-5" />
              </div>
              <div className="min-w-0">
                <span className="text-[10px] font-bold text-slate-400 uppercase tracking-wider">Giảng viên hướng dẫn</span>
                <p className="text-base font-black text-slate-900 truncate">
                  {danhXungGv} {lop.giaoVien?.hoTen || 'Giảng viên'}
                </p>
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* 3. TAB NAVIGATION */}
      <div className="flex items-center gap-2 border-b border-slate-200 pb-3">
        <button
          onClick={() => setTabHienTai('bai-tap')}
          className={`px-4 py-2 rounded-xl text-xs sm:text-sm font-bold transition flex items-center gap-2 ${
            tabHienTai === 'bai-tap'
              ? 'bg-blue-600 text-white shadow-md shadow-blue-600/20'
              : 'text-slate-600 hover:bg-slate-100'
          }`}
        >
          <FileText className="w-4 h-4" />
          <span>Danh sách bài tập ({danhSachBaiTap.length})</span>
        </button>

        <button
          onClick={() => setTabHienTai('thanh-vien')}
          className={`px-4 py-2 rounded-xl text-xs sm:text-sm font-bold transition flex items-center gap-2 ${
            tabHienTai === 'thanh-vien'
              ? 'bg-blue-600 text-white shadow-md shadow-blue-600/20'
              : 'text-slate-600 hover:bg-slate-100'
          }`}
        >
          <Users className="w-4 h-4" />
          <span>Bạn cùng lớp ({thanhVien.length})</span>
        </button>
      </div>

      {/* 4. TAB CONTENT */}
      {tabHienTai === 'bai-tap' ? (
        <div className="space-y-3">
          {danhSachBaiTap.length === 0 ? (
            <div className="p-12 rounded-3xl bg-white border-2 border-dashed border-slate-200 text-center space-y-2">
              <div className="w-12 h-12 rounded-2xl bg-blue-50 text-blue-600 flex items-center justify-center mx-auto">
                <FileText className="w-6 h-6" />
              </div>
              <h4 className="text-sm font-bold text-slate-800">Chưa có bài tập nào</h4>
              <p className="text-xs text-slate-400">Giảng viên chưa đăng bài tập trong lớp học này.</p>
            </div>
          ) : (
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              {danhSachBaiTap.map((bt) => (
                <TheBaiTap key={bt.id} baiTap={bt} />
              ))}
            </div>
          )}
        </div>
      ) : (
        <div className="rounded-3xl bg-white border border-slate-200/80 shadow-xs overflow-hidden">
          <div className="p-5 border-b border-slate-100 flex items-center justify-between">
            <h3 className="text-xs font-bold text-slate-400 uppercase tracking-wider">
              Danh sách thành viên ({thanhVien.length})
            </h3>
          </div>

          <div className="divide-y divide-slate-100">
            {/* Teacher row */}
            <div className="p-4 flex items-center justify-between gap-3 bg-blue-50/30">
              <div className="flex items-center gap-3">
                <div className="w-9 h-9 rounded-full bg-blue-600 text-white flex items-center justify-center text-xs font-bold">
                  {lop.giaoVien?.hoTen?.charAt(0) || 'G'}
                </div>
                <div>
                  <div className="flex items-center gap-2">
                    <h4 className="font-bold text-slate-900 text-sm">{danhXungGv} {lop.giaoVien?.hoTen}</h4>
                    <span className="px-2 py-0.5 rounded-md bg-blue-100 text-blue-800 text-[10px] font-black uppercase">
                      Giảng viên
                    </span>
                  </div>
                  <p className="text-[11px] text-slate-400">{lop.giaoVien?.email}</p>
                </div>
              </div>
            </div>

            {/* Students rows */}
            {thanhVien.map((tv, idx) => (
              <div key={tv.id || idx} className="p-4 flex items-center justify-between gap-3 hover:bg-slate-50 transition">
                <div className="flex items-center gap-3">
                  <div className="w-9 h-9 rounded-full bg-slate-100 text-slate-700 flex items-center justify-center text-xs font-bold">
                    {tv.sinhVien?.hoTen?.charAt(0) || 'S'}
                  </div>
                  <div>
                    <h4 className="font-bold text-slate-800 text-sm">{tv.sinhVien?.hoTen}</h4>
                    <p className="text-[11px] text-slate-400">{tv.sinhVien?.email}</p>
                  </div>
                </div>

                <span className="text-[11px] text-slate-400 hidden sm:inline">
                  Tham gia: {new Date(tv.ngayThamGia).toLocaleDateString('vi-VN')}
                </span>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Modal Xac Nhan Roi Lop */}
      <ModalXacNhanRoiLop
        mo={moModalRoiLop}
        onDong={() => setMoModalRoiLop(false)}
        lop={lop}
        onThanhCong={() => {
          navigate('/sinh-vien');
        }}
      />
    </div>
  );
};

export default ChiTietLopSinhVien;
