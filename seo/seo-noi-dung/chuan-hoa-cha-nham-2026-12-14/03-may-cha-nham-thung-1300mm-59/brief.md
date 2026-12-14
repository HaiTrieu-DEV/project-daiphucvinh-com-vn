# Brief gói 03 — Máy chà nhám thùng 1300mm (may-cha-nham-thung-1300mm-59)

Ngày lập: 14/12/2026 (chuẩn hóa cây danh mục chà nhám đã duyệt). **Không sửa live, không sửa plan v5, không push GitHub** — gói chờ Hải Triều duyệt và thi công CMS.

## Phạm vi và nền đã dùng (live thắng)
- Nền nội dung: dòng `may-cha-nham-thung-1300mm-59` trong plan v5 (live khớp bản chuẩn 04/12/2026, 3.971 từ) — giữ và bổ sung, không viết lại từ số 0. Hai H2 legacy "II. Cấu tạo…" và "Lưu ý an toàn…" của bài gốc được giữ nguyên.
- Lưới đích: crawl live 14/12/2026 23:53 + `danh-sach-chuyen-danh-muc-cha-nham.csv` — **37 SP** (18 SP lưới live hiện tại + 18 SP chuyển về, chủ yếu từ may-cha-nham-thung-woodmaster, + WM-1000RK từ 9 tấc, WM-1300-S8 từ chổi, WM-1900RP đưa lại vào lưới).
- Thông số: fetch trang sản phẩm thật của cả 37 SP đích ngày 14–15/12/2026; bảng fv-spec chỉ hạng mục phủ ≥50% SP (8 hạng mục). Không bịa thông số/giá/volume.
- Chuẩn: CHUAN-TRINH-BAY.md + skill ckeditor_safe_category_publishing; theo brief gói này **không dùng link neo mục lục** (bỏ fv-toc của nền plan v5, bỏ id trên H2; `data-target` của khối fv-faq chuẩn Bootstrap giữ nguyên). 0 inline style, HTML ngữ nghĩa trong `<div class="dDescP">`, H2 đầu là tiêu đề bài, token `[HE_THONG_SHOWROOM]` giữ nguyên dạng token, CTA Fancybox hotline giữa bài + cuối FAQ.
- Khối trả lời trực tiếp 40–60 từ chèn đầu mỗi H2 nội dung (trừ H2 tiêu đề, showroom, FAQ).
- FAQ hiển thị **8** == SchemaNew **8** (khớp nguyên văn, schema sinh từ FAQ hiển thị); MetaDescription **155 ký tự**; ContentNew **5006 từ**.
- Ảnh mới (veneer WM-1300RRV, piano WM-1300P4, trục bào WM-52NRP, hai mặt WM-52RP-TB): URL nét cao đổi `-` cuối trước id thành `_`, HTTP 200, đã nhìn duyệt là ảnh máy thật, bọc link SP + chú thích. Video nền plan v5 giữ nguyên (iframe cổ điển 560×315).

## Thay đổi chính
1. Từ khóa chính chuẩn hóa: **"máy chà nhám thùng 1300mm"** (thay dạng "thông tin tổng hợp về… | mới" của plan v5).
2. Thêm H2 riêng **"Veneer, Piano, Trục Bào Và Chà Hai Mặt Trong Danh Mục 1300mm"** (4 H3 + ảnh + model thật).
3. Bảng thông số tính lại trên lưới đích 37 SP (nền cũ: 11 SP) — dải rộng hơn vì gồm khổ 700/1.000/1.900 và nhóm chuyên dụng; ghi rõ trong bảng/intro.
4. Link nội bộ tới danh mục Woodmaster trong bài được thay bằng câu dẫn về model Woodmaster ngay trong danh mục này (danh mục thương hiệu sẽ gộp).
5. FAQ 5 → 8 câu (thêm veneer, trục bào, lý do có khổ 700/1.000).

## Quy ước khổ đang áp (chờ Hải Triều xác nhận)
- Khổ **700 → danh mục chính** (he-thong-may-cha-nham-11), khổ **1000 → thung-1300mm-59**; **veneer/piano/trục bào mọi khổ → thung-1300mm-59**.
- Phương án thay thế nếu Hải Triều muốn khổ gần nhất trong 3 danh mục khổ: **700 → 6 tấc, 1000 → 9 tấc** — khi đó phải sửa lại lưới đích, bảng thông số gói 03/04/05 và đoạn quy ước trong nội dung gói 03. Điểm này ghi rõ để chốt trước khi thi công CMS.

## Đề xuất 301 danh mục Woodmaster (dùng chung cụm thùng — Hải Triều thực hiện trong CMS)
- **301:** `https://daiphucvinh.com.vn/san-pham/may-cha-nham-thung-woodmaster/` → `https://daiphucvinh.com.vn/san-pham/may-cha-nham-thung-1300mm-59/`
- Lý do chọn đích 1300mm: phần lớn SP Woodmaster chuyển về nằm ở danh mục này (khổ 1.000–1.300 + veneer/trục bào/2 mặt), ý định tìm kiếm của URL cũ là máy thùng Woodmaster khổ lớn/gỗ tự nhiên; chuyển về danh mục chính generic sẽ loãng ý định, chuyển về 6/9 tấc chỉ đúng thiểu số SP. 3 máy sơn Woodmaster đã về danh mục sơn lót, 2 máy 630mm về 6 tấc — người dùng theo 301 vẫn thấy phần lớn dòng máy tại đích, và nội dung đích có khối veneer/trục bào/2 mặt.
- Điều kiện: chỉ bật 301 **sau khi** đã chuyển xong SP trong CMS và đăng nội dung mới các danh mục đích; kiểm tra URL cũ trả 301 một bước, không chuỗi redirect.
- **Link nội bộ trỏ về Woodmaster:** rà soát toàn site (nội dung danh mục, bài viết, trang SP, menu/footer nếu có) thay link `/san-pham/may-cha-nham-thung-woodmaster/` bằng link danh mục đích theo khổ của ngữ cảnh (1300mm/6 tấc/sơn lót), không để link nội bộ phụ thuộc 301. Trong 4 gói này: gói 03 đã gỡ link đó; gói 04/05/06 nền plan v5 không có link danh mục Woodmaster.

## Điểm chờ xác nhận / bất thường dữ kiện
- Quy ước khổ 700/1000 ở trên (phương án thay thế 700→6 tấc/1000→9 tấc).
- WM-1300RP-B: trang SP ghi chiều rộng làm việc 1000mm và băng nhám 1030×2000 (giống hệt bản 1000RP-B) trong khi tên/model là 1300mm — giá trị này không dùng để kết luận dải bảng (dải vẫn đúng nhờ các model khác); cần sửa dữ kiện trang SP.
- Trang "máy chà nhám thùng tại Hà Nội" (không model/khổ, chờ xác nhận trong CSV chuyển) **không** đưa vào bảng/nội dung gói này.
- SP-2130 trùng model ở danh mục sơn lót và SY-1300RP trùng 2 trang trong danh mục này: giữ nguyên theo lưới live, ghi nhận để xử lý dữ liệu sau.

## File gói
- `dm-may-cha-nham-thung-1300mm-59.csv` (1 dòng, 18 cột đúng format plan v5)
- `dm-may-cha-nham-thung-1300mm-59-preview.html`
- `brief.md` (file này)
