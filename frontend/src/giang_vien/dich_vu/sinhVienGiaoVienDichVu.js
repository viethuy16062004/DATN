import api from '../../dung_chung/dich_vu/api';

export const sinhVienGiaoVienDichVu = {
  layDanhSach: async () => {
    const res = await api.get('/giao-vien/sinh-vien-quan-ly');
    return res.data;
  },

  themSinhVien: async (email, ghiChu, lopHocId = null) => {
    const res = await api.post('/giao-vien/sinh-vien-quan-ly', { email, ghiChu, lopHocId });
    return res.data;
  },

  themHangLoat: async (danhSachSinhVien, lopHocId = null) => {
    const res = await api.post('/giao-vien/sinh-vien-quan-ly/hang-loat', { danhSachSinhVien, lopHocId });
    return res.data;
  },

  xoaSinhVien: async (id) => {
    const res = await api.delete(`/giao-vien/sinh-vien-quan-ly/${id}`);
    return res.data;
  },

  timKiemHeThong: async (tuKhoa) => {
    const res = await api.get(`/giao-vien/sinh-vien-quan-ly/tim-kiem-he-thong?q=${encodeURIComponent(tuKhoa || '')}`);
    return res.data;
  }
};
