# Brief Gói 1 — Danh mục MỚI may-cha-nham-choi-thung (14/12/2026, cập nhật chốt 15/12/2026)

Trang đích (slug `may-cha-nham-choi-thung` **đã chốt 15/12/2026**, chờ tạo trong CMS): https://daiphucvinh.com.vn/san-pham/may-cha-nham-choi-thung/
Từ khóa chính: máy chà nhám chổi thùng.

## Nền đã dùng (live thắng)

- Cây đã duyệt 14/12/2026 + phân tích `phan-tich-danh-muc-may-cha-nham-2026-12-14.md` (phần số lượng 13 SP trong phân tích đã bị lưới live vượt qua — không dùng).
- Lưới live chốt 14/12/2026 23:53 + `danh-sach-chuyen-danh-muc-cha-nham.csv`: họ chổi thùng live **21 SP**. Chốt 15/12/2026 của Hải Triều: WM-1000-S4R + WM-1300-S4R (4 hàng trục) **đưa vào danh mục chổi thùng mới** — nội dung gói này viết cho đủ 21 SP (19 SP chốt 14/12 + 2 máy S4R), dải trục 4/6/7/8/12.
- Thông số: fetch trực tiếp 19/19 trang sản phẩm đích ngày 14/12/2026; 2 máy S4R kiểm chứng lại trực tiếp trên trang sản phẩm ngày 15/12/2026 — WM-1000-S4R: khổ 1000mm, dày 10–160mm, dài ngắn nhất 350mm, băng tải 5–20 m/phút, tổng công suất 7,12 kW, kích thước 2950×1680×1770mm, nặng 1.200kg; WM-1300-S4R: khổ 1300mm, dày 10–160mm, băng tải 5–20 m/phút, tổng công suất 7,47 kW (bảng thông số chi tiết trên trang trích xuất không hiện dài ngắn nhất/trọng lượng/kích thước — không tính 3 hạng mục này cho máy 1300 khi tính độ phủ). Chỉ dùng thông số công bố trên trang sản phẩm; không bịa thông số/giá/volume.
- Chuẩn trình bày `CHUAN-TRINH-BAY.md` + skill `ckeditor_safe_category_publishing`: HTML ngữ nghĩa trong `<div class="dDescP">`, H2 đầu là tiêu đề bài, 0 inline style, bảng `fv-spec`, CTA Fancybox hotline, token `[HE_THONG_SHOWROOM]` giữ dạng token, ảnh nét cao (đổi `-` cuối trước id thành `_`), video iframe cổ điển 560×315. Chốt 15/12/2026: **giữ TOC anchor** — block `<div class="fv-toc">` 10 link neo tới id slug bỏ dấu trên 10 H2 mục chính (trừ H2 tiêu đề đầu), text TOC khớp nguyên văn H2 (kiểm bằng script). Quy ước khổ theo chốt 15/12: 700mm = 7 tấc, 1000mm = 9 tấc (đã ghi kèm trong bài).
- Video: `lcqUAAUmbAc` — "Máy chà nhám chổi thùng xả lót | chà nhám chổi 7 trục Woodmaster", kênh công ty (kiểm chứng oEmbed), lấy từ trang WM-T1P4C2 thuộc chính danh mục; đây là video gói sáng 14/12 từng đặt ở choi-118, nay chuyển về đúng họ chổi thùng.
- Ảnh: 2 ảnh máy thật, đã kiểm tra HTTP 200 và nhìn duyệt: WM-1000-S6B (`..._52163.png`), WM-630-S6BV (`..._52113.jpg`), bọc link sản phẩm + chú thích.

## Nội dung đã làm

File: `dm-may-cha-nham-choi-thung.csv` (1 dòng, đúng 18 cột plan v5) + `dm-may-cha-nham-choi-thung-preview.html`.

- Định nghĩa chổi thùng; bảng phân biệt chổi thùng vs thùng drum vs chổi 4 mặt vs chổi cạnh; phân nhóm theo số hàng trục (4 / 6 / 7–8 / 12 + hai mặt + phôi ngắn, kèm link từng model trong 21 SP; nhóm 4 hàng trục mới gồm WM-1000-S4R/WM-1300-S4R); ứng dụng phá sơn lót/xả lót, làm nổi vân (kèm điều kiện chạy thử mẫu), hoàn thiện; cách chọn theo số trục/khổ; vận hành/lỗi; vì sao mua.
- Liên kết chéo: danh mục chính `he-thong-may-cha-nham-11`, choi-118 `may-cha-nham-choi-118`, chuốt gỗ `may-chuot-go-83`, thùng drum `may-cha-nham-thung-1300mm-59`.
- Bảng `fv-spec` tính lại trên 21 SP, chỉ hạng mục phủ ≥50% (mọi hạng mục cũ vẫn đạt): khổ rộng tối đa 630–1.300mm (21/21), chiều dày 2–160mm (21/21), dài ngắn nhất 40–500mm (11/21 — thêm WM-1000-S4R 350mm), tốc độ băng tải tối đa 25 m/phút (20/21), tổng công suất **7,12–60 kW** (20/21; đầu dưới mới là WM-1000-S4R 7,12 kW, đầu trên là máy hai mặt khổ lớn kèm bơm chân không), trọng lượng 1.000–4.700kg (14/21), kích thước máy (15/21). Dải min–max các hạng mục còn lại không đổi vì thông số 2 máy S4R nằm trong dải cũ.
- FAQ 8 câu hiển thị == SchemaNew 8 câu, khớp nguyên văn từng cặp hỏi/đáp (kiểm bằng script). Không đưa câu cầm tay/rung vào gói này (đã có 1 câu ở gói choi-118 theo brief).
- MetaTitle/MetaDescription/ShortContent cập nhật dải 4–12 hàng trục; MetaDescription vẫn 152 ký tự. Khối trả lời trực tiếp đầu 8/8 H2 nội dung: 49–57 từ/khối. ContentNew 3.229 từ (strip HTML, gồm TOC). 0 inline style, TOC anchor 10/10 khớp H2, token showroom 1. CSV 18 cột, 1 dòng, UTF-8 không BOM; preview đồng bộ nguyên văn ContentNew/ShortContentNew/meta.

## Điểm chờ Hải Triều xác nhận

1. Tạo danh mục trong CMS với slug đã chốt `may-cha-nham-choi-thung`, chuyển đủ 21 SP theo CSV chuyển (gồm WM-1000-S4R/WM-1300-S4R — đã chốt thuộc danh mục này 15/12/2026, không còn chờ xác nhận).
2. Anomaly dữ kiện trang sản phẩm (không dùng trong nội dung, chỉ flag): WM-1300-S6TB bảng thông số có block đầu ghi chiều rộng 1000mm rồi block sau 1300mm (nghi copy từ bản 1000); WM-1000-S8D/WM-1300-S8D ghi tốc độ băng tải "120m/giờ" khác hẳn các model còn lại (loại khỏi dải tốc độ); STA-1000 chưa công bố số hàng trục (đã ghi trung thực trong bài); mã WM-1300-P2C2 trùng với model 4 hàng trục ở choi-118; WM-700-S6TB tên lưới ghi 700mm/12 hàng trục nhưng slug là `2-mat-600mm-12-hang-truc`.

## Checklist thao tác CMS

- [ ] Tạo danh mục mới slug `may-cha-nham-choi-thung` dưới nhóm máy chà nhám.
- [ ] Dán MetaTitle/MetaKeyword/MetaDescription/ShortContentNew/ContentNew từ CSV (giữ token `[HE_THONG_SHOWROOM]`).
- [ ] Dán SchemaNew (đã bọc thẻ script) vào trường schema.
- [ ] Gán 21 SP theo CSV chuyển vào danh mục mới (gồm 2 máy S4R 4 hàng trục); giữ nguyên URL sản phẩm.
- [ ] Sau đăng: kiểm tra live 0 inline style, TOC anchor 10 mục bấm nhảy đúng H2, FAQ đủ 8 câu, ảnh/video/link chéo bấm được, nút hotline mở popup; liên kết từ danh mục chính và choi-118 trỏ về danh mục mới đã sống.

## Bổ sung phủ từ khóa ngành — 15/12/2026 (nhận xét của Hải Triều)

- Mục tiêu: cụm “chế biến gỗ” trong văn bản hiển thị của ContentNew từ **1 lần / 3.229 từ** lên **6 lần / 3.393 từ** (đếm bằng script, strip HTML gồm TOC), viết tự nhiên theo góc riêng chổi thùng (chi tiết định hình/bề mặt cong nhẹ, linh kiện đồ gỗ dạng tấm, vị trí trong dây chuyền hoàn thiện trước sơn), không nhồi cụm trơ.
- Vị trí đã sửa (5 điểm mới + 1 điểm có sẵn ở mục Vì sao mua — “ngành máy chế biến gỗ từ năm 2008”):
  1. Mở đầu: thêm câu “xưởng chế biến gỗ sản xuất đồ nội thất…” về linh kiện dạng tấm có rãnh định hình, bề mặt cong nhẹ trước sơn.
  2. Mục Phân biệt chổi thùng/drum/4 mặt/cạnh (đoạn sau bảng): viết lại thành “Trong dây chuyền chế biến gỗ… drum định chuẩn độ dày phôi trước, chổi thùng xả lót và làm mịn bề mặt định hình sau, ngay trước sơn phủ”.
  3. Mục Ứng dụng (đoạn khổ máy cuối mục): thêm trường ngữ nghĩa “xưởng sản xuất đồ gỗ nội thất” và câu “nhà máy chế biến gỗ chạy hàng loạt cánh tủ, tấm pano… khớp khổ máy với khổ phôi gỗ… nhịp cấp phôi cho khâu sơn”.
  4. FAQ câu 4 (phá sơn lót/xả lót): thêm câu “Trong ngành chế biến gỗ, đây là bước quyết định độ mịn của bề mặt hoàn thiện trước sơn phủ, nhất là với cánh tủ pano nhiều rãnh định hình” — đã đồng bộ nguyên văn sang SchemaNew.
  5. Mục Vì sao mua (đoạn 2): viết lại câu tư vấn thành “Khi tư vấn một máy chế biến gỗ cho công đoạn hoàn thiện, đội ngũ kỹ sư xét theo khổ tấm, sản lượng và quy trình sơn thực tế…”.
- Liên kết nội bộ: **không thêm link gắn cụm “máy chế biến gỗ”**. Mẫu link sẵn có trong bài là link tương đối tới danh mục/sản phẩm (`/san-pham/he-thong-may-cha-nham-11/` với anchor “máy chà nhám” đã có ở mở đầu, các danh mục họ máy và trang sản phẩm); không có mẫu link trang chủ/danh mục gốc cho cụm này nên không ép tạo link mới.
- Kiểm chứng bằng script sau sửa: “chế biến gỗ” 6 lần; FAQ hiển thị 8 == SchemaNew 8, khớp nguyên văn từng cặp hỏi/đáp; MetaDescription giữ nguyên 152 ký tự; TOC anchor 10/10 khớp H2, không trùng id; 0 inline style; khối trả lời đầu 8 H2 nội dung giữ nguyên 49–57 từ/khối; không đổi thông số/bảng sản phẩm; CSV 18 cột, 1 dòng, UTF-8 không BOM; preview HTML chứa nguyên văn ContentNew sau sửa. Số từ ContentNew nêu ở phần trên (3.229) là số trước đợt bổ sung này.

## Bổ sung CTA cuối FAQ (15/12/2026)

- Đã chèn 1 khối CTA `fv-faq-cta` sau FAQ item cuối (câu 8), trước thẻ đóng khối FAQ, theo mẫu gói 03; chữ riêng cho danh mục máy chà nhám chổi thùng. Không đổi FAQ/schema/meta/bảng thông số/TOC. Đã đồng bộ CSV, preview HTML và file gộp `5-dong-bo-sung-cta.csv`.
