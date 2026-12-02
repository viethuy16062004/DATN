import React, { createContext, useContext, useState, useCallback } from 'react';
import { CheckCircle2, AlertCircle, Info, X, Sparkles, Bell } from 'lucide-react';

const NguCanhThongBaoToast = createContext(null);

export const dungThongBaoToast = () => {
  const context = useContext(NguCanhThongBaoToast);
  if (!context) {
    throw new Error('dungThongBaoToast phải được sử dụng bên trong NhaCungCapThongBaoToast');
  }
  return context;
};

export const NhaCungCapThongBaoToast = ({ children }) => {
  const [toasts, setToasts] = useState([]);

  const xoaToast = useCallback((id) => {
    setToasts(prev => prev.filter(t => t.id !== id));
  }, []);

  const themToast = useCallback(({ loai = 'thong_tin', tieuDe, moTa = '', thoiGian = 4500 }) => {
    const id = Date.now() + Math.random();
    const toastMoi = { id, loai, tieuDe, moTa };
    setToasts(prev => [...prev, toastMoi]);

    if (thoiGian > 0) {
      setTimeout(() => {
        xoaToast(id);
      }, thoiGian);
    }
  }, [xoaToast]);

  const thongBaoThanhCong = useCallback((tieuDe, moTa) => {
    themToast({ loai: 'thanh_cong', tieuDe, moTa });
  }, [themToast]);

  const thongBaoLoi = useCallback((tieuDe, moTa) => {
    themToast({ loai: 'loi', tieuDe, moTa });
  }, [themToast]);

  const thongBaoThongTin = useCallback((tieuDe, moTa) => {
    themToast({ loai: 'thong_tin', tieuDe, moTa });
  }, [themToast]);

  return (
    <NguCanhThongBaoToast.Provider value={{ thongBaoThanhCong, thongBaoLoi, thongBaoThongTin, themToast }}>
      {children}

      {/* TOAST CONTAINER FIXED TOP-RIGHT */}
      <div className="fixed top-5 right-5 z-[9999] flex flex-col gap-2.5 max-w-sm w-full pointer-events-none font-sans px-4 sm:px-0">
        {toasts.map((t) => {
          const isThanhCong = t.loai === 'thanh_cong';
          const isLoi = t.loai === 'loi';

          return (
            <div
              key={t.id}
              className={`pointer-events-auto flex items-start gap-3 p-4 rounded-2xl bg-white shadow-xl border transition-all duration-300 animate-in slide-in-from-top-3 fade-in ${
                isThanhCong 
                  ? 'border-emerald-200/90 shadow-emerald-500/10' 
                  : isLoi 
                  ? 'border-rose-200/90 shadow-rose-500/10' 
                  : 'border-blue-200/90 shadow-blue-500/10'
              }`}
            >
              {/* Icon */}
              <div className={`w-9 h-9 rounded-xl flex items-center justify-center shrink-0 ${
                isThanhCong 
                  ? 'bg-emerald-50 text-emerald-600' 
                  : isLoi 
                  ? 'bg-rose-50 text-rose-600' 
                  : 'bg-blue-50 text-blue-600'
              }`}>
                {isThanhCong ? (
                  <CheckCircle2 className="w-5 h-5 stroke-[2.5]" />
                ) : isLoi ? (
                  <AlertCircle className="w-5 h-5 stroke-[2.5]" />
                ) : (
                  <Sparkles className="w-5 h-5" />
                )}
              </div>

              {/* Text content */}
              <div className="flex-1 min-w-0 pt-0.5">
                <h4 className={`text-xs sm:text-sm font-black tracking-tight leading-snug ${
                  isThanhCong ? 'text-emerald-950' : isLoi ? 'text-rose-950' : 'text-slate-900'
                }`}>
                  {t.tieuDe}
                </h4>
                {t.moTa && (
                  <p className="text-xs text-slate-500 leading-relaxed mt-0.5">
                    {t.moTa}
                  </p>
                )}
              </div>

              {/* Close Button */}
              <button
                onClick={() => xoaToast(t.id)}
                className="p-1 rounded-lg text-slate-400 hover:text-slate-600 hover:bg-slate-100 transition shrink-0"
              >
                <X className="w-4 h-4" />
              </button>
            </div>
          );
        })}
      </div>
    </NguCanhThongBaoToast.Provider>
  );
};

export default NhaCungCapThongBaoToast;

