import React from 'react';
import { Link, useLocation } from 'react-router-dom';
import { dungXacThuc } from '../kho_luu_tru/NguCanhXacThuc';
import {
  Home,
  Users,
  FileText,
  BarChart2,
  Sparkles,
  Plus,
  UserCheck,
  BookOpen,
} from 'lucide-react';

export const ThanhDieuHuongDuoi = () => {
  const { laGiaoVien, laAdmin } = dungXacThuc();
  const location = useLocation();

  const studentTabs = [
    { to: '/sinh-vien', label: 'Trang chủ', icon: Home, exact: true },
    { to: '/sinh-vien/lop-hoc', label: 'Lớp học', icon: Users },
    { to: '/sinh-vien/bai-tap', label: 'Bài tập', icon: FileText },
    { to: '/sinh-vien/tien-do', label: 'Tiến độ', icon: BarChart2 },
    { to: '/sinh-vien/ai-tro-ly', label: 'Gia sư AI', icon: Sparkles },
  ];

  const teacherTabs = [
    { to: '/giao-vien', label: 'Trang chủ', icon: Home, exact: true },
    { to: '/giao-vien/lop-hoc', label: 'Lớp học', icon: Users },
    { to: '/giao-vien/sinh-vien-quan-ly', label: 'Sinh viên', icon: UserCheck },
    { to: '/giao-vien/tao-bai-tap', label: 'Giao bài', icon: Plus },
    { to: '/giao-vien/ai-phan-tich', label: 'AI Lớp', icon: Sparkles },
  ];

  const adminTabs = [
    { to: '/quan-tri', label: 'Tổng quan', icon: Home, exact: true },
    { to: '/quan-tri/nguoi-dung', label: 'Người dùng', icon: Users },
    { to: '/quan-tri/lop-hoc', label: 'Lớp học', icon: BookOpen },
    { to: '/quan-tri/nhat-ky-ai', label: 'Nhật ký AI', icon: Sparkles },
  ];

  const tabs = laAdmin ? adminTabs : laGiaoVien ? teacherTabs : studentTabs;

  return (
    <nav
      aria-label="Điều hướng di động"
      className="lg:hidden fixed bottom-0 inset-x-0 z-30 bg-white/95 backdrop-blur-md border-t border-slate-200/80 shadow-[0_-4px_20px_rgba(15,23,42,0.06)] px-1 py-1.5"
    >
      <div className="grid grid-flow-col auto-cols-fr items-center max-w-lg mx-auto">
        {tabs.map((tab) => {
          const Icon = tab.icon;
          const isActive = tab.exact
            ? location.pathname === tab.to
            : location.pathname.startsWith(tab.to);

          return (
            <Link
              key={tab.to}
              to={tab.to}
              className={`flex flex-col items-center justify-center gap-0.5 py-1 px-1 rounded-xl transition-colors ${
                isActive
                  ? 'text-blue-600'
                  : 'text-slate-500 hover:text-slate-800'
              }`}
            >
              <div
                className={`p-1 rounded-lg transition-colors ${
                  isActive ? 'bg-blue-50' : ''
                }`}
              >
                <Icon className="w-4.5 h-4.5" />
              </div>
              <span
                className={`text-[10px] leading-tight truncate max-w-full ${
                  isActive ? 'font-bold' : 'font-medium'
                }`}
              >
                {tab.label}
              </span>
            </Link>
          );
        })}
      </div>
    </nav>
  );
};

export default ThanhDieuHuongDuoi;

