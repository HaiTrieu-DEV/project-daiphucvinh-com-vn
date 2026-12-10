# SEO — daiphucvinh.com.vn

Không gian dữ liệu SEO của daiphucvinh.com.vn, nằm trong repo dự án của website theo mô hình 2 lớp: **chuẩn nằm ở repo trung tâm `seo-knowledge-base`**, thư mục này chỉ chứa dữ liệu, kế hoạch, báo cáo và ghi chú riêng của site này.

## Trạng thái tổng quan (cập nhật 10/12/2026)

- **Từ khóa:** bản đồ từ khóa 1.020 dòng (từ khóa → trang đích → vai trò) — file `nghien-cuu-tu-khoa/ban-do-tu-khoa.csv`.
- **Danh mục sản phẩm:** kế hoạch làm mới plan v5 gồm 113 dòng — file `seo-noi-dung/ke-hoach-lam-moi-danh-muc-v5.csv`. Đã nâng cấp 18 danh mục theo chuẩn mới (FAQ hiển thị 8 == schema 8, meta giữ nguyên từ plan trừ khi brief ghi đề xuất); danh mục router CNC (router-116) đã có bản hợp nhất + slider sản phẩm 5.061 từ.
- **Bài viết (chương trình video Cường — Hà Nội):** 38 bài đã hoàn thành theo chuẩn SEO/AEO mới (35 bài làm mới + 3 bài mới 36–38), hàng đợi đã trống, **cron viết bài hằng ngày đang tạm dừng** chờ định hướng mới từ Hải Triều. Trạng thái chi tiết: `seo-noi-dung/hang-doi-bai-viet-cuong.md`.
- **Kỹ thuật:** audit toàn site RB-01 đã thực hiện (báo cáo ở `seo-ky-thuat/`); các điểm tồn đọng phía site gồm popup `#trueModal`, nợ alt ảnh, sitemap có cấu trúc + `lastmod` đúng.
- **Đối thủ (theo thực thể, không theo domain):** cụm Quốc Duy (quocduy + semac + cncnestingline + cabinetmaster tính là MỘT thực thể), KINGWOODMAC, Long Phát CNC. Baseline tuần 0 đã đo và kiểm chứng lại — dữ liệu ở `phan-tich-seo/doi-thu/`.
- **Hệ sinh thái domain:** holztek.com.vn = ván công nghiệp; woodmaster.com.vn = gỗ tự nhiên; irontek.com.vn = laser/kim loại (toàn bộ mặt trận laser chuyển về đây, không xây danh mục laser riêng trên .com.vn); daiphucvinh.com = site vệ tinh.

## Nguồn sự thật (SSOT)

| Dữ kiện | SSOT | Ghi chú |
|---|---|---|
| Nội dung đã đăng | Website live daiphucvinh.com.vn | Lệch với tài liệu thì live thắng, ghi lại độ lệch |
| Bản đồ từ khóa | `nghien-cuu-tu-khoa/ban-do-tu-khoa.csv` | Cập nhật kèm ngày đo khi thay đổi |
| Kế hoạch danh mục | `seo-noi-dung/ke-hoach-lam-moi-danh-muc-v5.csv` | Không ghi đè trường SEO trên live bằng meta trong plan khi đăng lại — xem cột "Việc còn lại" |
| Trạng thái chương trình bài viết | `seo-noi-dung/hang-doi-bai-viet-cuong.md` | Cập nhật mỗi khi một bài được đăng |
| Thông số máy | Trang sản phẩm thật trên site | Không dùng số liệu từ video/plan khi chưa đối chiếu trang sản phẩm |

## Cấu trúc thư mục

Giữ đúng tên thư mục của cây trung tâm: `nghien-cuu-tu-khoa`, `seo-on-page`, `seo-ky-thuat`, `seo-noi-dung`, `seo-off-page`, `seo-dia-phuong` (10 showroom — dữ liệu GBP/NAP của site), `seo-ai`, `phan-tich-seo`, `du-lieu`. Site này dùng đủ 9 thư mục.
