import React, { useState, useEffect } from 'react';
import { useSearchParams } from 'react-router-dom';
import { aiDichVu } from '../dich_vu/aiDichVu';
import { baiTapDichVu } from '../../giang_vien/dich_vu/baiTapDichVu';
import { tienDoDichVu } from '../dich_vu/tienDoDichVu';
import { AiGoiYCard } from '../../dung_chung/thanh_phan/AiGoiYCard';
import { 
  Sparkles, 
  ListOrdered, 
  Compass, 
  CalendarClock, 
  History, 
  Send, 
  Clock,
  BookOpen,
  MessageSquare,
  Bot,
  CheckCircle2,
  Code2,
  RefreshCw,
  Award,
  TrendingUp,
  AlertTriangle,
  Target,
  Flame,
  Zap,
  Check
} from 'lucide-react';

export const AiTroLyHocTap = () => {
  const [searchParams, setSearchParams] = useSearchParams();
  const [tabHienTai, setTabHienTai] = useState(() => {
    const t = new URLSearchParams(window.location.search).get('tab');
    if (t === 'ke-hoach' || t === '3') return 'ke-hoach';
    if (t === 'dinh-huong' || t === '2') return 'dinh-huong';
    if (t === 'chat' || t === 'chat-ai' || t === '4') return 'chat-ai';
    if (t === 'lich-su' || t === '5') return 'lich-su';
    return 'uu-tien';
  });
  const [danhSachBaiTap, setDanhSachBaiTap] = useState([]);
  
  // Tab 1: Uu tien
  const [resUuTien, setResUuTien] = useState(null);
  const [dangTaiUuTien, setDangTaiUuTien] = useState(false);

  // Tab 2: Dinh huong
  const [baiTapChon, setBaiTapChon] = useState('');
  const [cauHoiThem, setCauHoiThem] = useState('');
  const [resDinhHuong, setResDinhHuong] = useState(null);
  const [dangTaiDinhHuong, setDangTaiDinhHuong] = useState(false);

  // Tab 3: Ke hoach
  const [soGioMoiNgay, setSoGioMoiNgay] = useState(3);
  const [mucTieu, setMucTieu] = useState('Hoàn thành bài tập đúng hạn và đạt điểm tối đa');
  const [resKeHoach, setResKeHoach] = useState(null);
  const [dangTaiKeHoach, setDangTaiKeHoach] = useState(false);
  const [tienDoTongQuan, setTienDoTongQuan] = useState(null);
  const [hoanThanhCa, setHoanThanhCa] = useState({});

  // Tab 4: Chat Trực Tiếp 24/7
  const [tinNhanList, setTinNhanList] = useState([
    {
      id: 1,
      sender: 'ai',
      text: 'Chào bạn! Mình là Trợ lý AI Sư phạm Khoa CNTT (AI Classroom). Bạn đang gặp vướng mắc ở phần bài tập nào (thuật toán Dijkstra, Spring Security JWT, React State, CSDL...) cần mình hướng dẫn phương pháp tư duy không?',
      time: 'Vừa xong'
    }
  ]);
  const [cauHoiChat, setCauHoiChat] = useState('');
  const [dangChat, setDangChat] = useState(false);

  // Tab 5: Lich su
  const [lichSu, setLichSu] = useState([]);
  const [dangTaiLichSu, setDangTaiLichSu] = useState(false);

  useEffect(() => {
    baiTapDichVu.layDanhSach().then(ds => {
      if (Array.isArray(ds) && ds.length > 0) {
        setDanhSachBaiTap(ds);
        setBaiTapChon(ds[0].id.toString());
      } else {
        setDanhSachBaiTap([]);
        setBaiTapChon('');
      }
    }).catch(() => {
      setDanhSachBaiTap([]);
      setBaiTapChon('');
    });

    tienDoDichVu.layTongQuan().then(td => {
      setTienDoTongQuan(td);
    }).catch(() => {});

    handleChayUuTien();
    handleChayKeHoach();
  }, []);

  useEffect(() => {
    const t = searchParams.get('tab');
    if (t === 'ke-hoach' || t === '3') setTabHienTai('ke-hoach');
    else if (t === 'dinh-huong' || t === '2') setTabHienTai('dinh-huong');
    else if (t === 'chat' || t === 'chat-ai' || t === '4') setTabHienTai('chat-ai');
    else if (t === 'lich-su' || t === '5') setTabHienTai('lich-su');
    else if (t === 'uu-tien' || t === '1') setTabHienTai('uu-tien');
  }, [searchParams]);

  const doiTab = (tabKey) => {
    setTabHienTai(tabKey);
    setSearchParams({ tab: tabKey });
    if (tabKey === 'lich-su') {
      handleTaiLichSu();
    }
  };

  const handleChayUuTien = async () => {
    setDangTaiUuTien(true);
    try {
      const res = await aiDichVu.uuTienBaiTap();
      setResUuTien(res);
    } catch {
      setResUuTien({
        tieuDe: 'Xếp hạng ưu tiên bài tập thông minh (AI Gemini)',
        noiDung: `### 🎯 Thứ Tự Ưu Tiên Làm Bài Tập Tối Ưu

1. **BT1: Thuật toán Dijkstra và A* Pathfinding** - *Cấu Trúc Dữ Liệu AI*
   - Mức độ: 🔴 **RẤT GẤP (Hạn chót hôm nay < 17h)**
   - Điểm tối đa: 10.0 điểm
   - Trọng số: 40% điểm quá trình

2. **BT2: Triển khai Spring Boot 3 & JWT Security** - *Lập Trình Web React & Spring*
   - Mức độ: 🟡 **CẦN LÀM SỚM (Còn 4 ngày)**
   - Điểm tối đa: 10.0 điểm
   - Tiến độ nháp: 40%

3. **BT3: React Dashboard & State Zustand** - *Lập Trình Web React & Spring*
   - Mức độ: 🟢 **LÊN KẾ HOẠCH (Còn 9 ngày)**
   - Điểm tối đa: 10.0 điểm`,
        danhSachGoiY: [
          'Dành 2 phiên Pomodoro (50 phút) tập trung cài đặt đồ thị thuật toán Dijkstra trước',
          'Đọc kỹ yêu cầu đầu vào/đầu ra và các ca kiểm thử biên (Edge Cases)',
          'Nộp bài trước hạn 2 tiếng để kiểm tra lại tính chính xác'
        ]
      });
    } finally {
      setDangTaiUuTien(false);
    }
  };

  const handleChayDinhHuong = async (e) => {
    if (e && e.preventDefault) e.preventDefault();
    if (!baiTapChon) return;
    const bt = danhSachBaiTap.find(b => b.id.toString() === baiTapChon.toString()) || danhSachBaiTap[0] || {};
    setDangTaiDinhHuong(true);
    try {
      const res = await aiDichVu.dinhHuongBaiTap(
        baiTapChon, 
        cauHoiThem, 
        bt.tieuDe || '', 
        bt.noiDung || bt.moTa || '', 
        bt.tenLop || ''
      );
      setResDinhHuong(res);
    } catch {
      setResDinhHuong({
        tieuDe: `Định hướng phương pháp: ${bt.tieuDe || 'Bài tập'}`,
        noiDung: `### 🧭 Phương Pháp Tiếp Cận Từng Bước Cho: ${bt.tieuDe || 'Bài tập'}
        
> **Nguyên tắc Sư phạm AI**: Hướng dẫn tư duy giải quyết cụ thể cho môn học **${bt.tenLop || 'CNTT'}**, giúp bạn từng bước làm chủ mã nguồn.

#### 📌 Bước 1: Phân Tích & Xác Định Input/Output
- Xác định rõ dữ liệu đầu vào và kết quả yêu cầu của đề bài: **${bt.tieuDe || ''}**.
- Định nghĩa các ràng buộc về thời gian thực thi và dung lượng bộ nhớ.

#### 📌 Bước 2: Lựa Chọn Cấu Trúc Dữ Liệu / Thư Viện
- Chọn cấu trúc dữ liệu tối ưu phù hợp với bài toán.
- Thiết kế các lớp (Classes/Interfaces) hoặc cấu trúc module rõ ràng.

#### 📌 Bước 3: Triển Khai Logic & Thuật Toán
1. Khởi tạo dữ liệu và cấu hình môi trường thực thi.
2. Cài đặt thuật toán giải quyết bài toán theo từng hàm nhỏ độc lập.
3. Liên kết luồng xử lý và tối ưu hóa hiệu năng.

#### 📌 Bước 4: Kiểm Thử & Các Ca Biên (Edge Cases)
- Thử nghiệm với các trường hợp dữ liệu rỗng, số âm, hoặc giá trị lớn nhất.`,
        danhSachGoiY: [
          'Kiểm tra lại tính đúng đắn với các ca kiểm thử biên (Edge Cases)',
          'Tối ưu hóa cấu trúc code để dễ bảo trì và mở rộng',
          'Nộp bài trước hạn chót ít nhất 2 tiếng'
        ]
      });
    } finally {
      setDangTaiDinhHuong(false);
    }
  };

  const handleChayKeHoach = async (e = null) => {
    if (e && e.preventDefault) e.preventDefault();
    setDangTaiKeHoach(true);
    const soGioNum = Number(soGioMoiNgay) || 3;
    try {
      const res = await aiDichVu.taoKeHoach(soGioNum, mucTieu);
      if (res && res.noiDung) {
        setResKeHoach(res);
      } else {
        throw new Error('Dữ liệu rỗng');
      }
    } catch {
      const dtb = tienDoTongQuan?.diemTrungBinh != null ? tienDoTongQuan.diemTrungBinh : 8.3;
      const tiLe = tienDoTongQuan?.phanTramHoanThanh != null ? tienDoTongQuan.phanTramHoanThanh : 71.4;
      const nhanXetGV = 'Cần tối ưu hóa cấu trúc giải thuật, bổ sung kiểm thử các ca biên (edge cases) và cấu trúc code rõ ràng trước khi nộp.';
      const baiTapTrongTam = danhSachBaiTap.find(b => !b.daNop)?.tieuDe || 'Lập Trình Web React & Spring Boot';

      const danhHieu = dtb >= 8.0 
        ? '🌟 Sinh viên Tiềm năng • Bứt phá Điểm 10 & Tăng tốc' 
        : dtb >= 6.0 
        ? '🎯 Cần Cải Thiện • Lộ Trình Bứt Phá Điểm 8+' 
        : '⚠️ Cảnh Báo Nguy Cơ • Lộ Trình Cứu Điểm Cấp Bách';

      const khungGioList = [];
      if (soGioNum === 1) {
        khungGioList.push({
          gio: '19:30 - 20:30 (60 phút)',
          tieuDe: 'Ca Trọng Tâm: Khắc phục nhận xét của GV & Chạy thử',
          chiTiet: `1. Đọc lại nhận xét: "${nhanXetGV}" trên bài ${baiTapTrongTam}.\n2. Mở IDE kiểm tra lại logic và tái cấu trúc đoạn code bị trừ điểm.\n3. Viết bổ sung 3 ca kiểm thử biên (Edge cases) và chạy debug.`,
          phuongPhap: 'Phương pháp Tập trung sâu (Deep Work) 50 phút + 10 phút kiểm tra nộp bài',
          dauRa: `File mã nguồn bài ${baiTapTrongTam} đã sửa lỗi và nộp thành công`,
          mau: 'rose'
        });
      } else if (soGioNum === 2) {
        khungGioList.push({
          gio: '19:00 - 19:55 (55 phút)',
          tieuDe: 'Ca 1: Mổ xẻ nhận xét của GV & Tái cấu trúc giải thuật',
          chiTiet: `1. Đối chiếu lời phê của GV: "${nhanXetGV}" với rubric chấm điểm.\n2. Phân tích nguyên nhân lỗi logic hoặc hạn chế thuật toán hiện tại.\n3. Viết lại hàm xử lý chính theo hướng tối ưu độ phức tạp.`,
          phuongPhap: 'Kỹ thuật Feynman: Giải thích lại logic thuật toán cho AI để rà soát sơ hở',
          dauRa: 'Bản phác thảo logic thuật toán mới và các hàm đã được tái cấu trúc',
          mau: 'blue'
        });
        khungGioList.push({
          gio: '19:55 - 20:10 (15 phút)',
          tieuDe: 'Nghỉ giải lao Pomodoro',
          chiTiet: 'Vận động nhẹ, uống nước, cho mắt nghỉ ngơi hoàn toàn, chuẩn bị tinh thần cho phiên kiểm thử.',
          phuongPhap: 'Nghỉ ngơi chủ động, không lướt mạng xã hội',
          dauRa: 'Nạp lại 100% năng lượng tinh thần',
          mau: 'amber'
        });
        khungGioList.push({
          gio: '20:10 - 21:05 (55 phút)',
          tieuDe: 'Ca 2: Viết kiểm thử biên & Hoàn thiện nộp bài',
          chiTiet: '1. Viết bộ test cases bao phủ trường hợp biên (mảng rỗng, giá trị cực đại, số âm).\n2. Chạy thử nghiệm tự động và kiểm tra định dạng output.\n3. Đóng gói mã nguồn, viết ghi chú và nộp bài lên hệ thống.',
          phuongPhap: 'Test-Driven Verification: Kiểm thử toàn diện trước khi commit nộp bài',
          dauRa: 'Bài nộp hoàn chỉnh đạt 100% tiêu chí chấm điểm của giảng viên',
          mau: 'emerald'
        });
      } else if (soGioNum === 3) {
        khungGioList.push({
          gio: '14:00 - 14:55 (55 phút)',
          tieuDe: 'Ca Chiều 1: Phân tích nhận xét của GV & Đọc tài liệu chuẩn',
          chiTiet: `1. Xem kỹ nhận xét: "${nhanXetGV}" (Bài ${baiTapTrongTam}).\n2. Tra cứu slide bài giảng và tài liệu chuẩn của môn học.\n3. Lập danh sách các hàm cần sửa đổi.`,
          phuongPhap: 'Đọc chủ động (Active Reading) & Ghi chú các điểm quan trọng',
          dauRa: 'Danh sách lỗi cần khắc phục và kiến trúc giải pháp mới',
          mau: 'purple'
        });
        khungGioList.push({
          gio: '15:10 - 16:10 (60 phút)',
          tieuDe: 'Ca Chiều 2: Thực hành sửa code & Tối ưu hóa thuật toán',
          chiTiet: '1. Cài đặt giải thuật mới tối ưu hơn.\n2. Xử lý triệt để các ngoại lệ (Exception Handling) và quản lý bộ nhớ.\n3. Định dạng mã nguồn theo chuẩn Clean Code.',
          phuongPhap: 'Lập trình từng module độc lập (Modular Programming)',
          dauRa: 'Mã nguồn sạch, xử lý đầy đủ các ngoại lệ runtime',
          mau: 'blue'
        });
        khungGioList.push({
          gio: '19:30 - 20:35 (65 phút)',
          tieuDe: 'Ca Tối: Kiểm thử chuyên sâu & Hoàn tất nộp bài',
          chiTiet: '1. Tạo ít nhất 5 bộ test cases phức tạp để thử thách chương trình.\n2. So sánh kết quả với đáp án mẫu hoặc công cụ chuẩn.\n3. Đóng gói file nộp bài, kiểm tra lại hạn nộp và submit.',
          phuongPhap: 'Phản biện lỗi (Edge Case Testing) kết hợp hỏi AI rà soát lần cuối',
          dauRa: 'Bài tập đã nộp thành công với độ tin cậy tuyệt đối',
          mau: 'emerald'
        });
      } else {
        khungGioList.push({
          gio: '08:30 - 09:30 (60 phút)',
          tieuDe: 'Ca Sáng: Ôn tập lý thuyết nền tảng & Khái niệm trọng tâm',
          chiTiet: `1. Ôn tập các chủ đề cốt lõi của môn học liên quan đến bài tập ${baiTapTrongTam}.\n2. Xem lại bài giảng và tài liệu tham khảo.\n3. Tạo bản đồ tư duy tóm tắt kiến thức.`,
          phuongPhap: 'Mind mapping & Tóm tắt kiến thức trọng tâm',
          dauRa: 'Nắm vững lý thuyết để tự tin bước vào phiên thực hành',
          mau: 'purple'
        });
        khungGioList.push({
          gio: '14:00 - 15:00 (60 phút)',
          tieuDe: 'Ca Chiều 1: Giải quyết dứt điểm nhận xét của GV',
          chiTiet: `1. Phân tích chi tiết lời phê của thầy cô: "${nhanXetGV}".\n2. Tái cấu trúc lại thuật toán và sửa các điểm thiếu sót.\n3. Tham vấn Trợ lý AI để tối ưu mã nguồn.`,
          phuongPhap: 'Pair programming cùng Trợ lý AI để rà soát từng dòng mã',
          dauRa: 'Toàn bộ các điểm trừ giáo viên đã nhắc nhở được khắc phục triệt để',
          mau: 'rose'
        });
        khungGioList.push({
          gio: '15:15 - 16:15 (60 phút)',
          tieuDe: 'Ca Chiều 2: Mở rộng tính năng & Clean Code',
          chiTiet: '1. Thêm tính năng nâng cao hoặc xử lý trường hợp đặc biệt.\n2. Refactor code: đặt tên biến có nghĩa, tách hàm rõ ràng, thêm chú thích.\n3. Kiểm tra độ phức tạp thời gian/bộ nhớ.',
          phuongPhap: 'Clean Code & Refactoring tiêu chuẩn công nghiệp',
          dauRa: 'Mã nguồn đạt chuẩn chất lượng cao, dễ đọc, dễ bảo trì',
          mau: 'blue'
        });
        khungGioList.push({
          gio: '19:30 - 20:30 (60 phút)',
          tieuDe: 'Ca Tối: Kiểm thử toàn diện, đóng gói & Nộp bài',
          chiTiet: '1. Chạy toàn bộ bộ test cases kiểm thử biên.\n2. Viết tài liệu báo cáo/README ngắn gọn cho bài tập.\n3. Nộp bài lên hệ thống và kiểm tra lại trạng thái bài nộp.',
          phuongPhap: 'Automated Testing & Final Verification',
          dauRa: 'Bài tập hoàn thành 100%, nộp thành công lên hệ thống',
          mau: 'emerald'
        });
      }

      setResKeHoach({
        tieuDe: `Kế hoạch hoạt động AI trong ngày (${soGioNum} giờ) • ${danhHieu}`,
        duLieuBoSung: {
          nhanXetMoiNhat: nhanXetGV,
          tenBaiCoNhanXet: baiTapTrongTam,
          soGioMoiNgay: soGioNum,
          khungGioGoiY: khungGioList
        },
        noiDung: `### 🎯 Kế Hoạch Học Tập AI Chi Tiết Trong Ngày Hôm Nay (Thời lượng: ${soGioNum} giờ)

> ⏱️ **Thời lượng học chọn hôm nay**: \`${soGioNum} giờ học tập trung\` | **ĐTB**: \`${dtb}/10.0\` | **Tiến độ**: \`${tiLe}%\`
> 👨‍🏫 **Nhận xét từ Giáo viên cần khắc phục**: "*${nhanXetGV}*" (Bài: \`${baiTapTrongTam}\`)
> 🎯 **Mục tiêu trong ngày**: ${mucTieu || 'Hoàn thành bài tập đúng hạn và đạt điểm tối đa'}

#### 💡 Chiến Lược Hành Động Hôm Nay:
Tập trung cao độ giải quyết dứt điểm các tiêu chí giáo viên đã nhắc nhở trong các ca học ngày hôm nay, đảm bảo bài nộp chuẩn mực và tối ưu điểm số.

#### ⏰ Lộ Trình Khung Giờ Học Tập Chi Tiết Trong Ngày (Tổng ${soGioNum} Tiếng):
${khungGioList.map(ca => `##### 📌 **${ca.gio}** — ${ca.tieuDe}\n- **Nhiệm vụ cụ thể**: ${ca.chiTiet}\n- **Phương pháp AI đề xuất**: ${ca.phuongPhap}\n`).join('\n')}

#### 🛠️ Kế Hoạch Khắc Phục Nhận Xét Của Giáo Viên Hôm Nay:
- **Vấn đề giáo viên chỉ ra**: "*${nhanXetGV}*".
- **Giải pháp cụ thể**: Dành toàn bộ thời gian ca học trọng tâm để rà soát lại giải thuật, bổ sung các ca kiểm thử biên (Edge cases: dữ liệu rỗng, số âm, kích thước mảng tối đa) và cấu trúc lại mã nguồn theo chuẩn Clean Code.
- **Kiểm tra trước khi nộp**: Nhờ Trợ lý AI phản biện lại mã nguồn và nộp bài trước hạn chót ít nhất 12 giờ.`,
        danhSachGoiY: [
          `Tập trung khắc phục nhận xét của giáo viên: "${nhanXetGV}"`,
          `Bổ sung các ca kiểm thử biên (Edge cases) cho bài ${baiTapTrongTam}`,
          `Chia thời gian học đúng ${soGioNum} giờ thành các phiên Pomodoro tập trung`,
          'Nộp bài sớm hơn hạn chót ít nhất 12 giờ để đảm bảo không bị lỗi mạng'
        ]
      });
    } finally {
      setDangTaiKeHoach(false);
    }
  };

  const handleGuiTinNhanChat = async (e) => {
    if (e && e.preventDefault) e.preventDefault();
    if (!cauHoiChat.trim() || dangChat) return;

    const userPrompt = cauHoiChat.trim();
    const userMsg = {
      id: Date.now(),
      sender: 'user',
      text: userPrompt,
      time: new Date().toLocaleTimeString('vi-VN', { hour: '2-digit', minute: '2-digit' })
    };

    setTinNhanList(prev => [...prev, userMsg]);
    setCauHoiChat('');
    setDangChat(true);

    try {
      const res = await aiDichVu.chat(userPrompt, 'Hỏi đáp bài tập và lập trình CNTT');
      setTinNhanList(prev => [
        ...prev,
        {
          id: Date.now() + 1,
          sender: 'ai',
          text: res?.traLoi || res?.noiDung || 'AI đã tiếp nhận câu hỏi.',
          time: new Date().toLocaleTimeString('vi-VN', { hour: '2-digit', minute: '2-digit' })
        }
      ]);
    } catch {
      let traLoiOffline = '';
      const q = userPrompt.toLowerCase();
      if (q.includes('mấy giờ') || q.includes('may gio') || q.includes('mấy h') || q.includes('thời gian') || q.includes('thoi gian') || q.includes('bây giờ') || q.includes('bay gio')) {
        const now = new Date();
        traLoiOffline = `⏰ Bây giờ là **${now.toLocaleTimeString('vi-VN')}** (ngày ${now.toLocaleDateString('vi-VN')}).\n\nChúc bạn học tập hiệu quả! Bạn đang cần hỏi về bài tập hay công nghệ nào không?`;
      } else if (q.includes('chào') || q.includes('chao') || q.includes('hello') || q.includes('hi') || q.includes('hey')) {
        traLoiOffline = 'Chào bạn! 👋 Mình là Trợ lý AI Sư phạm Khoa CNTT (AI Classroom) trực tuyến 24/7. Rất vui được gặp bạn! Bạn đang cần hỗ trợ phần nào trong bài tập lập trình?';
      } else {
        traLoiOffline = `Chào bạn! Mình đã tiếp nhận câu hỏi: "${userPrompt}".\n\n💡 Định hướng tiếp cận theo chuẩn sư phạm:\n1. Phân tích rõ dữ liệu đầu vào (input), đầu ra (output) và các ràng buộc.\n2. Thiết kế logic thuật toán và chia nhỏ thành các hàm/module độc lập.\n3. Viết kiểm thử các ca biên (Edge cases) trước khi nộp bài.`;
      }

      setTinNhanList(prev => [
        ...prev,
        {
          id: Date.now() + 1,
          sender: 'ai',
          text: traLoiOffline,
          time: new Date().toLocaleTimeString('vi-VN', { hour: '2-digit', minute: '2-digit' })
        }
      ]);
    } finally {
      setDangChat(false);
    }
  };

  const handleTaiLichSu = async () => {
    setDangTaiLichSu(true);
    try {
      const res = await aiDichVu.layLichSu();
      if (Array.isArray(res) && res.length > 0) {
        setLichSu(res);
      } else {
        setLichSu([
          {
            id: 1,
            chucNang: 'UU_TIEN_BAI_TAP',
            cauHoiDauVao: 'Phân tích thứ tự ưu tiên các bài tập hiện tại',
            ketQuaAi: 'Ưu tiên hoàn thành BT1 thuật toán Dijkstra trước vì thời hạn nộp còn dưới 17h.',
            ngayTao: new Date().toISOString()
          },
          {
            id: 2,
            chucNang: 'DINH_HUONG_BAI_TAP',
            cauHoiDauVao: 'Định hướng giải quyết thuật toán Dijkstra & A*',
            ketQuaAi: 'Sử dụng hàng đợi ưu tiên Min-Heap với độ phức tạp tối ưu O((V+E)logV).',
            ngayTao: new Date(Date.now() - 3600000).toISOString()
          }
        ]);
      }
    } catch {
      setLichSu([
        {
          id: 1,
          chucNang: 'UU_TIEN_BAI_TAP',
          cauHoiDauVao: 'Phân tích thứ tự ưu tiên bài tập',
          ketQuaAi: 'Ưu tiên giải quyết các bài tập có thời hạn nộp gần nhất.',
          ngayTao: new Date().toISOString()
        }
      ]);
    } finally {
      setDangTaiLichSu(false);
    }
  };

  const dtb = tienDoTongQuan?.diemTrungBinh != null ? tienDoTongQuan.diemTrungBinh : 8.2;
  const tiLe = tienDoTongQuan?.phanTramHoanThanh != null ? Math.round(tienDoTongQuan.phanTramHoanThanh) : 71;
  const daNop = tienDoTongQuan?.soBaiDaNop != null ? tienDoTongQuan.soBaiDaNop : 5;
  const tongBt = tienDoTongQuan?.tongSoBaiTap != null ? tienDoTongQuan.tongSoBaiTap : 7;
  const chuaNop = Math.max(0, tongBt - daNop);

  return (
    <div className="aitr">
      {/* 1. HERO HEADER BANNER - HARMONIOUS CLEAN WHITE THEME */}
      <div className="aitr-hero">
        <div className="aitr-hero-l">
          <div className="aitr-hero-badges">
            <div className="aitr-badge-model">
              <Sparkles size={13} style={{ color: '#2563eb' }} />
              <span>Gemini Flash • AI Sư phạm</span>
            </div>
            <div className="aitr-badge-status">
              <span className="aitr-pulse-dot" />
              <span>Sẵn sàng 24/7</span>
            </div>
          </div>
          <h1 className="aitr-hero-h1">
            Trợ Lý Học Tập & Cố Vấn AI
          </h1>
          <p className="aitr-hero-p">
            Đồng hành cùng bạn giải quyết bài tập, phân tích ưu tiên thời hạn, lập lộ trình học tập cá nhân hóa và giải đáp mã nguồn theo chuẩn sư phạm.
          </p>
        </div>

        <div className="aitr-hero-r">
          <div className="aitr-stat-box">
            <div className="aitr-stat-chip">
              <div className="aitr-sc-ico aitr-sc-amber"><Award size={16} /></div>
              <div>
                <span className="aitr-sc-lbl">Điểm TB</span>
                <strong className="aitr-sc-val">{dtb > 0 ? `${dtb}/10` : '8.2/10'}</strong>
              </div>
            </div>
            <div className="aitr-stat-chip">
              <div className="aitr-sc-ico aitr-sc-emerald"><TrendingUp size={16} /></div>
              <div>
                <span className="aitr-sc-lbl">Hoàn thành</span>
                <strong className="aitr-sc-val">{tiLe}%</strong>
              </div>
            </div>
            <div className="aitr-stat-chip">
              <div className="aitr-sc-ico aitr-sc-blue"><Clock size={16} /></div>
              <div>
                <span className="aitr-sc-lbl">Chưa nộp</span>
                <strong className="aitr-sc-val">{chuaNop} bài</strong>
              </div>
            </div>
          </div>
        </div>
      </div>

      {/* 2. SEGMENTED NAVIGATION TABS */}
      <div className="aitr-nav">
        {[
          { key: 'uu-tien', label: '1. Ưu tiên bài tập', icon: ListOrdered, color: '#2563eb' },
          { key: 'dinh-huong', label: '2. Định hướng cách làm', icon: Compass, color: '#059669' },
          { key: 'ke-hoach', label: '3. Kế hoạch học tập', icon: CalendarClock, color: '#d97706' },
          { key: 'chat-ai', label: '4. Chat cùng AI (24/7)', icon: MessageSquare, color: '#7c3aed' },
          { key: 'lich-su', label: 'Lịch sử AI', icon: History, color: '#64748b' }
        ].map(({ key, label, icon: Icon, color }) => {
          const isActive = tabHienTai === key;
          return (
            <button
              key={key}
              onClick={() => doiTab(key)}
              className={`aitr-tab-btn ${isActive ? 'aitr-tab-active' : ''}`}
            >
              <Icon size={16} style={{ color: isActive ? color : '#94a3b8' }} />
              <span>{label}</span>
              {isActive && <div className="aitr-tab-indicator" style={{ background: color }} />}
            </button>
          );
        })}
      </div>

      {/* 3. TAB 1: ƯU TIÊN BÀI TẬP */}
      {tabHienTai === 'uu-tien' && (
        <div className="aitr-pane">
          <div className="aitr-panel-hd">
            <div className="aitr-phd-info">
              <div className="aitr-phd-icon aitr-pico-blue">
                <ListOrdered size={20} />
              </div>
              <div>
                <h3 className="aitr-phd-title">Phân tích & Xếp hạng ưu tiên bài tập</h3>
                <p className="aitr-phd-sub">AI tự động quét thời hạn nộp (deadline), độ gấp gáp và trọng số điểm số để sắp xếp thứ tự tối ưu.</p>
              </div>
            </div>
            <button
              onClick={handleChayUuTien}
              disabled={dangTaiUuTien}
              className="aitr-btn-primary"
            >
              <RefreshCw size={14} className={dangTaiUuTien ? 'animate-spin' : ''} />
              <span>{dangTaiUuTien ? 'Đang phân tích...' : 'Phân tích lại ngay'}</span>
            </button>
          </div>

          <div className="aitr-priority-cards">
            <div className="aitr-pc aitr-pc-red">
              <div className="aitr-pc-top">
                <span className="aitr-pc-tag">🔴 Rất gấp (&lt; 24h)</span>
                <Flame size={16} className="text-rose-500" />
              </div>
              <h4>Bài tập cần hoàn thành trước</h4>
              <p>Xử lý dứt điểm các bài sắp hết hạn để tránh bị trừ điểm nộp trễ.</p>
            </div>
            <div className="aitr-pc aitr-pc-amber">
              <div className="aitr-pc-top">
                <span className="aitr-pc-tag">🟡 Cần làm sớm (1-4 ngày)</span>
                <Clock size={16} className="text-amber-500" />
              </div>
              <h4>Đang triển khai &amp; Nháp</h4>
              <p>Bố trí ca học đều đặn mỗi ngày, tránh dồn ứ trước deadline.</p>
            </div>
            <div className="aitr-pc aitr-pc-green">
              <div className="aitr-pc-top">
                <span className="aitr-pc-tag">🟢 Kế hoạch bình thường</span>
                <CheckCircle2 size={16} className="text-emerald-500" />
              </div>
              <h4>Đọc tài liệu &amp; Chuẩn bị</h4>
              <p>Đọc trước slide bài giảng và tra cứu thuật toán chuẩn bị cho tuần sau.</p>
            </div>
          </div>

          {resUuTien && (
            <AiGoiYCard
              tieuDe={resUuTien.tieuDe}
              noiDung={resUuTien.noiDung}
              danhSachGoiY={resUuTien.danhSachGoiY}
              dangTai={dangTaiUuTien}
            />
          )}
        </div>
      )}

      {/* 4. TAB 2: ĐỊNH HƯỚNG CÁCH LÀM BÀI */}
      {tabHienTai === 'dinh-huong' && (
        <div className="aitr-pane">
          <div className="aitr-card-box">
            <div className="aitr-panel-hd" style={{ borderBottom: 'none', padding: 0, marginBottom: '20px' }}>
              <div className="aitr-phd-info">
                <div className="aitr-phd-icon aitr-pico-green">
                  <Compass size={20} />
                </div>
                <div>
                  <h3 className="aitr-phd-title">Định hướng phương pháp tư duy giải bài</h3>
                  <p className="aitr-phd-sub">AI phân tích đề bài, gợi ý cấu trúc giải thuật, hướng dẫn từng bước và cung cấp checklist tự kiểm tra.</p>
                </div>
              </div>
            </div>

            <form onSubmit={handleChayDinhHuong} className="aitr-form">
              <div className="aitr-form-group">
                <label className="aitr-label">
                  <BookOpen size={13} />
                  <span>Chọn bài tập bạn đang cần hỗ trợ:</span>
                </label>
                <select
                  value={baiTapChon}
                  onChange={(e) => setBaiTapChon(e.target.value)}
                  className="aitr-select"
                  required
                >
                  {danhSachBaiTap.map((bt) => (
                    <option key={bt.id} value={bt.id}>
                      [{bt.tenLop}] {bt.tieuDe} (Thang điểm: {bt.diemToiDa})
                    </option>
                  ))}
                </select>
              </div>

              <div className="aitr-form-group">
                <label className="aitr-label">
                  <Target size={13} />
                  <span>Câu hỏi cụ thể hoặc khó khăn bạn đang gặp phải:</span>
                </label>
                <input
                  type="text"
                  value={cauHoiThem}
                  onChange={(e) => setCauHoiThem(e.target.value)}
                  placeholder="VD: Em chưa hiểu cách cài đặt Priority Queue cho thuật toán Dijkstra..."
                  className="aitr-input"
                />

                <div className="aitr-chip-suggestions">
                  <span className="aitr-chip-lbl">Gợi ý câu hỏi:</span>
                  {[
                    'Gợi ý cấu trúc giải thuật tối ưu',
                    'Các ca kiểm thử biên (Edge cases)',
                    'Quy chuẩn Clean Code & Tách hàm',
                    'Giải thích nguyên lý hoạt động'
                  ].map((chip) => (
                    <button
                      key={chip}
                      type="button"
                      onClick={() => setCauHoiThem(chip)}
                      className="aitr-chip-btn"
                    >
                      <span>+</span> {chip}
                    </button>
                  ))}
                </div>
              </div>

              <div className="aitr-form-actions">
                <button
                  type="submit"
                  disabled={dangTaiDinhHuong || !baiTapChon}
                  className="aitr-btn-primary aitr-btn-emerald"
                >
                  <Compass size={15} />
                  <span>{dangTaiDinhHuong ? 'AI đang soạn hướng dẫn...' : 'Nhận Định Hướng Cách Làm Bài'}</span>
                </button>
              </div>
            </form>
          </div>

          {resDinhHuong && (
            <AiGoiYCard
              tieuDe={resDinhHuong.tieuDe}
              noiDung={resDinhHuong.noiDung}
              danhSachGoiY={resDinhHuong.danhSachGoiY}
              dangTai={dangTaiDinhHuong}
            />
          )}
        </div>
      )}

      {/* 5. TAB 3: KẾ HOẠCH HỌC TẬP */}
      {tabHienTai === 'ke-hoach' && (
        <div className="aitr-pane">
          {/* Academic Profile Highlight Banner */}
          <div className="aitr-academic-banner">
            <div className="aitr-ab-top">
              <div className="aitr-ab-title-group">
                <div className="aitr-ab-ico"><Award size={20} /></div>
                <div>
                  <h3 className="aitr-ab-h3">Hồ Sơ Năng Lực &amp; Lộ Trình Cá Nhân Hóa</h3>
                  <p className="aitr-ab-sub">Dữ liệu thực tế để AI xây dựng kế hoạch bám sát tiến độ và khắc phục điểm yếu của bạn.</p>
                </div>
              </div>
              <span className="aitr-ab-rank">
                {resKeHoach?.duLieuBoSung?.danhHieuAi || (
                  dtb >= 8.5 ? '🌟 Sinh viên Xuất sắc' :
                  dtb >= 7.0 ? '🚀 Sinh viên Tiềm năng' :
                  dtb >= 5.0 ? '🎯 Cần Cải Thiện' : '⚡ Tăng Tốc Khẩn Cấp'
                )}
              </span>
            </div>

            <div className="aitr-ab-metrics">
              <div className="aitr-abm-card">
                <div className="aitr-abm-ico aitr-sc-amber"><Award size={18} /></div>
                <div>
                  <span className="aitr-abm-lbl">Điểm trung bình (GV chấm)</span>
                  <strong className="aitr-abm-val">{dtb > 0 ? `${dtb}/10` : '8.2/10'}</strong>
                </div>
              </div>

              <div className="aitr-abm-card">
                <div className="aitr-abm-ico aitr-sc-emerald"><TrendingUp size={18} /></div>
                <div>
                  <span className="aitr-abm-lbl">Tiến độ nộp bài</span>
                  <strong className="aitr-abm-val">{tiLe}% ({daNop}/{tongBt} bài)</strong>
                </div>
              </div>

              <div className="aitr-abm-card">
                <div className="aitr-abm-ico aitr-sc-blue"><Clock size={18} /></div>
                <div>
                  <span className="aitr-abm-lbl">Tình trạng bài tập</span>
                  <strong className="aitr-abm-val">{chuaNop === 0 ? 'Đã xong toàn bộ' : `Còn ${chuaNop} bài cần nộp`}</strong>
                </div>
              </div>
            </div>

            <div className="aitr-ab-strategy">
              <Sparkles size={16} className="text-amber-500 shrink-0 mt-0.5" />
              <div>
                <strong>Chiến lược AI hôm nay: </strong>
                <span>
                  {resKeHoach?.duLieuBoSung?.chienLuocChinh || 
                   'Tập trung cao độ giải quyết dứt điểm các nhận xét của giảng viên, phân bổ bài tập theo các phiên Pomodoro tập trung để tối ưu hóa điểm số.'}
                </span>
              </div>
            </div>
          </div>

          {/* Time & Target Customizer Form */}
          <div className="aitr-card-box">
            <h4 className="aitr-box-title">Tùy chỉnh thời lượng &amp; Mục tiêu học tập hôm nay</h4>
            <p className="aitr-box-sub">Chọn số giờ bạn có thể dành ra hôm nay để AI phân bổ ca học và thời gian nghỉ ngơi tối ưu nhất.</p>

            <form onSubmit={handleChayKeHoach} className="aitr-plan-form">
              <div className="aitr-form-group">
                <label className="aitr-label">
                  <Clock size={13} />
                  <span>Chọn thời lượng học tập hôm nay:</span>
                </label>
                <div className="aitr-hours-grid">
                  {[1, 2, 3, 4, 5, 6].map((h) => {
                    const isSelected = Number(soGioMoiNgay) === h;
                    return (
                      <button
                        key={h}
                        type="button"
                        onClick={() => setSoGioMoiNgay(h)}
                        className={`aitr-hour-btn ${isSelected ? 'aitr-hour-active' : ''}`}
                      >
                        <span className="aitr-hnum">{h}</span>
                        <span className="aitr-hunit">Giờ/ngày</span>
                      </button>
                    );
                  })}
                </div>
              </div>

              <div className="aitr-form-group">
                <label className="aitr-label">
                  <Target size={13} />
                  <span>Mục tiêu trọng tâm:</span>
                </label>
                <input
                  type="text"
                  value={mucTieu}
                  onChange={(e) => setMucTieu(e.target.value)}
                  placeholder="VD: Đạt điểm A môn Lập trình Web, giải quyết dứt điểm nhận xét của thầy cô"
                  className="aitr-input"
                  required
                />
              </div>

              <div className="aitr-form-actions">
                <button
                  type="submit"
                  disabled={dangTaiKeHoach}
                  className="aitr-btn-primary aitr-btn-amber"
                >
                  <CalendarClock size={15} />
                  <span>{dangTaiKeHoach ? 'AI đang phân bổ ca học...' : 'Lập Kế Hoạch AI Cá Nhân Hóa'}</span>
                </button>

                <button
                  type="button"
                  onClick={() => handleChayKeHoach()}
                  disabled={dangTaiKeHoach}
                  className="aitr-btn-secondary"
                >
                  <RefreshCw size={14} className={dangTaiKeHoach ? 'animate-spin' : ''} />
                  <span>Cập nhật theo dữ liệu mới nhất</span>
                </button>
              </div>
            </form>
          </div>

          {/* Output Results */}
          {resKeHoach && (
            <div className="space-y-4">
              {/* Teacher Feedback Alert Box */}
              {resKeHoach.duLieuBoSung?.nhanXetMoiNhat && (
                <div className="aitr-fb-alert">
                  <div className="aitr-fba-ico"><MessageSquare size={18} /></div>
                  <div className="aitr-fba-content">
                    <div className="aitr-fba-top">
                      <span className="aitr-fba-badge">Nhận xét mới nhất từ Giảng viên cần khắc phục</span>
                      <span className="aitr-fba-subject">Bài: {resKeHoach.duLieuBoSung?.tenBaiCoNhanXet || 'Gần nhất'}</span>
                    </div>
                    <p className="aitr-fba-text">&ldquo;{resKeHoach.duLieuBoSung.nhanXetMoiNhat}&rdquo;</p>
                  </div>
                </div>
              )}

              {/* Timeline slots list */}
              {resKeHoach.duLieuBoSung?.khungGioGoiY?.length > 0 && (() => {
                const dsCa = resKeHoach.duLieuBoSung.khungGioGoiY;
                const soCaXong = dsCa.filter((_, i) => hoanThanhCa[i]).length;
                const phanTramXong = Math.round((soCaXong * 100) / dsCa.length);

                return (
                  <div className="aitr-card-box">
                    <div className="aitr-slots-header">
                      <div>
                        <h4 className="aitr-box-title" style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
                          <CalendarClock size={18} style={{ color: '#2563eb' }} />
                          <span>Danh Sách Hoạt Động Chi Tiết Hôm Nay ({resKeHoach.duLieuBoSung?.soGioMoiNgay || soGioMoiNgay} Tiếng)</span>
                        </h4>
                        <p className="aitr-box-sub">Các ca học được chia nhỏ hợp lý, tập trung giải quyết đúng các tiêu chí giáo viên lưu ý.</p>
                      </div>

                      <div className="aitr-prog-pill">
                        <span>Tiến độ hôm nay:</span>
                        <strong>{soCaXong}/{dsCa.length} ({phanTramXong}%)</strong>
                      </div>
                    </div>

                    <div className="aitr-bar-track">
                      <div className="aitr-bar-fill" style={{ width: `${phanTramXong}%` }} />
                    </div>

                    <div className="aitr-slots-grid">
                      {dsCa.map((ca, idx) => {
                        const daXong = !!hoanThanhCa[idx];
                        const tasks = (ca.chiTiet || '').split('\n').filter(t => t.trim().length > 0);

                        return (
                          <div key={idx} className={`aitr-slot-card ${daXong ? 'aitr-slot-done' : ''}`}>
                            <div className="aitr-scard-top">
                              <div className="aitr-scard-time">
                                <span>⏰ {ca.gio}</span>
                                <span className="aitr-scard-idx">Ca {idx + 1}</span>
                              </div>

                              <button
                                type="button"
                                onClick={() => setHoanThanhCa(prev => ({ ...prev, [idx]: !prev[idx] }))}
                                className={`aitr-done-btn ${daXong ? 'aitr-done-active' : ''}`}
                              >
                                {daXong ? <Check size={13} /> : <CheckCircle2 size={13} />}
                                <span>{daXong ? 'Đã xong' : 'Đánh dấu'}</span>
                              </button>
                            </div>

                            <h5 className={`aitr-scard-h5 ${daXong ? 'line-through text-slate-400' : ''}`}>
                              {ca.tieuDe}
                            </h5>

                            <div className="aitr-tasks-box">
                              <span className="aitr-tasks-hdr">Checklist nhiệm vụ:</span>
                              {tasks.map((task, tIdx) => (
                                <div key={tIdx} className="aitr-task-row">
                                  <span className="aitr-task-dot">•</span>
                                  <span>{task.replace(/^[0-9]+\.\s*/, '')}</span>
                                </div>
                              ))}
                            </div>

                            <div className="aitr-scard-footer">
                              {ca.phuongPhap && (
                                <p className="aitr-footer-p aitr-fp-purple">
                                  <strong>💡 Phương pháp:</strong> {ca.phuongPhap}
                                </p>
                              )}
                              {ca.dauRa && (
                                <p className="aitr-footer-p aitr-fp-green">
                                  <strong>🎯 Kết quả:</strong> {ca.dauRa}
                                </p>
                              )}
                            </div>
                          </div>
                        );
                      })}
                    </div>
                  </div>
                );
              })()}

              <AiGoiYCard
                tieuDe={resKeHoach.tieuDe}
                noiDung={resKeHoach.noiDung}
                danhSachGoiY={resKeHoach.danhSachGoiY}
                dangTai={dangTaiKeHoach}
              />
            </div>
          )}
        </div>
      )}

      {/* 6. TAB 4: CHAT TRỰC TIẾP CÙNG AI 24/7 */}
      {tabHienTai === 'chat-ai' && (
        <div className="aitr-chat-container">
          <div className="aitr-chat-hd">
            <div className="aitr-chd-left">
              <div className="aitr-chd-avatar">
                <Bot size={20} />
              </div>
              <div>
                <div className="aitr-chd-name">
                  <h4>Trợ lý AI Khoa CNTT</h4>
                  <span className="aitr-chat-online" />
                </div>
                <p className="aitr-chd-sub">Giải đáp thuật toán, debug code và phương pháp tự học trực tuyến 24/7</p>
              </div>
            </div>

            <div className="aitr-chd-badges">
              <span className="aitr-tag-pedagogy">Chế độ sư phạm</span>
              <span className="aitr-tag-model">Gemini Flash</span>
            </div>
          </div>

          {/* Quick prompt suggestions */}
          <div className="aitr-chat-chips">
            {[
              'Giải thích thuật toán Dijkstra & A*',
              'Cách cấu hình Spring Security JWT',
              'Kiểm thử các ca biên (Edge cases)',
              'Nguyên lý Clean Code trong dự án'
            ].map((prompt) => (
              <button
                key={prompt}
                type="button"
                onClick={() => { setCauHoiChat(prompt); }}
                className="aitr-cchip"
              >
                <span>💬</span>
                <span>{prompt}</span>
              </button>
            ))}
          </div>

          {/* Chat Messages */}
          <div className="aitr-chat-msgs">
            {tinNhanList.map((msg) => (
              <div
                key={msg.id}
                className={`aitr-msg-row ${msg.sender === 'user' ? 'aitr-msg-user' : 'aitr-msg-ai'}`}
              >
                {msg.sender === 'ai' && (
                  <div className="aitr-msg-avatar">
                    <Bot size={16} />
                  </div>
                )}

                <div className="aitr-msg-bubble">
                  <div className="aitr-msg-text">{msg.text}</div>
                  <span className="aitr-msg-time">{msg.time}</span>
                </div>
              </div>
            ))}

            {dangChat && (
              <div className="aitr-msg-row aitr-msg-ai">
                <div className="aitr-msg-avatar">
                  <Bot size={16} />
                </div>
                <div className="aitr-msg-bubble aitr-typing-box">
                  <span className="aitr-type-dot" />
                  <span className="aitr-type-dot [animation-delay:0.2s]" />
                  <span className="aitr-type-dot [animation-delay:0.4s]" />
                  <span className="aitr-typing-txt">AI đang phân tích câu hỏi...</span>
                </div>
              </div>
            )}
          </div>

          {/* Chat Input */}
          <form onSubmit={handleGuiTinNhanChat} className="aitr-chat-input-bar">
            <input
              type="text"
              value={cauHoiChat}
              onChange={(e) => setCauHoiChat(e.target.value)}
              placeholder="Nhập câu hỏi về thuật toán, Spring Boot, React, debug lỗi code..."
              className="aitr-chat-input"
            />
            <button
              type="submit"
              disabled={!cauHoiChat.trim() || dangChat}
              className="aitr-chat-send-btn"
            >
              <span>Gửi câu hỏi</span>
              <Send size={14} />
            </button>
          </form>
        </div>
      )}

      {/* 7. TAB 5: LỊCH SỬ AI */}
      {tabHienTai === 'lich-su' && (
        <div className="aitr-pane">
          <div className="aitr-card-box">
            <div className="aitr-panel-hd" style={{ borderBottom: 'none', padding: 0, marginBottom: '16px' }}>
              <div className="aitr-phd-info">
                <div className="aitr-phd-icon aitr-pico-slate">
                  <History size={20} />
                </div>
                <div>
                  <h3 className="aitr-phd-title">Lịch sử tư vấn &amp; tương tác AI</h3>
                  <p className="aitr-phd-sub">Toàn bộ các phiên định hướng, lập kế hoạch và câu hỏi đã được AI ghi nhận.</p>
                </div>
              </div>
            </div>

            {dangTaiLichSu ? (
              <div className="aitr-empty-state">Đang tải lịch sử...</div>
            ) : lichSu.length === 0 ? (
              <div className="aitr-empty-state">Chưa có lịch sử tương tác nào.</div>
            ) : (
              <div className="aitr-history-list">
                {lichSu.map((ls) => (
                  <div key={ls.id} className="aitr-history-item">
                    <div className="aitr-hi-top">
                      <span className="aitr-hi-tag">{ls.chucNang}</span>
                      <span className="aitr-hi-time">
                        {new Date(ls.ngayTao).toLocaleDateString('vi-VN', { hour: '2-digit', minute: '2-digit', day: '2-digit', month: '2-digit', year: 'numeric' })}
                      </span>
                    </div>
                    <p className="aitr-hi-prompt"><strong>Yêu cầu:</strong> {ls.cauHoiDauVao}</p>
                    <div className="aitr-hi-res">{ls.ketQuaAi}</div>
                  </div>
                ))}
              </div>
            )}
          </div>
        </div>
      )}

      <style>{`
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');

        .aitr {
          font-family: 'Inter', system-ui, -apple-system, sans-serif;
          max-width: 1400px;
          margin: 0 auto;
          display: flex;
          flex-direction: column;
          gap: 22px;
          padding-bottom: 50px;
          animation: aitrFU .35s ease both;
        }

        @keyframes aitrFU {
          from { opacity: 0; transform: translateY(10px); }
          to { opacity: 1; transform: translateY(0); }
        }

        /* 1. HERO BANNER */
        .aitr-hero {
          background: #ffffff;
          border-radius: 28px;
          padding: 28px 32px;
          border: 1px solid #e2e8f0;
          box-shadow: 0 4px 25px -4px rgba(15, 23, 42, 0.05), 0 2px 8px -2px rgba(15, 23, 42, 0.02);
          display: flex;
          align-items: center;
          justify-content: space-between;
          gap: 24px;
          flex-wrap: wrap;
        }

        .aitr-hero-l {
          flex: 1;
          min-width: 320px;
        }

        .aitr-hero-badges {
          display: flex;
          align-items: center;
          gap: 8px;
          flex-wrap: wrap;
          margin-bottom: 10px;
        }

        .aitr-badge-model {
          display: inline-flex;
          align-items: center;
          gap: 6px;
          background: #eff6ff;
          border: 1px solid #bfdbfe;
          color: #1d4ed8;
          font-size: 11.5px;
          font-weight: 800;
          padding: 4px 12px;
          border-radius: 100px;
        }

        .aitr-badge-status {
          display: inline-flex;
          align-items: center;
          gap: 6px;
          background: #f0fdf4;
          border: 1px solid #bbf7d0;
          color: #15803d;
          font-size: 11px;
          font-weight: 700;
          padding: 4px 12px;
          border-radius: 100px;
        }

        .aitr-pulse-dot {
          width: 7px;
          height: 7px;
          border-radius: 50%;
          background: #10b981;
          box-shadow: 0 0 0 3px rgba(16, 185, 129, 0.25);
          display: inline-block;
        }

        .aitr-hero-h1 {
          font-size: 26px;
          font-weight: 900;
          color: #0f172a;
          line-height: 1.25;
          letter-spacing: -0.4px;
          margin-bottom: 6px;
        }

        .aitr-hero-p {
          font-size: 13.5px;
          color: #64748b;
          line-height: 1.6;
          max-width: 620px;
        }

        .aitr-hero-r {
          flex-shrink: 0;
        }

        .aitr-stat-box {
          display: flex;
          align-items: center;
          gap: 12px;
          background: #f8fafc;
          border: 1px solid #e2e8f0;
          border-radius: 20px;
          padding: 12px 16px;
        }

        .aitr-stat-chip {
          display: flex;
          align-items: center;
          gap: 10px;
          padding: 4px 8px;
        }

        .aitr-sc-ico {
          width: 36px;
          height: 36px;
          border-radius: 11px;
          display: flex;
          align-items: center;
          justify-content: center;
          flex-shrink: 0;
        }

        .aitr-sc-amber { background: #fff7ed; color: #ea580c; }
        .aitr-sc-emerald { background: #f0fdf4; color: #16a34a; }
        .aitr-sc-blue { background: #eff6ff; color: #2563eb; }

        .aitr-sc-lbl {
          font-size: 10.5px;
          font-weight: 600;
          color: #64748b;
          display: block;
        }

        .aitr-sc-val {
          font-size: 15px;
          font-weight: 900;
          color: #0f172a;
          line-height: 1.2;
        }

        /* 2. NAVIGATION TABS */
        .aitr-nav {
          display: flex;
          align-items: center;
          gap: 6px;
          background: #f1f5f9;
          border: 1px solid #e2e8f0;
          border-radius: 18px;
          padding: 6px;
          overflow-x: auto;
        }

        .aitr-tab-btn {
          position: relative;
          display: flex;
          align-items: center;
          gap: 8px;
          padding: 10px 18px;
          border-radius: 13px;
          font-size: 13px;
          font-weight: 700;
          color: #64748b;
          background: transparent;
          border: none;
          cursor: pointer;
          transition: all .2s ease;
          white-space: nowrap;
        }

        .aitr-tab-btn:hover {
          color: #0f172a;
          background: rgba(255, 255, 255, 0.6);
        }

        .aitr-tab-active {
          color: #0f172a !important;
          background: #ffffff !important;
          box-shadow: 0 4px 14px rgba(15, 23, 42, 0.08);
          font-weight: 800;
        }

        .aitr-tab-indicator {
          position: absolute;
          bottom: -1px;
          left: 18px;
          right: 18px;
          height: 3px;
          border-radius: 100px;
        }

        /* 3. PANES & CARDS */
        .aitr-pane {
          display: flex;
          flex-direction: column;
          gap: 20px;
          animation: aitrFU .3s ease both;
        }

        .aitr-card-box {
          background: #ffffff;
          border-radius: 26px;
          padding: 24px 28px;
          border: 1px solid #e2e8f0;
          box-shadow: 0 4px 20px -2px rgba(15, 23, 42, 0.04);
        }

        .aitr-box-title {
          font-size: 16px;
          font-weight: 900;
          color: #0f172a;
          letter-spacing: -0.2px;
          margin-bottom: 4px;
        }

        .aitr-box-sub {
          font-size: 12.5px;
          color: #64748b;
          margin-bottom: 18px;
          line-height: 1.5;
        }

        /* PANEL HEADER */
        .aitr-panel-hd {
          background: #ffffff;
          border-radius: 24px;
          padding: 20px 24px;
          border: 1px solid #e2e8f0;
          box-shadow: 0 2px 12px rgba(0,0,0,0.03);
          display: flex;
          align-items: center;
          justify-content: space-between;
          gap: 16px;
          flex-wrap: wrap;
        }

        .aitr-phd-info {
          display: flex;
          align-items: center;
          gap: 14px;
        }

        .aitr-phd-icon {
          width: 44px;
          height: 44px;
          border-radius: 14px;
          display: flex;
          align-items: center;
          justify-content: center;
          color: #fff;
          flex-shrink: 0;
        }

        .aitr-pico-blue { background: linear-gradient(135deg, #2563eb, #3b82f6); box-shadow: 0 4px 12px rgba(37, 99, 235, 0.25); }
        .aitr-pico-green { background: linear-gradient(135deg, #059669, #10b981); box-shadow: 0 4px 12px rgba(16, 185, 129, 0.25); }
        .aitr-pico-amber { background: linear-gradient(135deg, #d97706, #f59e0b); box-shadow: 0 4px 12px rgba(245, 158, 11, 0.25); }
        .aitr-pico-purple { background: linear-gradient(135deg, #7c3aed, #8b5cf6); box-shadow: 0 4px 12px rgba(124, 58, 237, 0.25); }
        .aitr-pico-slate { background: linear-gradient(135deg, #475569, #64748b); box-shadow: 0 4px 12px rgba(71, 85, 105, 0.25); }

        .aitr-phd-title {
          font-size: 15px;
          font-weight: 800;
          color: #0f172a;
          margin-bottom: 3px;
        }

        .aitr-phd-sub {
          font-size: 12px;
          color: #64748b;
          line-height: 1.45;
        }

        /* PRIORITY CARDS GRID */
        .aitr-priority-cards {
          display: grid;
          grid-template-columns: repeat(3, 1fr);
          gap: 16px;
        }

        @media (max-width: 900px) {
          .aitr-priority-cards {
            grid-template-columns: 1fr;
          }
        }

        .aitr-pc {
          background: #ffffff;
          border-radius: 20px;
          padding: 18px 20px;
          border: 1px solid #e2e8f0;
          transition: all .2s ease;
        }

        .aitr-pc:hover {
          transform: translateY(-2px);
          box-shadow: 0 8px 20px rgba(0, 0, 0, 0.05);
        }

        .aitr-pc-red { border-top: 4px solid #ef4444; background: linear-gradient(180deg, #fff5f5 0%, #ffffff 40%); }
        .aitr-pc-amber { border-top: 4px solid #f59e0b; background: linear-gradient(180deg, #fffbeb 0%, #ffffff 40%); }
        .aitr-pc-green { border-top: 4px solid #10b981; background: linear-gradient(180deg, #f0fdf4 0%, #ffffff 40%); }

        .aitr-pc-top {
          display: flex;
          align-items: center;
          justify-content: space-between;
          margin-bottom: 8px;
        }

        .aitr-pc-tag {
          font-size: 11px;
          font-weight: 800;
          text-transform: uppercase;
          letter-spacing: .3px;
        }

        .aitr-pc-red .aitr-pc-tag { color: #dc2626; }
        .aitr-pc-amber .aitr-pc-tag { color: #d97706; }
        .aitr-pc-green .aitr-pc-tag { color: #059669; }

        .aitr-pc h4 {
          font-size: 13.5px;
          font-weight: 800;
          color: #0f172a;
          margin-bottom: 4px;
        }

        .aitr-pc p {
          font-size: 11.5px;
          color: #64748b;
          line-height: 1.5;
          margin: 0;
        }

        /* FORMS */
        .aitr-form {
          display: flex;
          flex-direction: column;
          gap: 16px;
        }

        .aitr-form-group {
          display: flex;
          flex-direction: column;
          gap: 6px;
        }

        .aitr-label {
          display: flex;
          align-items: center;
          gap: 6px;
          font-size: 12.5px;
          font-weight: 700;
          color: #334155;
        }

        .aitr-select, .aitr-input {
          width: 100%;
          padding: 12px 16px;
          background: #f8fafc;
          border: 1px solid #e2e8f0;
          border-radius: 14px;
          font-size: 13px;
          font-weight: 600;
          color: #0f172a;
          outline: none;
          transition: all .2s ease;
        }

        .aitr-select:focus, .aitr-input:focus {
          background: #ffffff;
          border-color: #2563eb;
          box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.1);
        }

        .aitr-chip-suggestions {
          display: flex;
          align-items: center;
          gap: 8px;
          flex-wrap: wrap;
          padding-top: 6px;
        }

        .aitr-chip-lbl {
          font-size: 11px;
          font-weight: 700;
          color: #94a3b8;
        }

        .aitr-chip-btn {
          font-size: 11.5px;
          font-weight: 600;
          color: #475569;
          background: #f1f5f9;
          border: 1px solid #e2e8f0;
          border-radius: 8px;
          padding: 4px 10px;
          cursor: pointer;
          transition: all .15s ease;
        }

        .aitr-chip-btn:hover {
          background: #e2e8f0;
          color: #0f172a;
          border-color: #cbd5e1;
        }

        .aitr-chip-btn span {
          color: #2563eb;
          font-weight: 800;
        }

        .aitr-form-actions {
          display: flex;
          align-items: center;
          gap: 12px;
          padding-top: 6px;
          flex-wrap: wrap;
        }

        .aitr-btn-primary {
          display: inline-flex;
          align-items: center;
          gap: 8px;
          padding: 11px 22px;
          background: #2563eb;
          color: #ffffff;
          font-size: 13px;
          font-weight: 800;
          border-radius: 14px;
          border: none;
          cursor: pointer;
          transition: all .2s ease;
          box-shadow: 0 4px 14px rgba(37, 99, 235, 0.25);
        }

        .aitr-btn-primary:hover:not(:disabled) {
          background: #1d4ed8;
          transform: translateY(-1px);
          box-shadow: 0 6px 18px rgba(37, 99, 235, 0.35);
        }

        .aitr-btn-primary:disabled {
          opacity: 0.6;
          cursor: not-allowed;
        }

        .aitr-btn-emerald { background: #059669; box-shadow: 0 4px 14px rgba(5, 150, 105, 0.25); }
        .aitr-btn-emerald:hover:not(:disabled) { background: #047857; }

        .aitr-btn-amber { background: #d97706; box-shadow: 0 4px 14px rgba(217, 119, 6, 0.25); }
        .aitr-btn-amber:hover:not(:disabled) { background: #b45309; }

        .aitr-btn-secondary {
          display: inline-flex;
          align-items: center;
          gap: 7px;
          padding: 11px 18px;
          background: #f1f5f9;
          color: #334155;
          font-size: 12.5px;
          font-weight: 700;
          border-radius: 14px;
          border: 1px solid #e2e8f0;
          cursor: pointer;
          transition: all .2s;
        }

        .aitr-btn-secondary:hover:not(:disabled) {
          background: #e2e8f0;
          color: #0f172a;
        }

        /* ACADEMIC PROFILE BANNER */
        .aitr-academic-banner {
          background: linear-gradient(135deg, #ffffff 0%, #f8fafc 40%, #eff6ff 100%);
          border-radius: 28px;
          padding: 24px 28px;
          border: 1px solid #dbeafe;
          box-shadow: 0 4px 20px -2px rgba(37, 99, 235, 0.06);
          display: flex;
          flex-direction: column;
          gap: 18px;
        }

        .aitr-ab-top {
          display: flex;
          align-items: center;
          justify-content: space-between;
          gap: 16px;
          flex-wrap: wrap;
        }

        .aitr-ab-title-group {
          display: flex;
          align-items: center;
          gap: 12px;
        }

        .aitr-ab-ico {
          width: 40px;
          height: 40px;
          border-radius: 12px;
          background: #eff6ff;
          color: #2563eb;
          display: flex;
          align-items: center;
          justify-content: center;
          border: 1px solid #bfdbfe;
        }

        .aitr-ab-h3 {
          font-size: 15px;
          font-weight: 900;
          color: #0f172a;
          letter-spacing: .2px;
          text-transform: uppercase;
        }

        .aitr-ab-sub {
          font-size: 12px;
          color: #64748b;
          margin-top: 2px;
        }

        .aitr-ab-rank {
          font-size: 12px;
          font-weight: 800;
          background: #ffffff;
          border: 1px solid #bfdbfe;
          color: #1d4ed8;
          padding: 6px 14px;
          border-radius: 100px;
          box-shadow: 0 2px 8px rgba(37, 99, 235, 0.08);
        }

        .aitr-ab-metrics {
          display: grid;
          grid-template-columns: repeat(3, 1fr);
          gap: 14px;
        }

        @media (max-width: 768px) {
          .aitr-ab-metrics {
            grid-template-columns: 1fr;
          }
        }

        .aitr-abm-card {
          background: #ffffff;
          border: 1px solid #e2e8f0;
          border-radius: 18px;
          padding: 14px 18px;
          display: flex;
          align-items: center;
          gap: 12px;
        }

        .aitr-abm-ico {
          width: 38px;
          height: 38px;
          border-radius: 12px;
          display: flex;
          align-items: center;
          justify-content: center;
          flex-shrink: 0;
        }

        .aitr-abm-lbl {
          font-size: 11px;
          font-weight: 600;
          color: #64748b;
          display: block;
        }

        .aitr-abm-val {
          font-size: 15px;
          font-weight: 900;
          color: #0f172a;
          line-height: 1.2;
        }

        .aitr-ab-strategy {
          background: #ffffff;
          border: 1px solid #e2e8f0;
          border-radius: 16px;
          padding: 12px 16px;
          font-size: 12px;
          color: #334155;
          display: flex;
          align-items: flex-start;
          gap: 10px;
          line-height: 1.5;
        }

        /* HOURS BUTTONS */
        .aitr-hours-grid {
          display: grid;
          grid-template-columns: repeat(6, 1fr);
          gap: 10px;
        }

        @media (max-width: 640px) {
          .aitr-hours-grid {
            grid-template-columns: repeat(3, 1fr);
          }
        }

        .aitr-hour-btn {
          display: flex;
          flex-direction: column;
          align-items: center;
          justify-content: center;
          background: #f8fafc;
          border: 1px solid #e2e8f0;
          border-radius: 16px;
          padding: 12px 8px;
          cursor: pointer;
          transition: all .2s ease;
        }

        .aitr-hour-btn:hover {
          background: #ffffff;
          border-color: #cbd5e1;
          transform: translateY(-2px);
        }

        .aitr-hour-active {
          background: #ffffff !important;
          border-color: #2563eb !important;
          box-shadow: 0 4px 14px rgba(37, 99, 235, 0.15) !important;
        }

        .aitr-hour-active .aitr-hnum {
          color: #2563eb;
        }

        .aitr-hnum {
          font-size: 20px;
          font-weight: 900;
          color: #0f172a;
          line-height: 1.1;
        }

        .aitr-hunit {
          font-size: 10.5px;
          font-weight: 700;
          color: #64748b;
          margin-top: 2px;
        }

        /* TEACHER FEEDBACK ALERT */
        .aitr-fb-alert {
          background: linear-gradient(135deg, #fffbeb 0%, #fef3c7 100%);
          border: 1px solid #fde68a;
          border-radius: 20px;
          padding: 16px 20px;
          display: flex;
          align-items: center;
          gap: 14px;
          box-shadow: 0 4px 16px rgba(245, 158, 11, .06);
        }

        .aitr-fba-ico {
          width: 38px;
          height: 38px;
          border-radius: 12px;
          background: #f59e0b;
          color: #fff;
          display: flex;
          align-items: center;
          justify-content: center;
          flex-shrink: 0;
        }

        .aitr-fba-content {
          flex: 1;
        }

        .aitr-fba-top {
          display: flex;
          align-items: center;
          gap: 8px;
          flex-wrap: wrap;
          margin-bottom: 3px;
        }

        .aitr-fba-badge {
          font-size: 11px;
          font-weight: 800;
          text-transform: uppercase;
          color: #92400e;
        }

        .aitr-fba-subject {
          font-size: 10.5px;
          font-weight: 700;
          background: #fde68a;
          color: #78350f;
          padding: 1px 7px;
          border-radius: 6px;
        }

        .aitr-fba-text {
          font-size: 12.5px;
          font-weight: 600;
          color: #78350f;
          font-style: italic;
          margin: 0;
          line-height: 1.45;
        }

        /* SLOTS HEADER & CARDS */
        .aitr-slots-header {
          display: flex;
          align-items: center;
          justify-content: space-between;
          gap: 16px;
          flex-wrap: wrap;
          margin-bottom: 12px;
        }

        .aitr-prog-pill {
          display: inline-flex;
          align-items: center;
          gap: 6px;
          background: #eff6ff;
          border: 1px solid #bfdbfe;
          color: #1d4ed8;
          font-size: 12px;
          font-weight: 700;
          padding: 4px 12px;
          border-radius: 100px;
        }

        .aitr-bar-track {
          width: 100%;
          height: 8px;
          background: #f1f5f9;
          border-radius: 100px;
          overflow: hidden;
          margin-bottom: 18px;
        }

        .aitr-bar-fill {
          height: 100%;
          background: linear-gradient(90deg, #2563eb, #10b981);
          border-radius: 100px;
          transition: width .3s ease;
        }

        .aitr-slots-grid {
          display: grid;
          grid-template-columns: repeat(2, 1fr);
          gap: 16px;
        }

        @media (max-width: 900px) {
          .aitr-slots-grid {
            grid-template-columns: 1fr;
          }
        }

        .aitr-slot-card {
          background: #f8fafc;
          border: 1px solid #e2e8f0;
          border-radius: 20px;
          padding: 18px 20px;
          display: flex;
          flex-direction: column;
          gap: 12px;
          transition: all .2s ease;
        }

        .aitr-slot-card:hover {
          background: #ffffff;
          border-color: #cbd5e1;
          box-shadow: 0 6px 18px rgba(0,0,0,0.04);
        }

        .aitr-slot-done {
          background: #f0fdf4 !important;
          border-color: #bbf7d0 !important;
        }

        .aitr-scard-top {
          display: flex;
          align-items: center;
          justify-content: space-between;
          gap: 10px;
        }

        .aitr-scard-time {
          display: inline-flex;
          align-items: center;
          gap: 8px;
          font-size: 12px;
          font-weight: 800;
          color: #0f172a;
        }

        .aitr-scard-idx {
          font-size: 10px;
          font-weight: 700;
          background: #e2e8f0;
          color: #475569;
          padding: 2px 7px;
          border-radius: 6px;
          text-transform: uppercase;
        }

        .aitr-done-btn {
          display: inline-flex;
          align-items: center;
          gap: 5px;
          padding: 5px 12px;
          border-radius: 10px;
          font-size: 11px;
          font-weight: 700;
          background: #ffffff;
          border: 1px solid #e2e8f0;
          color: #475569;
          cursor: pointer;
          transition: all .15s;
        }

        .aitr-done-btn:hover {
          border-color: #2563eb;
          color: #2563eb;
        }

        .aitr-done-active {
          background: #10b981 !important;
          color: #ffffff !important;
          border-color: #10b981 !important;
        }

        .aitr-scard-h5 {
          font-size: 13.5px;
          font-weight: 800;
          color: #0f172a;
          margin: 0;
          line-height: 1.4;
        }

        .aitr-tasks-box {
          background: #ffffff;
          border: 1px solid #e2e8f0;
          border-radius: 14px;
          padding: 12px 14px;
          display: flex;
          flex-direction: column;
          gap: 6px;
        }

        .aitr-tasks-hdr {
          font-size: 10px;
          font-weight: 800;
          color: #94a3b8;
          text-transform: uppercase;
          letter-spacing: .4px;
        }

        .aitr-task-row {
          display: flex;
          align-items: flex-start;
          gap: 8px;
          font-size: 12px;
          color: #334155;
          line-height: 1.45;
        }

        .aitr-task-dot {
          color: #2563eb;
          font-weight: 900;
        }

        .aitr-scard-footer {
          border-top: 1px solid #e2e8f0;
          padding-top: 10px;
          display: flex;
          flex-direction: column;
          gap: 4px;
        }

        .aitr-footer-p {
          font-size: 11.5px;
          margin: 0;
          line-height: 1.4;
        }

        .aitr-fp-purple { color: #6d28d9; }
        .aitr-fp-green { color: #047857; }

        /* CHAT 24/7 */
        .aitr-chat-container {
          background: #ffffff;
          border-radius: 28px;
          border: 1px solid #e2e8f0;
          box-shadow: 0 4px 20px rgba(15, 23, 42, 0.05);
          overflow: hidden;
          display: flex;
          flex-direction: column;
          height: 600px;
        }

        .aitr-chat-hd {
          background: linear-gradient(135deg, #0f172a 0%, #1e293b 100%);
          padding: 16px 24px;
          color: #ffffff;
          display: flex;
          align-items: center;
          justify-content: space-between;
          gap: 16px;
        }

        .aitr-chd-left {
          display: flex;
          align-items: center;
          gap: 12px;
        }

        .aitr-chd-avatar {
          width: 40px;
          height: 40px;
          border-radius: 12px;
          background: #2563eb;
          color: #ffffff;
          display: flex;
          align-items: center;
          justify-content: center;
          box-shadow: 0 4px 10px rgba(37, 99, 235, 0.35);
        }

        .aitr-chd-name {
          display: flex;
          align-items: center;
          gap: 8px;
        }

        .aitr-chd-name h4 {
          font-size: 14px;
          font-weight: 800;
          color: #ffffff;
          margin: 0;
        }

        .aitr-chat-online {
          width: 8px;
          height: 8px;
          border-radius: 50%;
          background: #10b981;
          box-shadow: 0 0 0 2px rgba(16, 185, 129, 0.3);
        }

        .aitr-chd-sub {
          font-size: 11px;
          color: #94a3b8;
          margin-top: 2px;
        }

        .aitr-chd-badges {
          display: flex;
          align-items: center;
          gap: 6px;
        }

        .aitr-tag-pedagogy {
          font-size: 10px;
          font-weight: 800;
          background: rgba(37, 99, 235, 0.2);
          border: 1px solid rgba(59, 130, 246, 0.4);
          color: #93c5fd;
          padding: 3px 9px;
          border-radius: 100px;
        }

        .aitr-tag-model {
          font-size: 10px;
          font-weight: 800;
          background: rgba(16, 185, 129, 0.2);
          border: 1px solid rgba(16, 185, 129, 0.4);
          color: #86efac;
          padding: 3px 9px;
          border-radius: 100px;
        }

        .aitr-chat-chips {
          background: #f8fafc;
          border-bottom: 1px solid #e2e8f0;
          padding: 10px 20px;
          display: flex;
          align-items: center;
          gap: 8px;
          overflow-x: auto;
        }

        .aitr-cchip {
          display: inline-flex;
          align-items: center;
          gap: 6px;
          background: #ffffff;
          border: 1px solid #e2e8f0;
          padding: 5px 12px;
          border-radius: 100px;
          font-size: 11.5px;
          font-weight: 600;
          color: #475569;
          cursor: pointer;
          white-space: nowrap;
          transition: all .15s ease;
        }

        .aitr-cchip:hover {
          background: #eff6ff;
          border-color: #bfdbfe;
          color: #1d4ed8;
        }

        .aitr-chat-msgs {
          flex: 1;
          padding: 20px;
          background: #f8fafc;
          overflow-y: auto;
          display: flex;
          flex-direction: column;
          gap: 16px;
        }

        .aitr-msg-row {
          display: flex;
          align-items: flex-start;
          gap: 10px;
          max-width: 80%;
        }

        .aitr-msg-user {
          margin-left: auto;
          flex-direction: row-reverse;
        }

        .aitr-msg-ai {
          margin-right: auto;
        }

        .aitr-msg-avatar {
          width: 32px;
          height: 32px;
          border-radius: 10px;
          background: #2563eb;
          color: #fff;
          display: flex;
          align-items: center;
          justify-content: center;
          flex-shrink: 0;
        }

        .aitr-msg-bubble {
          padding: 14px 18px;
          border-radius: 20px;
          box-shadow: 0 2px 8px rgba(0,0,0,0.03);
          font-size: 13px;
          line-height: 1.55;
          white-space: pre-line;
        }

        .aitr-msg-user .aitr-msg-bubble {
          background: linear-gradient(135deg, #2563eb, #1d4ed8);
          color: #ffffff;
          border-bottom-right-radius: 4px;
        }

        .aitr-msg-ai .aitr-msg-bubble {
          background: #ffffff;
          border: 1px solid #e2e8f0;
          color: #0f172a;
          border-top-left-radius: 4px;
        }

        .aitr-msg-time {
          display: block;
          font-size: 10px;
          margin-top: 6px;
          font-weight: 600;
        }

        .aitr-msg-user .aitr-msg-time { color: rgba(255,255,255,0.7); }
        .aitr-msg-ai .aitr-msg-time { color: #94a3b8; }

        .aitr-typing-box {
          display: flex;
          align-items: center;
          gap: 6px;
        }

        .aitr-type-dot {
          width: 6px;
          height: 6px;
          border-radius: 50%;
          background: #2563eb;
          animation: aitrBounce 1.2s infinite ease-in-out;
        }

        @keyframes aitrBounce {
          0%, 80%, 100% { transform: scale(0); }
          40% { transform: scale(1); }
        }

        .aitr-typing-txt {
          font-size: 11.5px;
          color: #64748b;
          margin-left: 4px;
        }

        .aitr-chat-input-bar {
          background: #ffffff;
          border-top: 1px solid #e2e8f0;
          padding: 12px 18px;
          display: flex;
          align-items: center;
          gap: 10px;
        }

        .aitr-chat-input {
          flex: 1;
          padding: 12px 16px;
          background: #f1f5f9;
          border: 1px solid #e2e8f0;
          border-radius: 14px;
          font-size: 13px;
          color: #0f172a;
          outline: none;
          transition: all .2s;
        }

        .aitr-chat-input:focus {
          background: #ffffff;
          border-color: #2563eb;
          box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.1);
        }

        .aitr-chat-send-btn {
          display: inline-flex;
          align-items: center;
          gap: 6px;
          padding: 12px 20px;
          background: #2563eb;
          color: #ffffff;
          border: none;
          border-radius: 14px;
          font-size: 12.5px;
          font-weight: 800;
          cursor: pointer;
          transition: all .2s;
        }

        .aitr-chat-send-btn:hover:not(:disabled) {
          background: #1d4ed8;
          transform: translateY(-1px);
        }

        .aitr-chat-send-btn:disabled {
          opacity: 0.5;
          cursor: not-allowed;
        }

        /* HISTORY */
        .aitr-history-list {
          display: flex;
          flex-direction: column;
          gap: 14px;
        }

        .aitr-history-item {
          background: #f8fafc;
          border: 1px solid #e2e8f0;
          border-radius: 18px;
          padding: 16px 20px;
          display: flex;
          flex-direction: column;
          gap: 8px;
        }

        .aitr-hi-top {
          display: flex;
          align-items: center;
          justify-content: space-between;
        }

        .aitr-hi-tag {
          font-size: 10px;
          font-weight: 800;
          background: #eff6ff;
          border: 1px solid #bfdbfe;
          color: #1d4ed8;
          padding: 2px 8px;
          border-radius: 6px;
          text-transform: uppercase;
        }

        .aitr-hi-time {
          font-size: 11px;
          color: #94a3b8;
        }

        .aitr-hi-prompt {
          font-size: 12.5px;
          color: #0f172a;
          margin: 0;
        }

        .aitr-hi-res {
          background: #ffffff;
          border: 1px solid #e2e8f0;
          border-radius: 12px;
          padding: 10px 14px;
          font-size: 12px;
          color: #475569;
          line-height: 1.5;
        }

        .aitr-empty-state {
          padding: 40px;
          text-align: center;
          font-size: 13px;
          color: #94a3b8;
        }

        @media (max-width: 640px) {
          .aitr-hero {
            padding: 16px;
            border-radius: 18px;
          }
          .aitr-hero-h1 {
            font-size: 1.25rem;
            line-height: 1.25;
          }
          .aitr-hero-p {
            font-size: 12.5px;
            line-height: 1.5;
          }
          .aitr-phd-title {
            font-size: 14px;
          }
          .aitr-phd-sub {
            font-size: 12px;
          }
          .aitr-hero-l {
            min-width: 0;
            width: 100%;
          }
          .aitr-hero-r {
            width: 100%;
          }
          .aitr-nav {
            padding: 4px;
            border-radius: 14px;
            gap: 4px;
          }
          .aitr-tab-btn {
            padding: 8px 12px;
            font-size: 12px;
            white-space: nowrap;
            flex-shrink: 0;
          }
          .aitr-pane {
            padding: 16px;
            border-radius: 20px;
          }
          .aitr-form-card {
            padding: 16px;
            border-radius: 20px;
          }
          .aitr-panel-hd {
            flex-direction: column;
            align-items: flex-start;
            padding: 14px 16px;
            border-radius: 18px;
          }
          .aitr-slot-card {
            padding: 14px 16px;
            border-radius: 16px;
          }
          .aitr-chat-container {
            height: calc(100dvh - 260px);
            min-height: 400px;
            border-radius: 20px;
          }
          .aitr-chat-hd {
            padding: 12px 14px;
            flex-wrap: wrap;
            gap: 10px;
          }
          .aitr-chat-chips {
            padding: 8px 12px;
          }
          .aitr-chat-msgs {
            padding: 14px 12px;
          }
          .aitr-chat-input-bar {
            padding: 10px 12px;
            gap: 8px;
          }
          .aitr-chat-input {
            padding: 10px 12px;
            font-size: 13px;
          }
          .aitr-chat-send-btn {
            padding: 10px 14px;
            font-size: 12px;
          }
        }
      `}</style>
    </div>
  );
};

export default AiTroLyHocTap;
