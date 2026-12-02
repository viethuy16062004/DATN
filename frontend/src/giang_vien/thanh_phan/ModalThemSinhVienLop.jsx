import React, { useState, useEffect, useMemo, useRef } from 'react';
import { 
  X, 
  UserPlus, 
  Mail, 
  Users, 
  FileSpreadsheet, 
  UploadCloud, 
  Download, 
  CheckCircle2, 
  AlertCircle, 
  Search, 
  Check, 
  Sparkles,
  BellRing
} from 'lucide-react';
import * as XLSX from 'xlsx';
import { lopHocDichVu } from '../../dung_chung/dich_vu/lopHocDichVu';
import { sinhVienGiaoVienDichVu } from '../dich_vu/sinhVienGiaoVienDichVu';

export const ModalThemSinhVienLop = ({ mo, onDong, lopId, tenLop, maLop, thanhVienHienTai = [], onThanhCong }) => {
  const [tabModal, setTabModal] = useState('danh_sach_email'); // 'danh_sach_email' | 'tu_danh_sach_quan_ly' | 'file_excel'
  
  // Tab 1: Email list
  const [vanBanEmails, setVanBanEmails] = useState('');
  const [ghiChu, setGhiChu] = useState('');

  // Tab 2: From Managed Students
  const [dsSinhVienQuanLy, setDsSinhVienQuanLy] = useState([]);
  const [dangTaiDSQL, setDangTaiDSQL] = useState(false);
  const [tuKhoaQL, setTuKhoaQL] = useState('');
  const [sinhVienDuocChonIds, setSinhVienDuocChonIds] = useState([]);

  // Tab 3: From Excel
  const [fileExcel, setFileExcel] = useState(null);
  const [danhSachTuExcel, setDanhSachTuExcel] = useState([]);
  const [dangDocFile, setDangDocFile] = useState(false);
  const fileInputRef = useRef(null);

  // Status
  const [dangXuLy, setDangXuLy] = useState(false);
  const [loi, setLoi] = useState('');
  const [ketQua, setKetQua] = useState(null);

  const EMAIL_REGEX = /[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}/g;

  // Real-time extracted emails from Tab 1
  const danhSachEmailTach = useMemo(() => {
    if (!vanBanEmails.trim()) return [];
    const matches = vanBanEmails.match(EMAIL_REGEX) || [];
    return Array.from(new Set(matches.map(e => e.trim().toLowerCase())));
  }, [vanBanEmails]);

  // Set of student IDs already in class
  const setSvTrongLop = useMemo(() => {
    const s = new Set();
    thanhVienHienTai.forEach(tv => {
      if (tv.sinhVien?.id) s.add(tv.sinhVien.id);
      if (tv.sinhVien?.email) s.add(tv.sinhVien.email.toLowerCase());
    });
    return s;
  }, [thanhVienHienTai]);

  useEffect(() => {
    if (mo && tabModal === 'tu_danh_sach_quan_ly' && dsSinhVienQuanLy.length === 0) {
      setDangTaiDSQL(true);
      sinhVienGiaoVienDichVu.layDanhSach().then(res => {
        setDsSinhVienQuanLy(res || []);
      }).catch(console.error).finally(() => setDangTaiDSQL(false));
    }
  }, [mo, tabModal]);

  const resetForm = () => {
    setVanBanEmails('');
    setGhiChu('');
    setSinhVienDuocChonIds([]);
    setFileExcel(null);
    setDanhSachTuExcel([]);
    setLoi('');
    setKetQua(null);
    if (fileInputRef.current) fileInputRef.current.value = '';
  };

  if (!mo) return null;

  // Toggle selection in Tab 2
  const toggleChonSV = (id) => {
    setSinhVienDuocChonIds(prev => 
      prev.includes(id) ? prev.filter(x => x !== id) : [...prev, id]
    );
  };

  const handleChonTatCaSVQL = () => {
    const chuaVaoLop = dsSinhVienQuanLy.filter(item => 
      !setSvTrongLop.has(item.sinhVien?.id) && !setSvTrongLop.has(item.sinhVien?.email?.toLowerCase())
    );
    setSinhVienDuocChonIds(chuaVaoLop.map(item => item.sinhVien.id));
  };

  const handleBoChonTatCaSVQL = () => {
    setSinhVienDuocChonIds([]);
  };

  // Excel template
  const handleTaiFileMau = () => {
    const wb = XLSX.utils.book_new();
    const duLieuMau = [
      ['Email', 'Họ và tên', 'Ghi chú'],
      ['sinhvien1@dau.edu.vn', 'Nguyễn Văn An', 'SV2026001'],
      ['sinhvien2@dau.edu.vn', 'Trần Thị Bình', 'SV2026002']
    ];
    const ws = XLSX.utils.aoa_to_sheet(duLieuMau);
    ws['!cols'] = [{ wch: 30 }, { wch: 25 }, { wch: 20 }];
    XLSX.utils.book_append_sheet(wb, ws, 'DanhSachSinhVien');
    XLSX.writeFile(wb, `Danh_Sach_Them_${maLop || 'Lop'}.xlsx`);
  };

  // Read Excel
  const xuLyDocFile = (file) => {
    if (!file) return;
    setFileExcel(file);
    setLoi('');
    setDangDocFile(true);

    const reader = new FileReader();
    reader.onload = (e) => {
      try {
        const data = new Uint8Array(e.target.result);
        const workbook = XLSX.read(data, { type: 'array' });
        const sheet = workbook.Sheets[workbook.SheetNames[0]];
        const rows = XLSX.utils.sheet_to_json(sheet, { header: 1, defval: '' });

        if (!rows || rows.length === 0) {
          setLoi('File không có dữ liệu');
          setDangDocFile(false);
          return;
        }

        const sinhVienTrichXuat = [];
        const seenEmails = new Set();

        for (let i = 0; i < rows.length; i++) {
          const row = rows[i];
          for (let j = 0; j < row.length; j++) {
            const cellVal = String(row[j] || '').trim();
            if (cellVal.match(EMAIL_REGEX)) {
              const cleanEmail = cellVal.toLowerCase();
              if (!seenEmails.has(cleanEmail)) {
                seenEmails.add(cleanEmail);
                sinhVienTrichXuat.push(cleanEmail);
              }
              break;
            }
          }
        }

        if (sinhVienTrichXuat.length === 0) {
          setLoi('Không tìm thấy địa chỉ email hợp lệ nào trong file');
        } else {
          setDanhSachTuExcel(sinhVienTrichXuat);
        }
      } catch (err) {
        setLoi('Lỗi khi đọc file Excel: ' + err.message);
      } finally {
        setDangDocFile(false);
      }
    };
    reader.readAsArrayBuffer(file);
  };

  // Submit Handler
  const handleXacNhanThem = async (e) => {
    e?.preventDefault();
    setLoi('');
    setDangXuLy(true);

    try {
      let payload = { ghiChu: ghiChu.trim() || `Thêm vào lớp ${tenLop}` };

      if (tabModal === 'danh_sach_email') {
        if (danhSachEmailTach.length === 0) {
          setLoi('Chưa có email hợp lệ nào được nhập');
          setDangXuLy(false);
          return;
        }
        payload.emails = danhSachEmailTach;
      } else if (tabModal === 'tu_danh_sach_quan_ly') {
        if (sinhVienDuocChonIds.length === 0) {
          setLoi('Vui lòng chọn ít nhất 1 sinh viên');
          setDangXuLy(false);
          return;
        }
        payload.sinhVienIds = sinhVienDuocChonIds;
      } else if (tabModal === 'file_excel') {
        if (danhSachTuExcel.length === 0) {
          setLoi('Chưa phát hiện email nào từ file Excel đã tải lên');
          setDangXuLy(false);
          return;
        }
        payload.emails = danhSachTuExcel;
      }

      const res = await lopHocDichVu.themSinhVien(lopId, payload);
      setKetQua(res);
      if (onThanhCong) onThanhCong();
    } catch (err) {
      setLoi(err.response?.data?.thongDiep || 'Không thể thêm sinh viên vào lớp học');
    } finally {
      setDangXuLy(false);
    }
  };

  // Filtered managed students
  const dsQLFiltered = dsSinhVienQuanLy.filter(item => {
    const sv = item.sinhVien;
    const q = tuKhoaQL.toLowerCase();
    return (
      sv?.hoTen?.toLowerCase().includes(q) ||
      sv?.email?.toLowerCase().includes(q) ||
      item.ghiChu?.toLowerCase().includes(q)
    );
  });

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-slate-900/60 backdrop-blur-sm animate-in fade-in duration-200">
      <div className="relative w-full max-w-2xl rounded-3xl bg-white p-6 sm:p-7 shadow-2xl border border-slate-100 flex flex-col max-h-[90vh] space-y-4">
        
        {/* Header */}
        <div className="flex items-start justify-between pb-2 border-b border-slate-100 shrink-0">
          <div className="flex items-center gap-3">
            <div className="flex h-11 w-11 items-center justify-center rounded-2xl bg-blue-50 text-blue-600 shadow-xs">
              <UserPlus className="w-5 h-5" />
            </div>
            <div>
              <h3 className="text-base sm:text-lg font-black text-slate-800">
                Thêm Sinh Viên Vào Lớp Học
              </h3>
              <p className="text-xs text-slate-500">
                Lớp: <strong className="text-slate-700">{tenLop}</strong> (Mã: <span className="font-mono font-bold text-blue-600">{maLop}</span>)
              </p>
            </div>
          </div>

          <button
            onClick={() => { resetForm(); onDong(); }}
            className="p-1.5 text-slate-400 hover:text-slate-600 rounded-xl hover:bg-slate-100 transition"
          >
            <X className="w-5 h-5" />
          </button>
        </div>

        {/* Info Banner */}
        <div className="p-3 bg-gradient-to-r from-blue-50 to-indigo-50 border border-blue-200/80 rounded-2xl flex items-center gap-2.5 text-xs text-blue-900 shrink-0">
          <BellRing className="w-4 h-4 text-blue-600 shrink-0 animate-bounce" />
          <span>
            <strong>Thông báo tức thì:</strong> Sinh viên sau khi được thêm sẽ nhận được thông báo trực tiếp trên hệ thống kèm liên kết để vào lớp học ngay mà không cần nhập mã.
          </span>
        </div>

        {/* Error */}
        {loi && (
          <div className="p-3 text-xs text-rose-700 bg-rose-50 border border-rose-200 rounded-xl flex items-center gap-2 shrink-0">
            <AlertCircle className="w-4 h-4 shrink-0" />
            <span>{loi}</span>
          </div>
        )}

        {/* RESULT VIEW */}
        {ketQua ? (
          <div className="space-y-4 overflow-y-auto pr-1">
            <div className="p-4 rounded-2xl bg-slate-50 border border-slate-200 space-y-3">
              <div className="flex items-center gap-2 text-xs font-bold text-slate-700">
                <CheckCircle2 className="w-4 h-4 text-emerald-600" />
                <span>Đã xử lý xong danh sách thêm vào lớp</span>
              </div>

              <div className="grid grid-cols-2 sm:grid-cols-4 gap-2 text-center">
                <div className="p-2.5 rounded-xl bg-white border border-slate-200">
                  <span className="text-[10px] font-bold text-slate-400 block uppercase">Tổng</span>
                  <span className="text-base font-black text-slate-800">{ketQua.tongSo}</span>
                </div>
                <div className="p-2.5 rounded-xl bg-emerald-50 border border-emerald-200">
                  <span className="text-[10px] font-bold text-emerald-600 block uppercase">Thành công</span>
                  <span className="text-base font-black text-emerald-700">{ketQua.thanhCong}</span>
                </div>
                <div className="p-2.5 rounded-xl bg-amber-50 border border-amber-200">
                  <span className="text-[10px] font-bold text-amber-600 block uppercase">Đã có từ trước</span>
                  <span className="text-base font-black text-amber-700">{ketQua.daTonTai}</span>
                </div>
                <div className="p-2.5 rounded-xl bg-rose-50 border border-rose-200">
                  <span className="text-[10px] font-bold text-rose-600 block uppercase">Lỗi</span>
                  <span className="text-base font-black text-rose-700">{ketQua.loi}</span>
                </div>
              </div>
            </div>

            {/* Chi tiết từng sinh viên */}
            <div className="rounded-2xl border border-slate-200 max-h-56 overflow-y-auto overflow-x-auto">
              <table className="w-full text-left text-xs">
                <thead className="bg-slate-100/80 sticky top-0 text-[11px] font-bold text-slate-500 uppercase">
                  <tr>
                    <th className="py-2.5 px-3">Email</th>
                    <th className="py-2.5 px-3">Họ tên</th>
                    <th className="py-2.5 px-3">Trạng thái</th>
                  </tr>
                </thead>
                <tbody className="divide-y divide-slate-100">
                  {ketQua.chiTiet?.map((item, idx) => (
                    <tr key={idx} className="hover:bg-slate-50">
                      <td className="py-2 px-3 font-mono text-slate-700">{item.email}</td>
                      <td className="py-2 px-3 text-slate-600">{item.hoTen || '—'}</td>
                      <td className="py-2 px-3">
                        {item.trangThai === 'THANH_CONG' && (
                          <span className="px-2 py-0.5 rounded-md bg-emerald-100 text-emerald-700 font-bold text-[10px]">
                            ✓ Đã vào lớp & đã báo
                          </span>
                        )}
                        {item.trangThai === 'DA_TON_TAI' && (
                          <span className="px-2 py-0.5 rounded-md bg-amber-100 text-amber-700 font-bold text-[10px]">
                            Đã ở trong lớp
                          </span>
                        )}
                        {item.trangThai === 'LOI' && (
                          <span className="px-2 py-0.5 rounded-md bg-rose-100 text-rose-700 font-bold text-[10px]" title={item.thongBao}>
                            Lỗi
                          </span>
                        )}
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>

            <div className="flex items-center justify-end gap-2 pt-2 border-t border-slate-100">
              <button
                type="button"
                onClick={resetForm}
                className="px-4 py-2 text-xs font-bold text-slate-600 hover:bg-slate-100 rounded-xl transition"
              >
                Thêm tiếp
              </button>
              <button
                type="button"
                onClick={() => { resetForm(); onDong(); }}
                className="px-5 py-2 text-xs font-bold text-white bg-blue-600 hover:bg-blue-700 rounded-xl transition shadow-md shadow-blue-600/20"
              >
                Hoàn tất & Đóng
              </button>
            </div>
          </div>
        ) : (
          <>
            {/* Tabs Navigation */}
            <div className="flex items-center gap-1.5 p-1 bg-slate-100 rounded-2xl shrink-0">
              <button
                type="button"
                onClick={() => { setTabModal('danh_sach_email'); setLoi(''); }}
                className={`flex-1 flex items-center justify-center gap-1.5 py-2 px-2.5 rounded-xl text-xs font-bold transition ${
                  tabModal === 'danh_sach_email'
                    ? 'bg-white text-blue-600 shadow-xs'
                    : 'text-slate-500 hover:text-slate-800'
                }`}
              >
                <Mail className="w-3.5 h-3.5" />
                <span>Nhập / Dán Email</span>
              </button>

              <button
                type="button"
                onClick={() => { setTabModal('tu_danh_sach_quan_ly'); setLoi(''); }}
                className={`flex-1 flex items-center justify-center gap-1.5 py-2 px-2.5 rounded-xl text-xs font-bold transition ${
                  tabModal === 'tu_danh_sach_quan_ly'
                    ? 'bg-white text-blue-600 shadow-xs'
                    : 'text-slate-500 hover:text-slate-800'
                }`}
              >
                <Users className="w-3.5 h-3.5" />
                <span>Từ DS sinh viên riêng</span>
              </button>

              <button
                type="button"
                onClick={() => { setTabModal('file_excel'); setLoi(''); }}
                className={`flex-1 flex items-center justify-center gap-1.5 py-2 px-2.5 rounded-xl text-xs font-bold transition ${
                  tabModal === 'file_excel'
                    ? 'bg-white text-emerald-600 shadow-xs'
                    : 'text-slate-500 hover:text-slate-800'
                }`}
              >
                <FileSpreadsheet className="w-3.5 h-3.5" />
                <span>Nhập file Excel</span>
              </button>
            </div>

            {/* TAB 1: DÁN EMAIL */}
            {tabModal === 'danh_sach_email' && (
              <form onSubmit={handleXacNhanThem} className="space-y-4 overflow-y-auto pr-1">
                <div className="space-y-1.5">
                  <div className="flex items-center justify-between">
                    <label className="block text-xs font-bold text-slate-700">
                      Danh sách Email sinh viên <span className="text-rose-500">*</span>
                    </label>
                    {danhSachEmailTach.length > 0 && (
                      <span className="text-[11px] font-bold text-emerald-600 bg-emerald-50 px-2 py-0.5 rounded-md border border-emerald-200">
                        ✓ Nhận diện {danhSachEmailTach.length} email
                      </span>
                    )}
                  </div>

                  <textarea
                    rows={5}
                    value={vanBanEmails}
                    onChange={(e) => setVanBanEmails(e.target.value)}
                    placeholder="Dán hoặc nhập danh sách email sinh viên tại đây (phân cách bằng dấu phẩy, khoảng trắng hoặc xuống dòng)&#10;VD: sinhvien1@dau.edu.vn, sinhvien2@dau.edu.vn&#10;sinhvien3@gmail.com"
                    className="w-full px-3.5 py-2.5 text-xs font-mono bg-slate-50 border border-slate-200 rounded-2xl focus:bg-white focus:border-blue-600 outline-none transition leading-relaxed"
                    required
                  />
                </div>

                {danhSachEmailTach.length > 0 && (
                  <div className="p-3 bg-slate-50 border border-slate-200 rounded-2xl space-y-2">
                    <span className="text-[11px] font-bold text-slate-500 uppercase tracking-wider block">
                      Các email sẽ được gửi thông báo vào lớp ({danhSachEmailTach.length}):
                    </span>
                    <div className="flex flex-wrap gap-1.5 max-h-24 overflow-y-auto">
                      {danhSachEmailTach.slice(0, 10).map((em, idx) => (
                        <span key={idx} className="px-2 py-0.5 rounded-md bg-white border border-slate-200 text-[11px] font-mono text-slate-700">
                          {em}
                        </span>
                      ))}
                      {danhSachEmailTach.length > 10 && (
                        <span className="px-2 py-0.5 rounded-md bg-blue-50 text-blue-700 font-bold text-[11px]">
                          +{danhSachEmailTach.length - 10} email khác...
                        </span>
                      )}
                    </div>
                  </div>
                )}

                <div className="space-y-1.5">
                  <label className="block text-xs font-bold text-slate-700">
                    Ghi chú đợt thêm (tùy chọn)
                  </label>
                  <input
                    type="text"
                    value={ghiChu}
                    onChange={(e) => setGhiChu(e.target.value)}
                    placeholder="VD: Danh sách bổ sung nhóm đồ án..."
                    className="w-full px-3.5 py-2.5 text-xs font-semibold bg-slate-50 border border-slate-200 rounded-xl focus:bg-white focus:border-blue-600 outline-none transition"
                  />
                </div>

                <div className="flex items-center justify-end gap-2 pt-2 border-t border-slate-100">
                  <button
                    type="button"
                    onClick={onDong}
                    className="px-4 py-2.5 text-xs font-bold text-slate-600 hover:bg-slate-100 rounded-xl transition"
                  >
                    Hủy
                  </button>
                  <button
                    type="submit"
                    disabled={dangXuLy || danhSachEmailTach.length === 0}
                    className="px-5 py-2.5 text-xs font-bold text-white bg-blue-600 hover:bg-blue-700 disabled:opacity-50 rounded-xl transition shadow-md shadow-blue-600/20 flex items-center gap-1.5"
                  >
                    {dangXuLy ? 'Đang thêm & gửi thông báo...' : `Thêm ${danhSachEmailTach.length > 0 ? danhSachEmailTach.length : ''} sinh viên vào lớp`}
                  </button>
                </div>
              </form>
            )}

            {/* TAB 2: CHỌN TỪ DANH SÁCH QUẢN LÝ RIÊNG */}
            {tabModal === 'tu_danh_sach_quan_ly' && (
              <div className="space-y-3 overflow-y-auto pr-1">
                <div className="flex items-center justify-between gap-2">
                  <div className="relative flex-1">
                    <Search className="w-4 h-4 text-slate-400 absolute left-3 top-2.5" />
                    <input
                      type="text"
                      placeholder="Tìm theo tên, email sinh viên..."
                      value={tuKhoaQL}
                      onChange={(e) => setTuKhoaQL(e.target.value)}
                      className="w-full pl-9 pr-3 py-2 text-xs font-semibold bg-slate-50 border border-slate-200 rounded-xl focus:bg-white focus:border-blue-600 outline-none transition"
                    />
                  </div>

                  <div className="flex items-center gap-1.5 shrink-0">
                    <button
                      type="button"
                      onClick={handleChonTatCaSVQL}
                      className="px-2.5 py-1.5 text-[11px] font-bold rounded-lg bg-blue-50 text-blue-700 hover:bg-blue-100 border border-blue-200 transition"
                    >
                      Chọn tất cả
                    </button>
                    <button
                      type="button"
                      onClick={handleBoChonTatCaSVQL}
                      className="px-2.5 py-1.5 text-[11px] font-bold rounded-lg bg-slate-100 text-slate-600 hover:bg-slate-200 transition"
                    >
                      Bỏ chọn
                    </button>
                  </div>
                </div>

                {dangTaiDSQL ? (
                  <div className="py-12 text-center text-xs text-slate-500 font-bold">
                    <div className="w-5 h-5 border-2 border-blue-600 border-t-transparent rounded-full animate-spin mx-auto mb-2" />
                    Đang tải danh sách sinh viên quản lý...
                  </div>
                ) : dsQLFiltered.length === 0 ? (
                  <div className="py-10 text-center text-xs text-slate-400 border border-dashed border-slate-200 rounded-2xl">
                    Chưa có sinh viên nào trong danh sách quản lý riêng của bạn.
                  </div>
                ) : (
                  <div className="rounded-2xl border border-slate-200 overflow-hidden max-h-60 overflow-y-auto divide-y divide-slate-100">
                    {dsQLFiltered.map((item) => {
                      const sv = item.sinhVien;
                      const daTrongLop = setSvTrongLop.has(sv?.id) || setSvTrongLop.has(sv?.email?.toLowerCase());
                      const isChecked = sinhVienDuocChonIds.includes(sv?.id);

                      return (
                        <div
                          key={item.id}
                          onClick={() => !daTrongLop && toggleChonSV(sv?.id)}
                          className={`p-3 flex items-center justify-between gap-3 transition select-none ${
                            daTrongLop 
                              ? 'bg-slate-50/70 opacity-60 cursor-not-allowed' 
                              : isChecked 
                              ? 'bg-blue-50/70 cursor-pointer' 
                              : 'hover:bg-slate-50 cursor-pointer'
                          }`}
                        >
                          <div className="flex items-center gap-2.5 min-w-0">
                            <div className={`w-5 h-5 rounded-md flex items-center justify-center shrink-0 transition ${
                              daTrongLop 
                                ? 'bg-slate-200 text-slate-400' 
                                : isChecked 
                                ? 'bg-blue-600 text-white' 
                                : 'border border-slate-300 bg-white'
                            }`}>
                              {(daTrongLop || isChecked) && <Check className="w-3.5 h-3.5 stroke-[3]" />}
                            </div>

                            <div className="min-w-0">
                              <span className="font-bold text-xs text-slate-800 block truncate">{sv?.hoTen}</span>
                              <span className="text-[11px] text-slate-400 font-mono block truncate">{sv?.email}</span>
                            </div>
                          </div>

                          <div>
                            {daTrongLop ? (
                              <span className="px-2 py-0.5 rounded-full bg-slate-200 text-slate-600 font-bold text-[10px]">
                                Đã ở trong lớp
                              </span>
                            ) : isChecked ? (
                              <span className="px-2 py-0.5 rounded-full bg-blue-100 text-blue-700 font-bold text-[10px]">
                                Sẵn sàng thêm
                              </span>
                            ) : null}
                          </div>
                        </div>
                      );
                    })}
                  </div>
                )}

                <div className="flex items-center justify-between pt-2 border-t border-slate-100">
                  <span className="text-xs font-bold text-slate-600">
                    Đã chọn: <strong className="text-blue-600">{sinhVienDuocChonIds.length}</strong> sinh viên
                  </span>

                  <div className="flex items-center gap-2">
                    <button
                      type="button"
                      onClick={onDong}
                      className="px-4 py-2.5 text-xs font-bold text-slate-600 hover:bg-slate-100 rounded-xl transition"
                    >
                      Hủy
                    </button>
                    <button
                      type="button"
                      onClick={handleXacNhanThem}
                      disabled={dangXuLy || sinhVienDuocChonIds.length === 0}
                      className="px-5 py-2.5 text-xs font-bold text-white bg-blue-600 hover:bg-blue-700 disabled:opacity-50 rounded-xl transition shadow-md shadow-blue-600/20"
                    >
                      {dangXuLy ? 'Đang thêm...' : `Thêm ${sinhVienDuocChonIds.length} sinh viên`}
                    </button>
                  </div>
                </div>
              </div>
            )}

            {/* TAB 3: FILE EXCEL */}
            {tabModal === 'file_excel' && (
              <form onSubmit={handleXacNhanThem} className="space-y-4 overflow-y-auto pr-1">
                <div className="flex items-center justify-between pb-1">
                  <span className="text-xs font-bold text-slate-700">
                    Tải lên file danh sách sinh viên (.xlsx, .xls, .csv)
                  </span>
                  <button
                    type="button"
                    onClick={handleTaiFileMau}
                    className="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-xl bg-emerald-50 hover:bg-emerald-100 text-emerald-700 text-xs font-bold border border-emerald-200 transition"
                  >
                    <Download className="w-3.5 h-3.5" />
                    <span>Tải file Excel mẫu</span>
                  </button>
                </div>

                <div
                  onClick={() => fileInputRef.current?.click()}
                  className="border-2 border-dashed border-slate-300 hover:border-emerald-500 bg-slate-50/70 hover:bg-emerald-50/30 rounded-2xl p-6 text-center cursor-pointer transition space-y-2 group"
                >
                  <input
                    ref={fileInputRef}
                    type="file"
                    accept=".xlsx, .xls, .csv"
                    className="hidden"
                    onChange={(e) => xuLyDocFile(e.target.files?.[0])}
                  />
                  <div className="w-12 h-12 rounded-2xl bg-white border border-slate-200 text-emerald-600 flex items-center justify-center mx-auto group-hover:scale-105 transition shadow-2xs">
                    <UploadCloud className="w-6 h-6" />
                  </div>
                  <div>
                    <p className="text-xs font-bold text-slate-700">
                      {fileExcel ? fileExcel.name : 'Nhấn để chọn file Excel hoặc kéo thả vào đây'}
                    </p>
                    <p className="text-[11px] text-slate-400 mt-0.5">
                      Hệ thống tự động quét các cột chứa địa chỉ email sinh viên
                    </p>
                  </div>
                </div>

                {dangDocFile && (
                  <div className="p-3 text-center text-xs text-slate-500 font-bold flex items-center justify-center gap-2">
                    <div className="w-4 h-4 border-2 border-emerald-600 border-t-transparent rounded-full animate-spin" />
                    <span>Đang đọc file...</span>
                  </div>
                )}

                {danhSachTuExcel.length > 0 && (
                  <div className="p-3 bg-emerald-50 border border-emerald-200 rounded-2xl flex items-center justify-between text-xs text-emerald-800 font-bold">
                    <span>✓ Đã nhận diện {danhSachTuExcel.length} email sinh viên từ file</span>
                    <span className="text-[11px] text-emerald-600 font-normal">Sẵn sàng gửi thông báo</span>
                  </div>
                )}

                <div className="flex items-center justify-end gap-2 pt-2 border-t border-slate-100">
                  <button
                    type="button"
                    onClick={onDong}
                    className="px-4 py-2.5 text-xs font-bold text-slate-600 hover:bg-slate-100 rounded-xl transition"
                  >
                    Hủy
                  </button>
                  <button
                    type="submit"
                    disabled={dangXuLy || danhSachTuExcel.length === 0}
                    className="px-5 py-2.5 text-xs font-bold text-white bg-emerald-600 hover:bg-emerald-700 disabled:opacity-50 rounded-xl transition shadow-md shadow-emerald-600/20"
                  >
                    {dangXuLy ? 'Đang thêm & gửi thông báo...' : `Thêm ${danhSachTuExcel.length} sinh viên vào lớp`}
                  </button>
                </div>
              </form>
            )}
          </>
        )}
      </div>
    </div>
  );
};

