# -*- coding: utf-8 -*-
"""
Tạo các hình ảnh sơ đồ minh họa kỹ thuật cho Chương 4 (300 DPI, màu sắc chuẩn Design System).
"""
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

plt.rcParams['font.sans-serif'] = 'Arial'
plt.rcParams['axes.unicode_minus'] = False

def tao_hinh_trien_khai_cloud():
    fig, ax = plt.subplots(figsize=(10, 6), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 60)
    ax.axis('off')

    # Cloud boundary
    cloud_box = patches.FancyBboxPatch((3, 3), 94, 54, boxstyle="round,pad=1", ec="#2563eb", fc="#eff6ff", lw=2, linestyle='--')
    ax.add_patch(cloud_box)
    ax.text(50, 54, "KIẾN TRÚC TRIỂN KHAI HẠ TẦNG CLOUD (RAILWAY & CLOUDINARY)", ha="center", va="center", fontsize=13, fontweight='bold', color="#1e40af")

    # Client layer
    client_box = patches.FancyBboxPatch((6, 36), 25, 14, boxstyle="round,pad=0.6", ec="#0284c7", fc="#e0f2fe", lw=1.5)
    ax.add_patch(client_box)
    ax.text(18.5, 45, "WEB CLIENT (REACT VITE)\n& MOBILE (EXPO APK)", ha="center", va="center", fontsize=10, fontweight='bold', color="#0369a1")
    ax.text(18.5, 39, "Host: Vercel / Railway CDN\nPort: 443 (HTTPS)", ha="center", va="center", fontsize=8.5, color="#0f172a")

    # Backend layer
    backend_box = patches.FancyBboxPatch((38, 36), 27, 14, boxstyle="round,pad=0.6", ec="#16a34a", fc="#dcfce7", lw=1.5)
    ax.add_patch(backend_box)
    ax.text(51.5, 45, "BACKEND SPRING BOOT 3\n(JAVA 21 CONTAINER)", ha="center", va="center", fontsize=10, fontweight='bold', color="#15803d")
    ax.text(51.5, 39, "Railway Service\nPort: 8080 (REST API / JWT)", ha="center", va="center", fontsize=8.5, color="#0f172a")

    # AI Gateway layer
    ai_box = patches.FancyBboxPatch((72, 36), 22, 14, boxstyle="round,pad=0.6", ec="#f59e0b", fc="#fef3c7", lw=1.5)
    ax.add_patch(ai_box)
    ax.text(83, 45, "AI GATEWAY\n(NODE.JS / EXPRESS)", ha="center", va="center", fontsize=10, fontweight='bold', color="#b45309")
    ax.text(83, 39, "Port: 5000\nGemini 1.5/3.8 Flash Client", ha="center", va="center", fontsize=8.5, color="#0f172a")

    # Database
    db_box = patches.FancyBboxPatch((38, 9), 27, 14, boxstyle="round,pad=0.6", ec="#7c3aed", fc="#f3e8ff", lw=1.5)
    ax.add_patch(db_box)
    ax.text(51.5, 18, "MYSQL 8.0 CLOUD DATABASE", ha="center", va="center", fontsize=10, fontweight='bold', color="#6d28d9")
    ax.text(51.5, 12, "Railway Managed DB\nPort: 3306 (SSL Encrypted)", ha="center", va="center", fontsize=8.5, color="#0f172a")

    # Cloudinary
    cdn_box = patches.FancyBboxPatch((6, 9), 25, 14, boxstyle="round,pad=0.6", ec="#ea580c", fc="#ffedd5", lw=1.5)
    ax.add_patch(cdn_box)
    ax.text(18.5, 18, "CLOUDINARY CDN MEDIA", ha="center", va="center", fontsize=10, fontweight='bold', color="#c2410c")
    ax.text(18.5, 12, "Tệp đề bài, bài nộp PDF/ZIP\nẢnh đại diện Avatar, Bìa lớp", ha="center", va="center", fontsize=8.5, color="#0f172a")

    # Google Gemini AI Cloud
    gemini_box = patches.FancyBboxPatch((72, 9), 22, 14, boxstyle="round,pad=0.6", ec="#dc2626", fc="#fee2e2", lw=1.5)
    ax.add_patch(gemini_box)
    ax.text(83, 18, "GOOGLE GEMINI AI CLOUD", ha="center", va="center", fontsize=10, fontweight='bold', color="#b91c1c")
    ax.text(83, 12, "REST API Endpoint\nGemini 1.5 / 3.8 Flash", ha="center", va="center", fontsize=8.5, color="#0f172a")

    # Arrows
    arrow_props = dict(facecolor='#475569', edgecolor='#475569', width=1.2, headwidth=6, shrink=0.05)
    ax.annotate("", xy=(38, 43), xytext=(31, 43), arrowprops=arrow_props)
    ax.annotate("", xy=(72, 43), xytext=(65, 43), arrowprops=arrow_props)
    ax.annotate("", xy=(51.5, 23), xytext=(51.5, 36), arrowprops=arrow_props)
    ax.annotate("", xy=(18.5, 23), xytext=(38, 36), arrowprops=arrow_props)
    ax.annotate("", xy=(83, 23), xytext=(83, 36), arrowprops=arrow_props)

    plt.tight_layout()
    plt.savefig("hinh_4_15_trien_khai_cloud.png", dpi=300)
    plt.close()
    print("Tao xong hinh_4_15_trien_khai_cloud.png")

def tao_hinh_danh_gia_ai():
    fig, ax = plt.subplots(figsize=(9, 5), dpi=300)
    categories = ['Đúng cú pháp\n& cấu trúc code', 'Đầy đủ ý\ntheo Rubric', 'Phát hiện\nlỗ hổng logic', 'Lời nhận xét\nsư phạm gợi mở', 'Thời gian phản hồi\n(< 2.5 giây)']
    gemini_flash = [94.5, 91.2, 87.8, 93.0, 96.2]
    benchmark_baseline = [82.0, 78.5, 71.0, 75.0, 68.5]

    x = np.arange(len(categories))
    width = 0.35

    rects1 = ax.bar(x - width/2, gemini_flash, width, label='Google Gemini AI Flash (Hệ thống đề xuất)', color='#2563eb')
    rects2 = ax.bar(x + width/2, benchmark_baseline, width, label='Mô hình quy tắc truyền thống (Baseline)', color='#94a3b8')

    ax.set_ylabel('Độ chính xác / Mức độ hài lòng (%)', fontsize=11, fontweight='bold')
    ax.set_title('ĐÁNH GIÁ CHẤT LƯỢNG CHẤM ĐIỂM AI VÀ HỎI ĐÁP AI TUTOR (100 MẪU THỰC NGHIỆM)', fontsize=12, fontweight='bold', pad=15, color='#0f172a')
    ax.set_xticks(x)
    ax.set_xticklabels(categories, fontsize=9.5)
    ax.set_ylim(50, 105)
    ax.legend(frameon=True, facecolor='#f8fafc', edgecolor='#cbd5e1')
    ax.grid(axis='y', linestyle='--', alpha=0.5)

    def autolabel(rects):
        for rect in rects:
            height = rect.get_height()
            ax.annotate(f'{height}%',
                        xy=(rect.get_x() + rect.get_width() / 2, height),
                        xytext=(0, 3),  # 3 points vertical offset
                        textcoords="offset points",
                        ha='center', va='bottom', fontsize=8.5, fontweight='bold')

    autolabel(rects1)
    autolabel(rects2)

    plt.tight_layout()
    plt.savefig("hinh_4_16_danh_gia_ai.png", dpi=300)
    plt.close()
    print("Tao xong hinh_4_16_danh_gia_ai.png")

if __name__ == "__main__":
    tao_hinh_trien_khai_cloud()
    tao_hinh_danh_gia_ai()

