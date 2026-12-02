/**
 * Xác định danh xưng giảng viên chuẩn xác dựa trên giới tính và tên người dùng
 * @param {Object} nguoiDung - Thông tin người dùng
 * @returns {string} 'Thầy' hoặc 'Cô'
 */
export const layDanhXungGiaoVien = (nguoiDung) => {
  if (!nguoiDung) return 'Thầy';

  // 1. Kiểm tra trực tiếp giới tính đã lưu trong object người dùng
  const gt = nguoiDung.gioiTinh || (typeof window !== 'undefined' ? localStorage.getItem('nguoiDung_gioiTinh') : null);
  if (gt === 'NU' || gt === 'FEMALE') return 'Cô';
  if (gt === 'NAM' || gt === 'MALE') return 'Thầy';

  // 2. Dự phòng thông minh theo tên đệm/tên tiếng Việt nếu chưa kịp cập nhật
  const tenDayDu = (nguoiDung.hoTen || '').toLowerCase().trim();
  const dsTuKhoaNu = ['thị', 'hương', 'hoa', 'hằng', 'nga', 'mai', 'linh', 'trang', 'ngọc', 'lan', 'thảo', 'thu', 'yến', 'diệp', 'dung', 'hà', 'hiền', 'phương'];
  const laNu = dsTuKhoaNu.some(tu => tenDayDu.includes(` ${tu}`) || tenDayDu.startsWith(`${tu} `) || tenDayDu.endsWith(` ${tu}`));
  
  if (laNu) return 'Cô';

  // 3. Mặc định cho giảng viên nam (như TS. Lê Hoàng Nam)
  return 'Thầy';
};

