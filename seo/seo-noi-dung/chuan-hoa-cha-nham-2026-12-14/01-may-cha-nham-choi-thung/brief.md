# Brief Gói 1 — Danh mục MỚI may-cha-nham-choi-thung (14/12/2026)

Trang đích (slug đề xuất, **chờ tạo trong CMS**): https://daiphucvinh.com.vn/san-pham/may-cha-nham-choi-thung/
Từ khóa chính: máy chà nhám chổi thùng.

## Nền đã dùng (live thắng)

- Cây đã duyệt 14/12/2026 + phân tích `phan-tich-danh-muc-may-cha-nham-2026-12-14.md` (phần số lượng 13 SP trong phân tích đã bị lưới live vượt qua — không dùng).
- Lưới live chốt 14/12/2026 23:53 + `danh-sach-chuyen-danh-muc-cha-nham.csv`: họ chổi thùng live **21 SP = 19 chốt vào danh mục mới + 2 máy 4 trục chờ xác nhận**. Nội dung gói này viết cho đúng 19 SP chốt.
- Thông số: fetch trực tiếp 19/19 trang sản phẩm đích ngày 14/12/2026 (cùng 2 trang chờ xác nhận để đối chiếu, không đưa vào bảng). Chỉ dùng thông số công bố trên trang sản phẩm; không bịa thông số/giá/volume.
- Chuẩn trình bày `CHUAN-TRINH-BAY.md` + skill `ckeditor_safe_category_publishing`: HTML ngữ nghĩa trong `<div class="dDescP">`, H2 đầu là tiêu đề bài, 0 inline style, bảng `fv-spec`, CTA Fancybox hotline, token `[HE_THONG_SHOWROOM]` giữ dạng token, ảnh nét cao (đổi `-` cuối trước id thành `_`), video iframe cổ điển 560×315. Theo brief giao việc: **không anchor link** (không TOC nhảy mục) — điểm này ghi rõ vì chuẩn trình bày 22/11 cho phép TOC liên kết; nếu Hải Triều muốn TOC thì bổ sung sau.
- Video: `lcqUAAUmbAc` — "Máy chà nhám chổi thùng xả lót | chà nhám chổi 7 trục Woodmaster", kênh công ty (kiểm chứng oEmbed), lấy từ trang WM-T1P4C2 thuộc chính danh mục; đây là video gói sáng 14/12 từng đặt ở choi-118, nay chuyển về đúng họ chổi thùng.
- Ảnh: 2 ảnh máy thật, đã kiểm tra HTTP 200 và nhìn duyệt: WM-1000-S6B (`..._52163.png`), WM-630-S6BV (`..._52113.jpg`), bọc link sản phẩm + chú thích.

## Nội dung đã làm

File: `dm-may-cha-nham-choi-thung.csv` (1 dòng, đúng 18 cột plan v5) + `dm-may-cha-nham-choi-thung-preview.html`.

- Định nghĩa chổi thùng; bảng phân biệt chổi thùng vs thùng drum vs chổi 4 mặt vs chổi cạnh; phân nhóm theo số hàng trục (6 / 7–8 / 12 + hai mặt + phôi ngắn, kèm link từng model trong 19 SP chốt); ứng dụng phá sơn lót/xả lót, làm nổi vân (kèm điều kiện chạy thử mẫu), hoàn thiện; cách chọn theo số trục/khổ; vận hành/lỗi; vì sao mua.
- Liên kết chéo: danh mục chính `he-thong-may-cha-nham-11`, choi-118 `may-cha-nham-choi-118`, chuốt gỗ `may-chuot-go-83`, thùng drum `may-cha-nham-thung-1300mm-59`.
- Bảng `fv-spec` tổng hợp từ 19 SP, chỉ hạng mục phủ ≥50%: khổ rộng tối đa 630–1.300mm (19/19), chiều dày 2–160mm (19/19), dài ngắn nhất 40–500mm (10/19), tốc độ băng tải tối đa 25 m/phút (18/19), tổng công suất 8–60 kW (18/19; đầu trên là máy hai mặt khổ lớn kèm bơm chân không), trọng lượng 1.000–4.700kg (13/19), kích thước máy (14/19).
- FAQ 8 câu hiển thị == SchemaNew 8 câu, khớp nguyên văn từng cặp hỏi/đáp (kiểm bằng script). Không đưa câu cầm tay/rung vào gói này (đã có 1 câu ở gói choi-118 theo brief).
- MetaDescription 152 ký tự. Khối trả lời trực tiếp đầu 8/8 H2 nội dung: 49–57 từ/khối. ContentNew 2.955 từ. 0 inline style, 0 anchor link, token showroom 1.

## Điểm chờ Hải Triều xác nhận

1. **2 máy chổi thùng 4 trục** WM-1000-S4R và WM-1300-S4R (ngoài dải 6/7/8/12 đã duyệt): có thuộc danh mục này không? Chưa đưa vào nội dung/bảng chính thức; nếu chốt thuộc, cần bổ sung nhóm 4 trục + cập nhật dải thông số (khổ 1000/1300mm, dày 10–160mm, tổng công suất 7,12–7,47 kW — đầu dưới dải công suất sẽ đổi).
2. Tạo danh mục trong CMS với slug đề xuất `may-cha-nham-choi-thung`, chuyển 19 SP theo CSV chuyển (hành động "thêm vào danh mục mới").
3. Anomaly dữ kiện trang sản phẩm (không dùng trong nội dung, chỉ flag): WM-1300-S6TB bảng thông số có block đầu ghi chiều rộng 1000mm rồi block sau 1300mm (nghi copy từ bản 1000); WM-1000-S8D/WM-1300-S8D ghi tốc độ băng tải "120m/giờ" khác hẳn các model còn lại (loại khỏi dải tốc độ); STA-1000 chưa công bố số hàng trục (đã ghi trung thực trong bài); mã WM-1300-P2C2 trùng với model 4 hàng trục ở choi-118; WM-700-S6TB tên lưới ghi 700mm/12 hàng trục nhưng slug là `2-mat-600mm-12-hang-truc`.

## Checklist thao tác CMS

- [ ] Tạo danh mục mới slug `may-cha-nham-choi-thung` dưới nhóm máy chà nhám.
- [ ] Dán MetaTitle/MetaKeyword/MetaDescription/ShortContentNew/ContentNew từ CSV (giữ token `[HE_THONG_SHOWROOM]`).
- [ ] Dán SchemaNew (đã bọc thẻ script) vào trường schema.
- [ ] Gán 19 SP theo CSV chuyển vào danh mục mới; giữ nguyên URL sản phẩm.
- [ ] Sau đăng: kiểm tra live 0 inline style, FAQ đủ 8 câu, ảnh/video/link chéo bấm được, nút hotline mở popup; liên kết từ danh mục chính và choi-118 trỏ về danh mục mới đã sống.
