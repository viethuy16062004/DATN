import React, { useState, useEffect } from 'react';
import { 
  Bell, 
  CheckCheck, 
  Clock, 
  Sparkles, 
  BookOpen, 
  FileText, 
  Award, 
  Info, 
  Check, 
  ArrowRight,
  X,
  Users,
  GraduationCap,
  Mail,
  School,
  ShieldCheck,
  Calendar
} from 'lucide-react';
import { thongBaoDichVu } from '../dich_vu/thongBaoDichVu';
import { lopHocDichVu } from '../dich_vu/lopHocDichVu';
import { useNavigate } from 'react-router-dom';

const DULIEU_MAU_THONG_BAO = [
  {
    id: 101,
    tieuDe: 'Bài tập mới: Thiết kế Giao diện React & Tailwind',
    noiDung: 'Giảng viên đã giao bài tập mới trong lớp Lập Trình Web Nâng Cao. Hạn nộp: 23:59 ngày mai.',
    loaiThongBao: 'BAI_TAP_MOI',
    daDoc: false,
    ngayTao: new Date(Date.now() - 1000 * 60 * 25).toISOString(),
    lienKet: '/sinh-vien'
  },
  {
    id: 102,
    tieuDe: 'Kết quả chấm điểm: 9.5 / 10 điểm',
    noiDung: 'Giảng viên đã chấm bài tập Thuật toán Dijkstra của bạn kèm nhận xét chi tiết.',
    loaiThongBao: 'CHAM_DIEM',
    daDoc: false,
    ngayTao: new Date(Date.now() - 1000 * 60 * 120).toISOString(),
    lienKet: '/sinh-vien/tien-do'
  },
  {
    id: 103,
    tieuDe: 'AI gợi ý lộ trình học tập tuần này',
    noiDung: 'Trợ lý AI vừa phân tích kết quả bài nộp và chuẩn bị 3 câu hỏi ôn tập phù hợp cho bạn.',
    loaiThongBao: 'AI_GOI_Y',
    daDoc: true,
    ngayTao: new Date(Date.now() - 1000 * 60 * 60 * 12).toISOString(),
    lienKet: '/sinh-vien/ai-tro-ly'
  },
  {
    id: 104,
    tieuDe: 'Chào mừng bạn đến với AI Classroom!',
    noiDung: 'Khám phá nền tảng lớp học thông minh tích hợp AI hỗ trợ học tập và giảng dạy.',
    loaiThongBao: 'HE_THONG',
    daDoc: true,
    ngayTao: new Date(Date.now() - 1000 * 60 * 60 * 24).toISOString(),
    lienKet: '/'
  }
];

export const BangThongBao = () => {
  const [mo, setMo] = useState(false);
  const [tab, setTab] = useState('tat_ca'); // 'tat_ca' | 'chua_doc'
  const [danhSach, setDanhSach] = useState(DULIEU_MAU_THONG_BAO);
  const [soChuaDoc, setSoChuaDoc] = useState(2);
  const navigate = useNavigate();

  // State cho Modal Xem Trước & Xác Nhận Lớp Học
  const [modalXacNhan, setModalXacNhan] = useState(null);
  const [thongTinLopModal, setThongTinLopModal] = useState(null);
  const [dangTaiLop, setDangTaiLop] = useState(false);

  const taiThongBao = async () => {
    try {
      const [ds, countRes] = await Promise.all([
        thongBaoDichVu.layDanhSach(),
        thongBaoDichVu.demChuaDoc()
      ]);
      if (ds && ds.length > 0) {
        setDanhSach(ds);
        setSoChuaDoc(countRes?.soLuong ?? 0);
      }
    } catch (err) {
      // Dùng dữ liệu mẫu nếu API chưa có
    }
  };

  useEffect(() => {
    taiThongBao();
  }, []);

  const handleMoModalXacNhan = async (tb) => {
    setMo(false);

    // Trích xuất mã lớp hoặc ID lớp
    let maLop = null;
    let lopId = null;

    const maMatch = tb.noiDung?.match(/Mã:\s*([A-Za-z0-9_-]+)/i);
    if (maMatch) {
      maLop = maMatch[1];
    }

    const idMatch = tb.lienKet?.match(/\/lop\/(\d+)/);
    if (idMatch) {
      lopId = idMatch[1];
    }

    const tenLop = tb.tieuDe?.replace(/^Lời mời tham gia lớp:\s*/i, '') || 'Lớp học';
    const gvMatch = tb.noiDung?.match(/Giảng viên\s+(.*?)\s+đã mời/i);
    const tenGiaoVien = gvMatch ? gvMatch[1] : 'Giảng viên';

    const thongTinKhoiTao = {
      idThongBao: tb.id,
      lienKet: tb.lienKet,
      maLop,
      lopId,
      tenLop,
      tenGiaoVien
    };

    setModalXacNhan(thongTinKhoiTao);
    setThongTinLopModal(null);
    setDangTaiLop(true);

    try {
      let data = null;
      if (maLop) {
        data = await lopHocDichVu.layThongTinTheoMa(maLop);
      } else if (lopId) {
        data = await lopHocDichVu.layChiTiet(lopId);
      }
      if (data) {
        setThongTinLopModal(data);
      }
    } catch (err) {
      console.warn('Không thể tải chi tiết lớp học preview:', err);
    } finally {
      setDangTaiLop(false);
    }
  };

  const handleDoc = async (tb) => {
    // Nếu là lời mời vào lớp, mở ô xác nhận và xem trước lớp học thay vì nhảy thẳng vào lớp!
    if (tb.loaiThongBao === 'MOI_VAO_LOP') {
      handleMoModalXacNhan(tb);
      return;
    }

    setDanhSach((prev) =>
      prev.map((t) => (t.id === tb.id ? { ...t, daDoc: true } : t))
    );
    setSoChuaDoc((prev) => Math.max(0, prev - 1));
    try {
      await thongBaoDichVu.danhDauDaDoc(tb.id);
    } catch (err) {
      // ignore
    }
    setMo(false);
    if (tb.lienKet) {
      navigate(tb.lienKet);
    }
  };

  const handleXacNhanVaoLop = async () => {
    if (!modalXacNhan) return;

    // Đánh dấu đã đọc thông báo khi sinh viên xác nhận vào lớp
    if (modalXacNhan.idThongBao) {
      setDanhSach((prev) =>
        prev.map((t) => (t.id === modalXacNhan.idThongBao ? { ...t, daDoc: true } : t))
      );
      setSoChuaDoc((prev) => Math.max(0, prev - 1));
      try {
        await thongBaoDichVu.danhDauDaDoc(modalXacNhan.idThongBao);
      } catch (err) {
        // ignore
      }
    }

    const lopId = thongTinLopModal?.id || modalXacNhan.lopId;
    const dichDen = lopId ? `/sinh-vien/lop/${lopId}` : modalXacNhan.lienKet;

    setModalXacNhan(null);
    setThongTinLopModal(null);

    if (dichDen) {
      navigate(dichDen);
    }
  };

  const handleDongModal = () => {
    setModalXacNhan(null);
    setThongTinLopModal(null);
  };

  const handleDocTatCa = async () => {
    setDanhSach((prev) => prev.map((t) => ({ ...t, daDoc: true })));
    setSoChuaDoc(0);
    try {
      await thongBaoDichVu.danhDauDocTatCa();
    } catch (err) {
      // ignore
    }
  };

  const layIconLoai = (loai) => {
    switch (loai) {
      case 'BAI_TAP_MOI':
        return <FileText className="w-4 h-4 text-blue-600" />;
      case 'CHAM_DIEM':
        return <Award className="w-4 h-4 text-amber-500" />;
      case 'AI_GOI_Y':
        return <Sparkles className="w-4 h-4 text-indigo-500" />;
      case 'MOI_VAO_LOP':
      case 'LOP_HOC':
        return <BookOpen className="w-4 h-4 text-emerald-600" />;
      default:
        return <Info className="w-4 h-4 text-slate-500" />;
    }
  };

  const danhSachHienThi = tab === 'chua_doc' 
    ? danhSach.filter((t) => !t.daDoc) 
    : danhSach;

  return (
    <div className="relative">
      <button
        onClick={() => setMo(!mo)}
        className="relative flex items-center justify-center h-9 w-9 text-slate-600 hover:text-blue-600 hover:bg-slate-100 rounded-xl transition duration-150 active:scale-95"
        title="Thông báo"
      >
        <Bell className="w-4.5 h-4.5" />
        {soChuaDoc > 0 && (
          <span className="absolute top-1 right-1 flex h-4 min-w-[16px] px-1 items-center justify-center rounded-full bg-rose-500 text-[10px] font-bold text-white shadow-sm ring-2 ring-white animate-pulse">
            {soChuaDoc > 9 ? '9+' : soChuaDoc}
          </span>
        )}
      </button>

      {mo && (
        <>
          <div className="fixed inset-0 z-30" onClick={() => setMo(false)} />
          <div className="fixed inset-x-3 top-16 sm:inset-x-auto sm:top-auto sm:absolute sm:right-0 sm:mt-2 sm:w-96 rounded-2xl bg-white shadow-2xl ring-1 ring-slate-900/10 z-40 overflow-hidden border border-slate-200/80 animate-in fade-in slide-in-from-top-2 duration-150">
            {/* Header */}
            <div className="flex items-center justify-between px-4 py-3 border-b border-slate-100 bg-slate-50/80">
              <div className="flex items-center gap-2">
                <span className="font-bold text-slate-800 text-sm">Thông Báo</span>
                {soChuaDoc > 0 && (
                  <span className="px-2 py-0.5 text-[11px] font-bold rounded-full bg-blue-100 text-blue-700">
                    {soChuaDoc} mới
                  </span>
                )}
              </div>
              {soChuaDoc > 0 && (
                <button
                  onClick={handleDocTatCa}
                  className="flex items-center gap-1 text-xs text-blue-600 hover:text-blue-800 font-semibold transition"
                >
                  <CheckCheck className="w-3.5 h-3.5" />
                  Đã đọc tất cả
                </button>
              )}
            </div>

            {/* Filter Tabs */}
            <div className="flex border-b border-slate-100 px-4 pt-2 gap-4 text-xs font-semibold">
              <button
                onClick={() => setTab('tat_ca')}
                className={`pb-2 border-b-2 transition ${
                  tab === 'tat_ca'
                    ? 'border-blue-600 text-blue-600'
                    : 'border-transparent text-slate-500 hover:text-slate-800'
                }`}
              >
                Tất cả ({danhSach.length})
              </button>
              <button
                onClick={() => setTab('chua_doc')}
                className={`pb-2 border-b-2 transition ${
                  tab === 'chua_doc'
                    ? 'border-blue-600 text-blue-600'
                    : 'border-transparent text-slate-500 hover:text-slate-800'
                }`}
              >
                Chưa đọc ({danhSach.filter((t) => !t.daDoc).length})
              </button>
            </div>

            {/* Notifications List */}
            <div className="max-h-96 overflow-y-auto divide-y divide-slate-100/80">
              {danhSachHienThi.length === 0 ? (
                <div className="py-10 text-center text-xs text-slate-400">
                  <Bell className="w-8 h-8 text-slate-300 mx-auto mb-2 opacity-50" />
                  Không có thông báo nào trong mục này
                </div>
              ) : (
                danhSachHienThi.map((tb) => (
                  <div
                    key={tb.id}
                    onClick={() => handleDoc(tb)}
                    className={`p-3.5 transition cursor-pointer hover:bg-slate-50 flex items-start gap-3 ${
                      !tb.daDoc ? 'bg-blue-50/40' : ''
                    }`}
                  >
                    <div className="p-2 rounded-xl bg-white border border-slate-100 shadow-xs shrink-0 mt-0.5">
                      {layIconLoai(tb.loaiThongBao)}
                    </div>
                    <div className="flex-1 min-w-0">
                      <div className="flex items-center justify-between gap-1">
                        <p className={`text-xs leading-snug ${!tb.daDoc ? 'font-bold text-slate-900' : 'font-medium text-slate-700'}`}>
                          {tb.tieuDe}
                        </p>
                        {!tb.daDoc && (
                          <span className="h-2 w-2 rounded-full bg-blue-600 shrink-0" />
                        )}
                      </div>
                      <p className="text-[11px] text-slate-500 mt-1 line-clamp-2 leading-relaxed">
                        {tb.noiDung}
                      </p>

                      {tb.loaiThongBao === 'MOI_VAO_LOP' && (
                        <div className="mt-2 pt-1.5 border-t border-slate-100 flex items-center justify-between">
                          <span className="text-[10px] font-bold text-emerald-700 bg-emerald-50 px-2 py-0.5 rounded-md border border-emerald-200">
                            Lời mời vào lớp
                          </span>
                          <span className="inline-flex items-center gap-1 text-[11px] font-extrabold text-blue-600 hover:text-blue-700">
                            <span>Xem trước & Xác nhận</span>
                            <ArrowRight className="w-3 h-3" />
                          </span>
                        </div>
                      )}

                      <div className="flex items-center gap-1 mt-1.5 text-[10px] text-slate-400">
                        <Clock className="w-3 h-3 text-slate-400" />
                        <span>Vừa xong</span>
                      </div>
                    </div>
                  </div>
                ))
              )}
            </div>

            {/* Footer */}
            <div className="p-2 border-t border-slate-100 bg-slate-50/50 text-center">
              <span className="text-[11px] text-slate-400 font-medium">
                AI Classroom Notifications
              </span>
            </div>
          </div>
        </>
      )}

      {/* MODAL XÁC NHẬN & XEM TRƯỚC LỚP HỌC TRƯỚC KHI VÀO */}
      {modalXacNhan && (
        <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-950/60 backdrop-blur-xs animate-in fade-in duration-200">
          <div 
            className="fixed inset-0" 
            onClick={handleDongModal} 
          />
          <div className="relative w-full max-w-lg bg-white rounded-3xl shadow-2xl border border-slate-200 overflow-hidden z-10 animate-in zoom-in-95 duration-200">
            {/* Header Banner */}
            <div className="relative bg-gradient-to-r from-blue-700 via-indigo-700 to-slate-900 p-6 text-white overflow-hidden">
              {/* Decorative elements */}
              <div className="absolute top-0 right-0 -mt-4 -mr-4 w-32 h-32 bg-white/10 rounded-full blur-2xl pointer-events-none" />
              <button
                onClick={handleDongModal}
                className="absolute top-4 right-4 p-2 rounded-full bg-white/10 hover:bg-white/20 text-white transition backdrop-blur-md"
                title="Đóng"
              >
                <X className="w-4 h-4" />
              </button>

              <div className="flex items-center gap-2 mb-2">
                <span className="inline-flex items-center gap-1.5 px-3 py-1 rounded-full text-[11px] font-bold bg-emerald-400/20 text-emerald-200 border border-emerald-400/30 backdrop-blur-md">
                  <ShieldCheck className="w-3.5 h-3.5 text-emerald-400" />
                  Xác nhận tham gia lớp học
                </span>
                {modalXacNhan.maLop && (
                  <span className="px-2.5 py-1 rounded-full text-[11px] font-mono font-bold bg-white/20 text-white">
                    Mã: {thongTinLopModal?.maLop || modalXacNhan.maLop}
                  </span>
                )}
              </div>

              <h3 className="text-xl sm:text-2xl font-black text-white leading-tight">
                {thongTinLopModal?.tenLop || modalXacNhan.tenLop}
              </h3>

              <p className="text-xs text-blue-100/90 mt-2 flex items-center gap-1.5 font-medium">
                <GraduationCap className="w-4 h-4 text-blue-200" />
                <span>Giảng viên: <strong className="text-white font-bold">{thongTinLopModal?.tenGiaoVien || thongTinLopModal?.giaoVien?.hoTen || modalXacNhan.tenGiaoVien}</strong></span>
              </p>
            </div>

            {/* Modal Body: Xem trước chi tiết lớp */}
            <div className="p-6 space-y-4 max-h-[60vh] overflow-y-auto">
              {dangTaiLop ? (
                <div className="py-8 text-center space-y-3">
                  <div className="w-8 h-8 border-3 border-blue-600 border-t-transparent rounded-full animate-spin mx-auto" />
                  <p className="text-xs text-slate-500 font-medium">Đang tải thông tin lớp học...</p>
                </div>
              ) : (
                <>
                  {/* Thông tin giảng viên */}
                  <div className="flex items-center gap-3 p-3.5 rounded-2xl bg-slate-50 border border-slate-100">
                    <div className="w-10 h-10 rounded-full bg-blue-100 text-blue-700 font-extrabold flex items-center justify-center text-sm shadow-xs shrink-0">
                      {(thongTinLopModal?.tenGiaoVien || thongTinLopModal?.giaoVien?.hoTen || modalXacNhan.tenGiaoVien || 'GV').charAt(0).toUpperCase()}
                    </div>
                    <div className="min-w-0 flex-1">
                      <p className="text-xs font-bold text-slate-800">
                        {thongTinLopModal?.tenGiaoVien || thongTinLopModal?.giaoVien?.hoTen || modalXacNhan.tenGiaoVien}
                      </p>
                      <p className="text-[11px] text-slate-500 flex items-center gap-1 truncate">
                        <Mail className="w-3 h-3 text-slate-400 shrink-0" />
                        <span>{thongTinLopModal?.emailGiaoVien || thongTinLopModal?.giaoVien?.email || 'Liên hệ qua thông báo lớp'}</span>
                      </p>
                    </div>
                  </div>

                  {/* Mô tả lớp học */}
                  <div>
                    <h4 className="text-xs font-bold text-slate-700 uppercase tracking-wider mb-1.5 flex items-center gap-1.5">
                      <BookOpen className="w-3.5 h-3.5 text-blue-600" />
                      Giới thiệu môn học / lớp học
                    </h4>
                    <div className="p-3.5 rounded-2xl bg-slate-50 border border-slate-100 text-xs text-slate-600 leading-relaxed max-h-32 overflow-y-auto">
                      {thongTinLopModal?.moTa ? (
                        thongTinLopModal.moTa
                      ) : (
                        <span className="italic text-slate-400">
                          Lớp học này chưa cập nhật mô tả chi tiết. Bạn có thể tham gia để xem tài liệu, bài giảng và bài tập do giảng viên giao.
                        </span>
                      )}
                    </div>
                  </div>

                  {/* Thống kê nhanh */}
                  <div className="grid grid-cols-2 gap-3">
                    <div className="p-3 rounded-2xl bg-blue-50/60 border border-blue-100 text-center">
                      <span className="text-[10px] font-bold text-blue-600 uppercase flex items-center justify-center gap-1">
                        <Users className="w-3 h-3" />
                        Sinh viên trong lớp
                      </span>
                      <p className="text-base font-black text-slate-800 mt-0.5">
                        {thongTinLopModal?.soSinhVien ?? thongTinLopModal?.soLuongSinhVien ?? '--'} thành viên
                      </p>
                    </div>
                    <div className="p-3 rounded-2xl bg-indigo-50/60 border border-indigo-100 text-center">
                      <span className="text-[10px] font-bold text-indigo-600 uppercase flex items-center justify-center gap-1">
                        <FileText className="w-3 h-3" />
                        Bài tập hiện có
                      </span>
                      <p className="text-base font-black text-slate-800 mt-0.5">
                        {thongTinLopModal?.soBaiTap ?? thongTinLopModal?.soLuongBaiTap ?? '0'} bài tập
                      </p>
                    </div>
                  </div>

                  {/* Lời nhắn thông báo */}
                  <div className="p-3.5 rounded-2xl bg-amber-50/70 border border-amber-200/80 text-[11px] text-amber-900 leading-relaxed flex items-start gap-2.5">
                    <Sparkles className="w-4 h-4 text-amber-600 shrink-0 mt-0.5" />
                    <div>
                      <span className="font-bold">Lưu ý sinh viên:</span> Bạn đã được giảng viên thêm trực tiếp vào danh sách lớp. Bạn có thể xem trước thông tin tại đây và bấm <strong>"Xác nhận & Vào lớp học"</strong> để bắt đầu quá trình học tập.
                    </div>
                  </div>
                </>
              )}
            </div>

            {/* Footer Buttons */}
            <div className="p-4 sm:p-5 border-t border-slate-100 bg-slate-50/60 flex items-center justify-end gap-3">
              <button
                type="button"
                onClick={handleDongModal}
                className="px-4 py-2.5 rounded-xl border border-slate-200 text-xs font-bold text-slate-600 hover:bg-slate-100 transition active:scale-95"
              >
                Để sau / Đóng
              </button>
              <button
                type="button"
                onClick={handleXacNhanVaoLop}
                className="px-5 py-2.5 rounded-xl bg-gradient-to-r from-blue-600 to-indigo-600 hover:from-blue-700 hover:to-indigo-700 text-white text-xs font-extrabold shadow-md shadow-blue-600/20 transition active:scale-95 flex items-center gap-1.5"
              >
                <span>Xác nhận & Vào lớp học</span>
                <ArrowRight className="w-4 h-4" />
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

