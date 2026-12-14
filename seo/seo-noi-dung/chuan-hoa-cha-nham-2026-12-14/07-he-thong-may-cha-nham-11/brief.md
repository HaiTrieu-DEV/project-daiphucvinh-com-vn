# Brief gói 07 — Danh mục chính generic `he-thong-may-cha-nham-11`

Ngày: 14/12/2026. Không sửa live, không sửa plan v5, không push GitHub.

## Nền đã dùng (live thắng)

- Cây đã duyệt 14/12/2026 + phân tích `phan-tich-danh-muc-may-cha-nham-2026-12-14.md` (mục 3.2 cầm tay/rung).
- Lưới live chốt 14/12 23:53 (`ghi-chu-crawl-live.md` + `danh-sach-chuyen-danh-muc-cha-nham.csv`): danh mục chính live gộp 172 SP; gói này đổi vai trò thành trang họ generic, từ khóa chính **"máy chà nhám"** (bỏ vai trò "máy chà nhám thùng" của plan v5).
- Chuẩn trình bày `CHUAN-TRINH-BAY.md` + skill CKEditor-safe: `<div class="dDescP">`, H2 đầu là tiêu đề bài, 0 inline style, CTA Fancybox, token `[HE_THONG_SHOWROOM]`, ảnh nét cao kiểm HTTP 200 + nhìn duyệt, video kênh công ty kiểm oEmbed. Theo brief gói này: **không anchor link** (không TOC neo) — điểm này thắng quy tắc TOC liên kết của skill.
- Format CSV 18 cột đúng plan v5, 1 dòng. Cột "Trạng thái live 04/12/2026" chép nguyên từ plan v5.

## Nội dung đã làm

- Bản đồ phân loại toàn hệ 9 lớp (thùng theo khổ 6/9 tấc/1300mm, chổi thùng **mới**, chổi, cạnh, băng, bo, tròn, sơn lót **tên hiển thị mới** giữ URL cũ, chuốt gỗ) — mỗi lớp link xuống danh mục con theo cây mới, **không còn link danh mục woodmaster**.
- Bảng đại diện **12 model**, mỗi lớp 1 model (băng có thêm piano = 12). Tiêu chí chọn: model tiêu biểu theo khổ/ứng dụng phổ biến nhất của lớp, có trang sản phẩm thật trong lưới đích CSV chuyển; không chọn theo giá (không có dữ liệu giá). Ghi rõ trong bài đây là bảng đại diện, không phải toàn bộ lưới.
- Mục riêng cầm tay/rung + **2/8 FAQ** phủ "máy chà nhám cầm tay", "máy chà nhám gỗ cầm tay", "máy chà nhám rung", "máy chà nhám điện", "rung vuông": khẳng định rõ **không có hàng cầm tay/rung**, giải thích khác biệt (việc nhỏ/sửa chữa tại chỗ vs sản xuất hàng loạt, độ phẳng, năng suất, bụi), bảng so sánh, dẫn về thùng/băng/cạnh/chổi thùng/chổi theo bề mặt.
- Không bảng fv-spec gộp: các lớp máy khác hẳn khổ/đầu chà/cấp phôi, gộp dải sẽ gây hiểu nhầm; thay bằng checklist kỹ sư + dẫn sang bảng thông số từng danh mục con (ghi rõ lý do trong bài).
- Ảnh: thùng WM-52RP + chổi thùng WM-1300-S6 (HTTP 200, đã nhìn duyệt ảnh máy thật, bọc link SP + chú thích). Video: `dcMO2CQmJe4` (kênh NAM VƯƠNG - THẾ GIỚI MÁY GỖ ĐẠI PHÚC VINH CNC, kiểm oEmbed), iframe cổ điển 560×315.

## Kiểm chứng

- Số từ ContentNew: **2.910 từ**. FAQ hiển thị **8** == SchemaNew **8**, khớp nguyên văn câu hỏi + câu trả lời (kiểm tự động).
- MetaDescription **153 ký tự**. Khối trả lời trực tiếp đầu 8 H2 nội dung: 40–60 từ/H2 (kiểm tự động). 0 inline style, 0 anchor link.
- Bảo hành 12 tháng theo dữ kiện đã chốt; không bịa thông số/giá/volume (volume từ khóa không đưa vào bài).

## Bảng đánh giá: danh mục con còn lại có cần FAQ cầm tay/rung không

(Để coordinator đưa vào brief tổng hợp; gói này không tự sửa các gói đó. Nguyên tắc chung: chỉ thêm khi ý định tìm kiếm cầm tay/rung plausibly trỏ về danh mục đó; tránh trùng lặp nguyên văn với trang generic.)

| Danh mục con | Cần FAQ cầm tay/rung? | Đề xuất câu hỏi (nếu cần) | Lý do |
|---|---|---|---|
| bo-60 (bo/giảm bén) | **Có, 1 câu** | "Bo cạnh, giảm bén bằng máy rung cầm tay có thay được máy chà nhám bo công nghiệp không?" | Chà bo/giảm bén việc nhỏ hay làm bằng máy rung cầm tay; cần phân biệt độ đều bo cạnh theo lô. Trả lời trung thực không có hàng cầm tay, dẫn về máy bo. |
| tron-114 (tròn) | **Có, 1 câu** | "Chà cây tròn bằng máy cầm tay có thay được máy chà nhám tròn không?" | Ý định cầm tay cho chân tiện/cây tròn lẻ plausibly trỏ về đây; rung đế vuông không ôm được cây tròn — điểm phân biệt rõ. |
| Thùng theo khổ (6 tấc/9 tấc/1300mm) | **Không** (từng khổ) | — | Trang generic đã phủ đầy đủ; thêm vào từng khổ gây trùng lặp và loãng ý định khổ. Nếu coordinator muốn, chỉ 1 câu ở thùng 1300mm về "chà mặt ván bằng máy rung vs máy thùng" — không khuyến nghị. |
| Sơn lót (tên mới) | **Có, 1 câu** | "Xả lót sơn bằng máy chà nhám rung cầm tay có thay được máy chà nhám sơn lót không?" | Xả lót việc nhỏ/sửa chữa là ứng dụng cầm tay phổ biến nhất; phân biệt nguy cơ lộ nền, độ đều lớp lót theo lô. |
| Chổi 118 | **Có thể, 1 câu** | "Chà biên dạng, gờ rãnh bằng máy cầm tay có thay được máy chà nhám chổi không?" | Biên dạng là nơi cầm tay được dùng nhiều; nhưng ý định yếu hơn cạnh/bo — ưu tiên thấp, chỉ thêm nếu FAQ còn chỗ. |
| Chổi thùng (mới) | **Không** | — | Máy khổ rộng sản xuất, không có ý định cầm tay tương ứng; trang generic đã dẫn về đây. |
| Chuốt gỗ 83 | **Không** | — | Ngoài cây chà nhám, không liên quan ý định cầm tay/rung. |

## Điểm chờ xác nhận

1. Slug danh mục chổi thùng mới giả định `/san-pham/may-cha-nham-choi-thung/` (chưa tồn tại live) — cần chốt slug khi tạo danh mục trong CMS, sửa link trong bài nếu khác.
2. Thứ tự thi công: chuyển lưới CMS theo CSV chuyển + tạo danh mục chổi thùng + đổi tên hiển thị sơn lót trước/song song đăng bài này, để link xuống danh mục con không 404.
3. Trang "máy chà nhám thùng tại Hà Nội" (chờ xác nhận trong CSV chuyển) không đưa vào bảng đại diện.
4. Sau đăng: kiểm chứng live FAQ hiển thị = schema, popup hotline mở/đóng, ảnh/video hiển thị.

## File

- `dm-he-thong-may-cha-nham-11.csv` (1 dòng, 18 cột)
- `dm-he-thong-may-cha-nham-11-preview.html`
- `brief.md` (file này)
