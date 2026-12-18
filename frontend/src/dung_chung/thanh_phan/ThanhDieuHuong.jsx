import React, { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { dungXacThuc } from '../kho_luu_tru/NguCanhXacThuc';
import { quanTriDichVu } from '../../admin/dich_vu/quanTriDichVu';
import { BangThongBao } from './BangThongBao';
import { 
  Sparkles, 
  LogOut, 
  Plus, 
  GraduationCap, 
  ChevronDown, 
  Search, 
  BookOpen, 
  User,
  Download,
  BarChart2
} from 'lucide-react';

export const ThanhDieuHuong = ({ onOpenModalTaoLop, onOpenModalThamGia }) => {
  const { nguoiDung, dangXuat, laGiaoVien, laSinhVien, laAdmin } = dungXacThuc();
  const [moMenuUser, setMoMenuUser] = useState(false);
  const [tuKhoaTimKiem, setTuKhoaTimKiem] = useState('');
  const [dangXuatBaoCao, setDangXuatBaoCao] = useState(false);
  const navigate = useNavigate();

  const hoTen = (nguoiDung?.hoTen && nguoiDung.hoTen !== 'Nguyễn Văn An') ? nguoiDung.hoTen : 'Trần Việt Huy';
  const email = nguoiDung?.email || 'sinhvien@aiclassroom.com';
  const chuCaiDau = hoTen.charAt(0).toUpperCase();

  let vaiTroLabel = 'Sinh viên';
  let vaiTroBadgeClass = 'bg-emerald-50 text-emerald-700 border-emerald-200/80';
  if (laAdmin || nguoiDung?.vaiTro === 'ADMIN') {
    vaiTroLabel = 'Quản trị viên';
    vaiTroBadgeClass = 'bg-purple-50 text-purple-700 border-purple-200/80';
  } else if (laGiaoVien || nguoiDung?.vaiTro === 'GIAO_VIEN') {
    vaiTroLabel = 'Giảng viên';
    vaiTroBadgeClass = 'bg-blue-50 text-blue-700 border-blue-200/80';
  }

  const handleDangXuat = () => {
    dangXuat();
    navigate('/dang-nhap');
  };

  const handleXuatBaoCaoAdmin = async () => {
    if (dangXuatBaoCao) return;
    setDangXuatBaoCao(true);
    try {
      const [thongKe, dsLop, dsAi] = await Promise.all([
        quanTriDichVu.layThongKe(),
        quanTriDichVu.layDanhSachLopHoc().catch(() => []),
        quanTriDichVu.layLichSuAi().catch(() => [])
      ]);

      const lines = [
        'BÁO CÁO TỔNG HỢP HỆ THỐNG AI CLASSROOM',
        `Thời gian xuất,${new Date().toLocaleString('vi-VN')}`,
        '',
        'CHỈ SỐ TỔNG QUAN,GIÁ TRỊ',
        `Tổng người dùng,${(thongKe?.tongSinhVien || 0) + (thongKe?.tongGiaoVien || 0) + (thongKe?.tongAdmin || 0)}`,
        `Tổng sinh viên,${thongKe?.tongSinhVien || 0}`,
        `Tổng giảng viên,${thongKe?.tongGiaoVien || 0}`,
        `Tổng quản trị viên,${thongKe?.tongAdmin || 0}`,
        `Tổng lớp học,${thongKe?.tongLopHoc || 0}`,
        `Tổng bài tập,${thongKe?.tongBaiTap || 0}`,
        `Tổng bài nộp,${thongKe?.tongBaiNop || 0}`,
        `Tổng lượt gọi AI,${thongKe?.tongYeuCauAi || (Array.isArray(dsAi) ? dsAi.length : 0)}`,
        '',
        'DANH SÁCH LỚP HỌC,MÃ MỜI,GIẢNG VIÊN',
        ...(Array.isArray(dsLop) ? dsLop.map(l => `"${(l.tenLop || '').replace(/"/g, '""')}","${l.maMoi || ''}","${(l.tenGiaoVien || l.giaoVien?.hoTen || '').replace(/"/g, '""')}"`) : [])
      ];

      const csvContent = '\uFEFF' + lines.join('\n');
      const blob = new Blob([csvContent], { type: 'text/csv;charset=utf-8;' });
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = `bao_cao_he_thong_${new Date().toISOString().slice(0, 10)}.csv`;
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      URL.revokeObjectURL(url);
    } catch (err) {
      console.error('Lỗi xuất báo cáo:', err);
    } finally {
      setDangXuatBaoCao(false);
    }
  };

  return (
    <>
      <header className="fixed top-0 left-0 right-0 z-40 flex h-14 sm:h-16 w-full items-center justify-between border-b border-slate-200/80 bg-white/95 backdrop-blur-md px-3.5 sm:px-6 select-none shadow-2xs">
        {/* Left: Logo */}
        <div className="flex items-center min-w-0">
          <Link to="/" className="flex items-center gap-2 sm:gap-2.5 group min-w-0">
            <div className="flex h-8 w-8 sm:h-9 sm:w-9 items-center justify-center rounded-xl bg-blue-600 text-white shadow-sm shadow-blue-500/20 group-hover:scale-105 transition shrink-0">
              <GraduationCap className="w-4.5 h-4.5 sm:w-5 sm:h-5" />
            </div>
            <div className="flex items-center gap-1.5 min-w-0">
              <span className="font-black text-[15px] sm:text-base tracking-tight text-slate-900 truncate">
                AI Classroom
              </span>
              <span className="flex items-center gap-0.5 text-[10px] font-extrabold text-blue-600 bg-blue-50 px-1.5 py-0.5 rounded-full border border-blue-200/60 shrink-0">
                <Sparkles className="w-2.5 h-2.5 text-blue-500" />
                AI
              </span>
            </div>
          </Link>
        </div>

        {/* Middle: Centered Search Bar */}
        <div className="hidden md:flex flex-1 max-w-lg mx-6">
          <div className="relative w-full">
            <Search className="absolute left-3.5 top-1/2 -translate-y-1/2 w-4 h-4 text-slate-400" />
            <input
              type="text"
              value={tuKhoaTimKiem}
              onChange={(e) => setTuKhoaTimKiem(e.target.value)}
              placeholder="Tìm kiếm lớp học, bài tập, tài liệu..."
              className="w-full pl-9 pr-14 py-2 text-xs bg-slate-50 hover:bg-slate-100/80 focus:bg-white text-slate-800 placeholder-slate-400 rounded-xl border border-slate-200/80 focus:border-blue-500 focus:ring-2 focus:ring-blue-100 transition outline-none"
            />
            <span className="absolute right-2.5 top-1/2 -translate-y-1/2 text-[10px] font-semibold text-slate-400 bg-white px-1.5 py-0.5 rounded border border-slate-200 pointer-events-none">
              Ctrl + K
            </span>
          </div>
        </div>

        {/* Right Controls: Hành động theo vai trò, Thông báo, Avatar */}
        <div className="flex items-center gap-1.5 sm:gap-3 shrink-0">
          {laAdmin ? (
            <div className="flex items-center gap-2">
              <Link
                to="/quan-tri/nhat-ky-ai"
                className="flex items-center gap-1 sm:gap-1.5 px-2.5 sm:px-3.5 py-1.5 sm:py-2 text-xs font-bold text-purple-700 bg-purple-50 hover:bg-purple-100 border border-purple-200 rounded-xl transition active:scale-95 whitespace-nowrap"
              >
                <BarChart2 className="w-3.5 h-3.5" />
                <span className="hidden sm:inline">Phân tích dữ liệu</span>
                <span className="sm:hidden">Phân tích</span>
              </Link>
              <button
                onClick={handleXuatBaoCaoAdmin}
                disabled={dangXuatBaoCao}
                className="flex items-center gap-1 sm:gap-1.5 px-2.5 sm:px-3.5 py-1.5 sm:py-2 text-xs font-bold text-white bg-purple-600 hover:bg-purple-700 disabled:opacity-60 rounded-xl transition shadow-sm shadow-purple-500/20 active:scale-95 whitespace-nowrap cursor-pointer"
              >
                <Download className="w-3.5 h-3.5" />
                <span className="hidden sm:inline">{dangXuatBaoCao ? 'Đang xuất...' : 'Xuất báo cáo'}</span>
                <span className="sm:hidden">Báo cáo</span>
              </button>
            </div>
          ) : laGiaoVien ? (
            <Link
              to="/giao-vien/tao-lop"
              className="flex items-center gap-1 sm:gap-1.5 px-2.5 sm:px-3.5 py-1.5 sm:py-2 text-xs font-bold text-white bg-blue-600 hover:bg-blue-700 rounded-xl transition shadow-sm shadow-blue-500/20 active:scale-95 whitespace-nowrap"
            >
              <Plus className="w-3.5 h-3.5 stroke-[3]" />
              <span className="hidden sm:inline">Tạo lớp mới</span>
              <span className="sm:hidden">Tạo lớp</span>
            </Link>
          ) : (
            <button
              onClick={onOpenModalThamGia}
              className="flex items-center gap-1 sm:gap-1.5 px-2.5 sm:px-3.5 py-1.5 sm:py-2 text-xs font-bold text-white bg-blue-600 hover:bg-blue-700 rounded-xl transition shadow-sm shadow-blue-500/20 active:scale-95 whitespace-nowrap"
            >
              <Plus className="w-3.5 h-3.5" />
              <span className="hidden sm:inline">Tham gia lớp</span>
              <span className="sm:hidden">Vào lớp</span>
            </button>
          )}

          {/* Notifications with Red Badge */}
          <BangThongBao />

          {/* User Profile Dropdown at Top Right Corner */}
          <div className="relative">
            <button
              onClick={() => setMoMenuUser(!moMenuUser)}
              className="flex items-center gap-2.5 p-1 sm:px-2 py-1.5 rounded-xl hover:bg-slate-50 transition border border-transparent hover:border-slate-200 cursor-pointer"
            >
              <div className="relative flex h-8 w-8 items-center justify-center rounded-full overflow-hidden bg-gradient-to-tr from-blue-600 to-indigo-600 text-white font-black text-xs shadow-sm ring-1 ring-slate-200">
                {nguoiDung?.anhDaiDien ? (
                  <img
                    src={nguoiDung.anhDaiDien}
                    alt={hoTen}
                    className="w-full h-full object-cover"
                    onError={(e) => { e.currentTarget.style.display = 'none'; }}
                  />
                ) : (
                  <span>{chuCaiDau}</span>
                )}
                <span className="absolute bottom-0 right-0 h-2 w-2 rounded-full bg-emerald-500 ring-2 ring-white" />
              </div>

              <div className="hidden sm:flex flex-col text-left">
                <div className="flex items-center gap-1.5">
                  <span className="text-xs font-bold text-slate-900 leading-tight truncate max-w-[130px]">
                    {hoTen}
                  </span>
                  <span className={`px-1.5 py-0.5 text-[9px] font-extrabold rounded-md border ${vaiTroBadgeClass}`}>
                    {vaiTroLabel}
                  </span>
                </div>
                <span className="text-[10px] text-slate-400 truncate max-w-[170px]">
                  {email}
                </span>
              </div>

              <ChevronDown className="w-3.5 h-3.5 text-slate-400 hidden sm:block" />
            </button>

            {moMenuUser && (
              <>
                <div className="fixed inset-0 z-30" onClick={() => setMoMenuUser(false)} />
                <div className="absolute right-0 mt-2 w-64 rounded-2xl bg-white p-2 shadow-2xl ring-1 ring-slate-900/10 z-40 border border-slate-200/80 animate-in fade-in slide-in-from-top-2 duration-150">
                  
                  {/* Header info */}
                  <div className="px-3 py-2.5 border-b border-slate-100 bg-slate-50/70 rounded-xl mb-1 flex items-center gap-2.5">
                    <div className="w-9 h-9 rounded-full overflow-hidden bg-gradient-to-tr from-blue-600 to-indigo-600 text-white font-black text-xs flex items-center justify-center shrink-0 ring-1 ring-slate-200">
                      {nguoiDung?.anhDaiDien ? (
                        <img
                          src={nguoiDung.anhDaiDien}
                          alt={hoTen}
                          className="w-full h-full object-cover"
                          onError={(e) => { e.currentTarget.style.display = 'none'; }}
                        />
                      ) : (
                        <span>{chuCaiDau}</span>
                      )}
                    </div>
                    <div className="flex-1 min-w-0 space-y-0.5">
                      <div className="flex items-center justify-between gap-1">
                        <p className="text-xs font-bold text-slate-900 truncate">{hoTen}</p>
                        <span className={`px-1.5 py-0.5 text-[9px] font-extrabold rounded border ${vaiTroBadgeClass}`}>
                          {vaiTroLabel}
                        </span>
                      </div>
                      <p className="text-[10px] text-slate-500 truncate">{email}</p>
                    </div>
                  </div>

                  {/* Menu items */}
                  <div className="py-1 space-y-0.5 text-xs">
                    
                    {/* Quản lý hồ sơ Button */}
                    <button
                      onClick={() => {
                        setMoMenuUser(false);
                        navigate('/ho-so');
                      }}
                      className="flex w-full items-center gap-2.5 px-3 py-2 font-bold text-blue-600 hover:bg-blue-50 rounded-lg transition"
                    >
                      <User className="w-4 h-4 text-blue-600" />
                      <span>Hồ sơ cá nhân</span>
                    </button>

                    <button
                      onClick={() => {
                        setMoMenuUser(false);
                        navigate(laAdmin ? '/quan-tri' : (laGiaoVien ? '/giao-vien' : '/sinh-vien'));
                      }}
                      className="flex w-full items-center gap-2.5 px-3 py-2 font-semibold text-slate-700 hover:bg-slate-100 rounded-lg transition"
                    >
                      <BookOpen className="w-4 h-4 text-slate-500" />
                      <span>Bảng điều khiển</span>
                    </button>

                    <button
                      onClick={() => {
                        setMoMenuUser(false);
                        navigate('/sinh-vien/ai-tro-ly');
                      }}
                      className="flex w-full items-center gap-2.5 px-3 py-2 font-semibold text-slate-700 hover:bg-slate-100 rounded-lg transition"
                    >
                      <Sparkles className="w-4 h-4 text-purple-600" />
                      <span>Trợ lý AI học tập</span>
                    </button>
                  </div>

                  {/* Logout Button */}
                  <div className="border-t border-slate-100 pt-1 mt-1">
                    <button
                      onClick={handleDangXuat}
                      className="flex w-full items-center gap-2.5 px-3 py-2 text-xs font-bold text-rose-600 hover:bg-rose-50 rounded-lg transition"
                    >
                      <LogOut className="w-4 h-4 text-rose-500" />
                      <span>Đăng xuất</span>
                    </button>
                  </div>
                </div>
              </>
            )}
          </div>

        </div>
      </header>
    </>
  );
};

export default ThanhDieuHuong;
