import React, { useState, useEffect, useRef } from 'react';
import { useNavigate, Link } from 'react-router-dom';
import { dungXacThuc } from '../kho_luu_tru/NguCanhXacThuc';
import { xacThucDichVu } from '../dich_vu/xacThucDichVu';
import { tepTinDichVu } from '../dich_vu/tepTinDichVu';
import { 
  User, 
  Mail, 
  Phone, 
  Shield, 
  Save, 
  CheckCircle, 
  AlertCircle,
  KeyRound,
  Eye,
  EyeOff,
  ArrowLeft,
  Sparkles,
  ShieldCheck,
  Check,
  Camera,
  Upload,
  Trash2,
  Loader2,
  Image as ImageIcon,
  Link as LinkIcon
} from 'lucide-react';

const AVATAR_MAU = [
  { id: 'av1', url: 'https://api.dicebear.com/7.x/notionists/svg?seed=Teacher1', nhan: 'Giảng viên' },
  { id: 'av2', url: 'https://api.dicebear.com/7.x/notionists/svg?seed=Student1', nhan: 'Sinh viên A' },
  { id: 'av3', url: 'https://api.dicebear.com/7.x/notionists/svg?seed=Huy', nhan: 'Sinh viên B' },
  { id: 'av4', url: 'https://api.dicebear.com/7.x/avataaars/svg?seed=Felix', nhan: 'Công nghệ' },
  { id: 'av5', url: 'https://api.dicebear.com/7.x/avataaars/svg?seed=Aneka', nhan: 'Năng động' },
  { id: 'av6', url: 'https://api.dicebear.com/7.x/bottts/svg?seed=SmartAI', nhan: 'Trí tuệ AI' }
];

export const HoSoCaNhan = () => {
  const { nguoiDung, capNhatThongTin, laAdmin, laGiaoVien } = dungXacThuc();
  const navigate = useNavigate();

  const [hoTen, setHoTen] = useState('');
  const [soDienThoai, setSoDienThoai] = useState('');
  const [gioiTinh, setGioiTinh] = useState('NAM'); // 'NAM', 'NU', 'KHAC'
  const [anhDaiDien, setAnhDaiDien] = useState('');
  const [matKhauMoi, setMatKhauMoi] = useState('');
  const [hienMatKhau, setHienMatKhau] = useState(false);

  const [dangTaiAnh, setDangTaiAnh] = useState(false);
  const [dangLuu, setDangLuu] = useState(false);
  const [thongBao, setThongBao] = useState({ loai: '', thongDiep: '' });
  const [hienNhapUrl, setHienNhapUrl] = useState(false);

  const fileInputRef = useRef(null);

  useEffect(() => {
    if (nguoiDung) {
      setHoTen(nguoiDung.hoTen || '');
      setSoDienThoai(nguoiDung.soDienThoai || '');
      setGioiTinh(nguoiDung.gioiTinh || 'NAM');
      setAnhDaiDien(nguoiDung.anhDaiDien || '');
      setMatKhauMoi('');
    }
  }, [nguoiDung]);

  const layTenVaiTro = () => {
    if (laAdmin) return 'Quản Trị Viên';
    if (laGiaoVien) return 'Giảng Viên';
    return 'Sinh Viên';
  };

  const layTrangChuVaiTro = () => {
    if (laAdmin) return '/quan-tri';
    if (laGiaoVien) return '/giao-vien';
    return '/sinh-vien';
  };

  const handleChonTepAvatar = async (e) => {
    const file = e.target.files?.[0];
    if (!file) return;

    if (!file.type.startsWith('image/')) {
      setThongBao({ loai: 'loi', thongDiep: 'Vui lòng chọn tệp định dạng hình ảnh (PNG, JPG, JPEG, WEBP, GIF)' });
      return;
    }

    if (file.size > 5 * 1024 * 1024) {
      setThongBao({ loai: 'loi', thongDiep: 'Dung lượng ảnh tối đa là 5MB. Vui lòng chọn ảnh nhỏ hơn!' });
      return;
    }

    try {
      setDangTaiAnh(true);
      setThongBao({ loai: '', thongDiep: '' });
      const res = await tepTinDichVu.taiLen(file);
      if (res && res.url) {
        setAnhDaiDien(res.url);
        setThongBao({
          loai: 'thanh-cong',
          thongDiep: 'Đã tải ảnh lên thành công! Nhấn "Lưu Thay Đổi" ở cuối trang để hoàn tất.'
        });
      }
    } catch (err) {
      console.error('Loi tai anh len:', err);
      setThongBao({
        loai: 'loi',
        thongDiep: err.response?.data?.thongDiep || 'Không thể tải ảnh lên máy chủ, vui lòng thử lại!'
      });
    } finally {
      setDangTaiAnh(false);
      if (e.target) e.target.value = '';
    }
  };

  const handleXoaAvatar = () => {
    setAnhDaiDien('');
    setThongBao({
      loai: 'thanh-cong',
      thongDiep: 'Đã bỏ ảnh đại diện về mặc định. Nhấn "Lưu Thay Đổi" để áp dụng.'
    });
  };

  const handleChonAvatarMau = (url) => {
    setAnhDaiDien(url);
    setThongBao({
      loai: 'thanh-cong',
      thongDiep: 'Đã chọn ảnh đại diện mẫu! Nhấn "Lưu Thay Đổi" để áp dụng.'
    });
  };

  const handleLuu = async (e) => {
    e.preventDefault();
    if (!hoTen.trim()) {
      setThongBao({ loai: 'loi', thongDiep: 'Vui lòng nhập họ và tên của bạn' });
      return;
    }

    setDangLuu(true);
    setThongBao({ loai: '', thongDiep: '' });

    try {
      const payload = {
        hoTen: hoTen.trim(),
        soDienThoai: soDienThoai.trim(),
        gioiTinh: gioiTinh,
        anhDaiDien: anhDaiDien ? anhDaiDien.trim() : ''
      };
      if (matKhauMoi.trim()) {
        payload.matKhauMoi = matKhauMoi.trim();
      }

      const res = await xacThucDichVu.capNhatThongTinCaNhan(payload);
      localStorage.setItem('nguoiDung_gioiTinh', gioiTinh);
      capNhatThongTin({ ...(res || {}), ...payload, gioiTinh });
      setThongBao({ loai: 'thanh-cong', thongDiep: 'Cập nhật thông tin hồ sơ và ảnh đại diện thành công!' });
      setMatKhauMoi('');
    } catch (err) {
      setThongBao({ 
        loai: 'loi', 
        thongDiep: err.response?.data?.thongDiep || 'Không thể cập nhật hồ sơ, vui lòng thử lại!' 
      });
    } finally {
      setDangLuu(false);
    }
  };

  const chuCaiDau = (hoTen || nguoiDung?.hoTen || 'U').charAt(0).toUpperCase();

  return (
    <div className="max-w-4xl mx-auto space-y-6 pb-16">
      {/* Hidden File Input */}
      <input
        ref={fileInputRef}
        type="file"
        accept="image/png,image/jpeg,image/jpg,image/webp,image/gif"
        className="hidden"
        onChange={handleChonTepAvatar}
      />

      {/* Top Breadcrumb */}
      <div className="flex items-center justify-between">
        <Link
          to={layTrangChuVaiTro()}
          className="inline-flex items-center gap-1.5 text-xs font-bold text-slate-500 hover:text-blue-600 transition"
        >
          <ArrowLeft className="w-4 h-4" />
          <span>Quay lại trang chủ</span>
        </Link>
        <span className="text-xs font-semibold text-slate-400">
          ID Tài khoản: #{nguoiDung?.id || '---'}
        </span>
      </div>

      {/* Profile Hero Header Card */}
      <div className="rounded-3xl bg-white border border-slate-200/80 p-6 sm:p-8 shadow-xs">
        <div className="flex flex-col sm:flex-row items-center sm:items-start gap-6 text-center sm:text-left">
          
          {/* Avatar with Camera Button */}
          <div className="relative group shrink-0">
            <div className="w-24 h-24 sm:w-28 sm:h-28 rounded-3xl overflow-hidden bg-gradient-to-tr from-blue-600 to-indigo-600 text-white font-black text-3xl sm:text-4xl flex items-center justify-center shadow-lg shadow-blue-500/20 ring-4 ring-slate-100 transition duration-200">
              {dangTaiAnh ? (
                <div className="flex flex-col items-center justify-center gap-1 text-white">
                  <Loader2 className="w-7 h-7 animate-spin" />
                  <span className="text-[10px] font-bold">Đang tải...</span>
                </div>
              ) : anhDaiDien ? (
                <img
                  src={anhDaiDien}
                  alt={hoTen}
                  className="w-full h-full object-cover"
                  onError={(e) => {
                    // Fallback ve chu cai dau neu link loi
                    e.currentTarget.style.display = 'none';
                  }}
                />
              ) : (
                <span>{chuCaiDau}</span>
              )}
            </div>

            {/* Quick Upload Button on Avatar */}
            <button
              type="button"
              onClick={() => fileInputRef.current?.click()}
              disabled={dangTaiAnh}
              title="Nhấn để đổi ảnh đại diện từ thiết bị"
              className="absolute -bottom-2 -right-2 p-2.5 rounded-2xl bg-blue-600 hover:bg-blue-700 active:scale-95 text-white shadow-md shadow-blue-600/30 ring-3 ring-white transition flex items-center justify-center cursor-pointer disabled:opacity-50"
            >
              <Camera className="w-4 h-4" />
            </button>

            <span className="absolute -top-1 -right-1 w-4 h-4 rounded-full bg-emerald-500 ring-2 ring-white" title="Trực tuyến" />
          </div>

          {/* Info & Avatar Actions */}
          <div className="space-y-2 flex-1 min-w-0">
            <div className="flex flex-wrap items-center justify-center sm:justify-start gap-2">
              <h1 className="text-2xl font-black text-slate-900 tracking-tight">
                {hoTen || nguoiDung?.hoTen || 'Hồ Sơ Người Dùng'}
              </h1>
              <span className="px-3 py-0.5 rounded-full text-xs font-extrabold bg-blue-100 text-blue-700">
                {layTenVaiTro()}
              </span>
            </div>
            <p className="text-xs sm:text-sm text-slate-500 font-medium">
              {nguoiDung?.email}
            </p>

            {/* Buttons: Thay anh / Xoa anh */}
            <div className="flex flex-wrap items-center justify-center sm:justify-start gap-2 pt-1">
              <button
                type="button"
                onClick={() => fileInputRef.current?.click()}
                disabled={dangTaiAnh}
                className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-blue-50 hover:bg-blue-100 text-blue-700 text-xs font-bold transition active:scale-95 cursor-pointer disabled:opacity-50"
              >
                {dangTaiAnh ? <Loader2 className="w-3.5 h-3.5 animate-spin" /> : <Upload className="w-3.5 h-3.5" />}
                <span>{dangTaiAnh ? 'Đang tải lên...' : 'Tải ảnh mới'}</span>
              </button>

              {anhDaiDien && (
                <button
                  type="button"
                  onClick={handleXoaAvatar}
                  className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-slate-100 hover:bg-rose-50 text-slate-600 hover:text-rose-600 text-xs font-bold transition active:scale-95 cursor-pointer"
                >
                  <Trash2 className="w-3.5 h-3.5" />
                  <span>Xóa ảnh</span>
                </button>
              )}
            </div>

            <div className="flex flex-wrap items-center justify-center sm:justify-start gap-3 pt-2 text-xs text-slate-400">
              <span className="flex items-center gap-1">
                <ShieldCheck className="w-3.5 h-3.5 text-emerald-600" />
                <span>Tài khoản đã xác thực</span>
              </span>
              <span>•</span>
              <span className="flex items-center gap-1">
                <Sparkles className="w-3.5 h-3.5 text-indigo-500" />
                <span>AI Classroom Member</span>
              </span>
            </div>
          </div>
        </div>
      </div>

      {/* Main Profile Form */}
      <form onSubmit={handleLuu} className="grid grid-cols-1 md:grid-cols-12 gap-6">
        
        {/* Left Column: Form Fields (8 cols) */}
        <div className="md:col-span-8 bg-white rounded-3xl border border-slate-200/80 p-6 sm:p-8 shadow-xs space-y-6">
          <div className="border-b border-slate-100 pb-4">
            <h2 className="text-base font-extrabold text-slate-900">
              Thông Tin Cá Nhân
            </h2>
            <p className="text-xs text-slate-500 mt-0.5">
              Cập nhật thông tin nhận diện tài khoản và ảnh đại diện của bạn trên nền tảng
            </p>
          </div>

          {/* Alert */}
          {thongBao.thongDiep && (
            <div className={`p-4 rounded-2xl text-xs font-bold flex items-center gap-2.5 animate-in fade-in ${
              thongBao.loai === 'thanh-cong'
                ? 'bg-emerald-50 text-emerald-800 border border-emerald-200'
                : 'bg-rose-50 text-rose-800 border border-rose-200'
            }`}>
              {thongBao.loai === 'thanh-cong' ? (
                <CheckCircle className="w-4 h-4 text-emerald-600 shrink-0" />
              ) : (
                <AlertCircle className="w-4 h-4 text-rose-600 shrink-0" />
              )}
              <span>{thongBao.thongDiep}</span>
            </div>
          )}

          <div className="space-y-4">
            {/* Ảnh đại diện & Gợi ý avatar */}
            <div className="p-4 rounded-2xl bg-slate-50/80 border border-slate-200/80 space-y-3">
              <div className="flex items-center justify-between">
                <label className="block text-xs font-bold text-slate-700 flex items-center gap-1.5">
                  <ImageIcon className="w-4 h-4 text-blue-600" />
                  <span>Ảnh đại diện (Avatar)</span>
                </label>
                <button
                  type="button"
                  onClick={() => setHienNhapUrl(!hienNhapUrl)}
                  className="text-[11px] font-bold text-blue-600 hover:text-blue-800 flex items-center gap-1"
                >
                  <LinkIcon className="w-3 h-3" />
                  <span>{hienNhapUrl ? 'Ẩn nhập URL' : 'Nhập liên kết ảnh'}</span>
                </button>
              </div>

              {/* Input URL nếu người dùng muốn dán link ảnh */}
              {hienNhapUrl && (
                <div className="space-y-1 animate-in fade-in">
                  <input
                    type="url"
                    value={anhDaiDien}
                    onChange={(e) => setAnhDaiDien(e.target.value)}
                    placeholder="https://example.com/avatar.jpg"
                    className="w-full px-3.5 py-2 text-xs font-medium bg-white border border-slate-200 rounded-xl focus:border-blue-600 outline-none transition"
                  />
                  <p className="text-[10px] text-slate-400">
                    Dán đường dẫn ảnh hợp lệ định dạng PNG, JPG, WEBP từ internet.
                  </p>
                </div>
              )}

              {/* Gợi ý Avatar mẫu có sẵn */}
              <div className="space-y-1.5 pt-1">
                <span className="text-[11px] font-bold text-slate-500">
                  Hoặc chọn nhanh ảnh đại diện mẫu phong cách:
                </span>
                <div className="flex flex-wrap items-center gap-2.5">
                  {AVATAR_MAU.map((m) => {
                    const dangChon = anhDaiDien === m.url;
                    return (
                      <button
                        key={m.id}
                        type="button"
                        onClick={() => handleChonAvatarMau(m.url)}
                        title={m.nhan}
                        className={`w-10 h-10 rounded-2xl overflow-hidden p-0.5 border-2 transition active:scale-95 cursor-pointer ${
                          dangChon
                            ? 'border-blue-600 ring-2 ring-blue-500/30 scale-105 bg-blue-50'
                            : 'border-slate-200 hover:border-blue-400 bg-white'
                        }`}
                      >
                        <img src={m.url} alt={m.nhan} className="w-full h-full object-cover rounded-xl" />
                      </button>
                    );
                  })}
                  
                  {anhDaiDien && (
                    <button
                      type="button"
                      onClick={handleXoaAvatar}
                      title="Đặt lại avatar chữ cái mặc định"
                      className="px-2.5 py-1.5 rounded-xl border border-slate-200 bg-white hover:bg-rose-50 hover:text-rose-600 hover:border-rose-200 text-[11px] font-bold text-slate-500 transition"
                    >
                      Mặc định
                    </button>
                  )}
                </div>
              </div>
            </div>

            {/* Họ và tên */}
            <div className="space-y-1.5">
              <label className="block text-xs font-bold text-slate-700">
                Họ và tên <span className="text-rose-500">*</span>
              </label>
              <div className="relative">
                <div className="absolute inset-y-0 left-0 pl-3.5 flex items-center pointer-events-none text-slate-400">
                  <User className="w-4 h-4" />
                </div>
                <input
                  type="text"
                  required
                  value={hoTen}
                  onChange={(e) => setHoTen(e.target.value)}
                  placeholder="Nhập họ và tên đầy đủ của bạn"
                  className="w-full pl-10 pr-4 py-2.5 text-xs font-bold bg-slate-50 border border-slate-200 rounded-xl focus:bg-white focus:border-blue-600 outline-none transition"
                />
              </div>
            </div>

            {/* Email (Readonly) */}
            <div className="space-y-1.5">
              <label className="block text-xs font-bold text-slate-700">
                Địa chỉ Email <span className="text-slate-400 font-normal">(Cố định theo tài khoản)</span>
              </label>
              <div className="relative">
                <div className="absolute inset-y-0 left-0 pl-3.5 flex items-center pointer-events-none text-slate-400">
                  <Mail className="w-4 h-4" />
                </div>
                <input
                  type="email"
                  disabled
                  value={nguoiDung?.email || ''}
                  className="w-full pl-10 pr-4 py-2.5 text-xs font-bold bg-slate-100 text-slate-500 border border-slate-200 rounded-xl cursor-not-allowed select-none"
                />
              </div>
            </div>

            {/* Giới tính */}
            <div className="space-y-1.5">
              <label className="block text-xs font-bold text-slate-700">
                Giới tính
              </label>
              <div className="grid grid-cols-3 gap-2.5">
                {[
                  { id: 'NAM', nhan: 'Nam', icon: '👨' },
                  { id: 'NU', nhan: 'Nữ', icon: '👩' },
                  { id: 'KHAC', nhan: 'Khác', icon: '🧑' }
                ].map((item) => {
                  const daChon = gioiTinh === item.id;
                  return (
                    <button
                      key={item.id}
                      type="button"
                      onClick={() => setGioiTinh(item.id)}
                      className={`p-3 rounded-2xl border text-center transition flex flex-col items-center justify-center gap-1 ${
                        daChon
                          ? 'border-blue-600 bg-blue-50/70 ring-2 ring-blue-500/20 text-blue-700 font-extrabold shadow-2xs'
                          : 'border-slate-200 text-slate-600 hover:bg-slate-50 font-semibold'
                      }`}
                    >
                      <span className="text-lg">{item.icon}</span>
                      <span className="text-xs">{item.nhan}</span>
                    </button>
                  );
                })}
              </div>
            </div>

            {/* Số điện thoại */}
            <div className="space-y-1.5">
              <label className="block text-xs font-bold text-slate-700">
                Số điện thoại liên hệ
              </label>
              <div className="relative">
                <div className="absolute inset-y-0 left-0 pl-3.5 flex items-center pointer-events-none text-slate-400">
                  <Phone className="w-4 h-4" />
                </div>
                <input
                  type="tel"
                  value={soDienThoai}
                  onChange={(e) => setSoDienThoai(e.target.value)}
                  placeholder="Ví dụ: 0912345678"
                  className="w-full pl-10 pr-4 py-2.5 text-xs font-medium bg-slate-50 border border-slate-200 rounded-xl focus:bg-white focus:border-blue-600 outline-none transition"
                />
              </div>
            </div>

            {/* Đổi mật khẩu */}
            <div className="space-y-1.5 pt-3 border-t border-slate-100">
              <label className="block text-xs font-bold text-slate-700">
                Đổi mật khẩu mới <span className="text-slate-400 font-normal">(Bỏ trống nếu không muốn đổi)</span>
              </label>
              <div className="relative">
                <div className="absolute inset-y-0 left-0 pl-3.5 flex items-center pointer-events-none text-slate-400">
                  <KeyRound className="w-4 h-4" />
                </div>
                <input
                  type={hienMatKhau ? 'text' : 'password'}
                  value={matKhauMoi}
                  onChange={(e) => setMatKhauMoi(e.target.value)}
                  placeholder="Nhập mật khẩu mới ít nhất 6 ký tự"
                  className="w-full pl-10 pr-10 py-2.5 text-xs font-medium bg-slate-50 border border-slate-200 rounded-xl focus:bg-white focus:border-blue-600 outline-none transition"
                />
                <button
                  type="button"
                  onClick={() => setHienMatKhau(!hienMatKhau)}
                  className="absolute inset-y-0 right-0 pr-3.5 flex items-center text-slate-400 hover:text-slate-600"
                >
                  {hienMatKhau ? <EyeOff className="w-4 h-4" /> : <Eye className="w-4 h-4" />}
                </button>
              </div>
            </div>
          </div>

          {/* Submit */}
          <div className="pt-4 border-t border-slate-100 flex items-center justify-end gap-3">
            <button
              type="button"
              onClick={() => navigate(layTrangChuVaiTro())}
              className="px-5 py-2.5 rounded-xl text-xs font-bold text-slate-600 hover:bg-slate-100 transition"
            >
              Hủy
            </button>
            <button
              type="submit"
              disabled={dangLuu || dangTaiAnh}
              className="inline-flex items-center gap-2 px-7 py-2.5 rounded-xl bg-blue-600 hover:bg-blue-700 text-white text-xs font-black shadow-md shadow-blue-600/20 transition active:scale-95 disabled:opacity-50 cursor-pointer"
            >
              {dangLuu ? <Loader2 className="w-4 h-4 animate-spin" /> : <Save className="w-4 h-4" />}
              <span>{dangLuu ? 'Đang lưu...' : 'Lưu Thay Đổi'}</span>
            </button>
          </div>
        </div>

        {/* Right Column: Account Overview Cards (4 cols) */}
        <div className="md:col-span-4 space-y-4">
          {/* Card: Xem trước Avatar hiện tại */}
          <div className="p-5 rounded-3xl bg-white border border-slate-200/80 shadow-xs space-y-3">
            <div className="flex items-center gap-2 text-xs font-extrabold text-slate-800">
              <Camera className="w-4 h-4 text-blue-600" />
              <span>Xem trước ảnh đại diện</span>
            </div>

            <div className="flex flex-col items-center justify-center p-4 rounded-2xl bg-slate-50 border border-slate-100 space-y-2">
              <div className="w-20 h-20 rounded-full overflow-hidden bg-gradient-to-tr from-blue-600 to-indigo-600 text-white font-black text-2xl flex items-center justify-center shadow-md ring-4 ring-white">
                {anhDaiDien ? (
                  <img src={anhDaiDien} alt={hoTen} className="w-full h-full object-cover" />
                ) : (
                  <span>{chuCaiDau}</span>
                )}
              </div>
              <span className="text-xs font-bold text-slate-800">{hoTen || 'Người dùng'}</span>
              <span className="text-[10px] font-medium text-slate-400">Hiển thị trên toàn bộ hệ thống</span>
            </div>
          </div>

          {/* Card: Bảo mật tài khoản */}
          <div className="p-5 rounded-3xl bg-white border border-slate-200/80 shadow-xs space-y-3">
            <div className="flex items-center gap-2 text-xs font-extrabold text-slate-800">
              <Shield className="w-4 h-4 text-blue-600" />
              <span>Bảo mật & Quyền hạn</span>
            </div>
            
            <div className="space-y-2 text-xs">
              <div className="p-3 rounded-2xl bg-slate-50 border border-slate-100 space-y-1">
                <span className="text-[11px] text-slate-400 font-semibold">Vai trò hệ thống</span>
                <p className="font-extrabold text-slate-800">{layTenVaiTro()}</p>
              </div>

              <div className="p-3 rounded-2xl bg-slate-50 border border-slate-100 space-y-1">
                <span className="text-[11px] text-slate-400 font-semibold">Phương thức đăng nhập</span>
                <p className="font-bold text-slate-800">Email & Mật khẩu chuẩn</p>
              </div>

              <div className="p-3 rounded-2xl bg-slate-50 border border-slate-100 space-y-1">
                <span className="text-[11px] text-slate-400 font-semibold">Trợ lý AI Gemini</span>
                <p className="font-bold text-emerald-600 flex items-center gap-1">
                  <Check className="w-3.5 h-3.5" />
                  <span>Đã kích hoạt</span>
                </p>
              </div>
            </div>
          </div>

          {/* Quick tip card */}
          <div className="p-5 rounded-3xl bg-blue-50/60 border border-blue-100 space-y-2 text-xs">
            <span className="font-extrabold text-blue-900 block">💡 Thông tin hiển thị</span>
            <p className="text-slate-600 text-[11px] leading-relaxed">
              Tên, ảnh đại diện và giới tính sẽ được hiển thị trên thanh điều hướng, danh sách thành viên lớp học và khi bạn thảo luận bài tập hoặc chấm điểm.
            </p>
          </div>
        </div>

      </form>
    </div>
  );
};

export default HoSoCaNhan;
