import React, { useState } from 'react';
import { LogOut, X, AlertTriangle, Loader2 } from 'lucide-react';
import { lopHocDichVu } from '../../dung_chung/dich_vu/lopHocDichVu';
import { dungThongBaoToast } from '../../dung_chung/kho_luu_tru/NguCanhThongBaoToast';

export const ModalXacNhanRoiLop = ({ mo, onDong, lop, onThanhCong }) => {
  const [dangXuLy, setDangXuLy] = useState(false);
  const [loi, setLoi] = useState('');
  const { thongBaoThanhCong } = dungThongBaoToast();

  if (!mo || !lop) return null;

  const handleXacNhanRoiLop = async () => {
    setDangXuLy(true);
    setLoi('');
    try {
      await lopHocDichVu.roiLop(lop.id);
      thongBaoThanhCong(
        'Rời lớp học thành công',
        `Bạn đã rời khỏi lớp học "${lop.tenLop}".`
      );
      if (onThanhCong) {
        onThanhCong();
      }
      onDong();
    } catch (err) {
      console.error('Lỗi khi rời lớp học:', err);
      const thongBaoLoi = err.response?.data?.thongDiep || 
                         err.response?.data?.message || 
                         'Không thể rời khỏi lớp học. Vui lòng thử lại sau.';
      setLoi(thongBaoLoi);
    } finally {
      setDangXuLy(false);
    }
  };

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center bg-slate-900/50 backdrop-blur-xs p-4 animate-in fade-in duration-150 font-sans">
      <div className="w-full max-w-md rounded-3xl bg-white p-6 shadow-2xl space-y-5 animate-in zoom-in-95 duration-150 border border-slate-100 relative">
        {/* Close button */}
        <button
          onClick={onDong}
          disabled={dangXuLy}
          className="absolute top-4 right-4 p-1.5 rounded-xl text-slate-400 hover:text-slate-600 hover:bg-slate-100 transition disabled:opacity-50"
        >
          <X className="w-5 h-5" />
        </button>

        {/* Header Icon */}
        <div className="text-center space-y-2 pt-2">
          <div className="w-14 h-14 rounded-2xl bg-rose-50 text-rose-600 flex items-center justify-center mx-auto shadow-xs border border-rose-100">
            <LogOut className="w-7 h-7" />
          </div>
          <h3 className="text-lg font-black text-slate-900 tracking-tight">
            Xác nhận rời khỏi lớp học?
          </h3>
          <p className="text-xs text-slate-500 max-w-sm mx-auto leading-relaxed">
            Bạn có chắc chắn muốn rời khỏi lớp học{' '}
            <strong className="text-slate-800 font-bold">{lop.tenLop}</strong>?
          </p>
        </div>

        {/* Warning info card */}
        <div className="p-3.5 rounded-2xl bg-amber-50/80 border border-amber-200/80 flex items-start gap-2.5 text-xs text-amber-900 leading-relaxed">
          <AlertTriangle className="w-4 h-4 text-amber-600 shrink-0 mt-0.5" />
          <div>
            Sau khi rời lớp, bạn sẽ <strong>không còn quyền truy cập</strong> vào các bài học, bài tập và tiến độ đánh giá của lớp học này nữa.
          </div>
        </div>

        {/* Error message */}
        {loi && (
          <div className="p-3 text-xs font-semibold text-rose-700 bg-rose-50 border border-rose-200 rounded-xl">
            {loi}
          </div>
        )}

        {/* Footer Actions */}
        <div className="flex items-center justify-end gap-3 pt-2 border-t border-slate-100">
          <button
            type="button"
            onClick={onDong}
            disabled={dangXuLy}
            className="px-4 py-2.5 rounded-xl text-xs sm:text-sm font-bold text-slate-600 hover:bg-slate-100 transition disabled:opacity-50"
          >
            Hủy bỏ
          </button>

          <button
            type="button"
            onClick={handleXacNhanRoiLop}
            disabled={dangXuLy}
            className="px-5 py-2.5 rounded-xl text-xs sm:text-sm font-bold text-white bg-rose-600 hover:bg-rose-700 shadow-md shadow-rose-600/25 transition disabled:opacity-50 flex items-center gap-2 active:scale-95"
          >
            {dangXuLy ? (
              <>
                <Loader2 className="w-4 h-4 animate-spin" />
                <span>Đang xử lý...</span>
              </>
            ) : (
              <>
                <LogOut className="w-4 h-4" />
                <span>Xác nhận rời lớp</span>
              </>
            )}
          </button>
        </div>
      </div>
    </div>
  );
};

export default ModalXacNhanRoiLop;

