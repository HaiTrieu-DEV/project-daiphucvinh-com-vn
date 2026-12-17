# Nghiệm thu live — Máy ghép/ép khung cao tần (17/12/2026)

URL: https://daiphucvinh.com.vn/he-thong-cao-lap-rap-khung-cao-tan
Đối chiếu gói `dm-cao-khung-cao-tan.csv` bản cuối 4.087 từ. Kiểm bằng HTML gốc (curl), chuẩn hóa Unicode NFC trước khi đếm.

## Đạt

- HTTP 200, canonical đúng URL gốc, robots `index,follow,max-snippet:-1,max-image-preview:large,max-video-preview:-1`.
- H2: 12/12 khớp gói (1 H2 tiêu đề + 11 H2 mục), TOC anchor 11/11 khớp id.
- Cụm nguyên văn "máy cảo lắp ráp khung cao tần" có mặt (10 lần toàn trang gồm schema/meta), ứng dụng cánh tủ 6 lần, khung ảnh 4 lần.
- FAQ hiển thị 8 câu == FAQPage schema 8 câu, khớp từng câu hỏi và đáp án. Schema phụ: WebSite, Organization.
- CTA giữa bài (Fancybox) và khối `fv-faq-cta` sau câu FAQ cuối đều có.
- Token `[HE_THONG_SHOWROOM]` đã render thành block 5 showroom chính (Hà Nội, TP.HCM, Bình Dương, Đồng Nai, Quy Nhơn) — đúng thiết kế. Block tham khảo sản phẩm cross-site có mặt — chủ đích của Hải Triều.
- Lưới 12 sản phẩm đúng kỳ vọng; Cabinet 2400 thủy lực và Tủ điện 30kW không còn trong trang.
- Ảnh bài và link nội bộ chính (ghép tấm 207, cảo thủy lực) đều HTTP 200.

## Chưa đạt / sai lệch so với gói bản cuối

1. **Bản đăng là bản trước bổ sung theo video Cường** (bản 3.542 từ): 7 đoạn của gói bản cuối không có trên live —
   - đoạn nhiệt nội sinh + thời gian gia nhiệt theo chiều dày/loại keo + giữ ép/làm nguội (mục nguyên lý);
   - iframe YouTube `9xAo7RiIrYo` 560×315 (live đang có iframe cũ `tVDxL7RbxEI` 425×349);
   - đoạn tiến hóa cảo tay/cảo xoay chờ keo (mục so sánh cảo thủy lực);
   - 3 H3 lỗi vận hành mới: phôi không vuông, keo thừa sùi mặt/rách giấy nhám, bảo trì bóng cao tần.
   Cần dán lại ContentNew bản cuối nếu muốn đủ phần chuyên sâu này.
2. **Meta description ghi "14 model"** (154 ký tự) trong khi lưới và bài đều 12 sản phẩm — nên sửa 14 → 12, độ dài giữ nguyên 154.
3. **Title/H1 sửa tay** thành "Máy Ghép Khung Cao Tần, Ép Khung Cửa, Tranh, Khổ 700–2800mm | Đại Phúc Vinh CNC" (gói: "Máy Ghép Khung Cao Tần, Máy Ép Khung Cao Tần Khổ 700–2800mm | Đại Phúc Vinh CNC") — ghi nhận nguyên trạng, không coi là lỗi; lưu ý title không còn cụm nguyên văn "Máy Ép Khung Cao Tần".

## Kết luận

Trang đăng đúng cấu trúc và đạt các cổng chính (FAQ==schema, TOC, CTA, canonical, lưới 12 SP). Hai việc cần Hải Triều xử lý nếu muốn khớp gói bản cuối: dán lại ContentNew (phần bổ sung video) và sửa meta "14 model" → "12 model".

## Nghiệm thu lại 17/12/2026 chiều (sau khi cập nhật nội dung bổ sung theo video)

Kiểm bằng HTML gốc, chuẩn hóa NFC, đối chiếu gói bản cuối 4.087 từ.

### Đạt — các điểm lần trước chưa đạt đã sửa

1. **7 đoạn chuyên sâu đã có đủ trên live**, số lần xuất hiện khớp gói: nhiệt nội sinh 2/2, gia nhiệt theo chiều dày 3/3, giữ ép/làm nguội 1/1, tiến hóa cảo xoay 2/2, và 3 H3 lỗi vận hành mới đều có mặt ("Phôi không vuông, mối ghép bị hở", "Tra keo thừa sùi ra mặt khung" kèm rách giấy nhám 1/1, "Bảo trì bóng cao tần và hệ điện cao tần" 2/2).
2. **Iframe YouTube `9xAo7RiIrYo` 560×315 đã có** đúng như gói, ở mục nguyên lý.

### Chưa đạt còn lại

3. **Meta description vẫn ghi "14 model"** (154 ký tự, độ dài đạt 150–160) trong khi lưới/bài là 12 sản phẩm và gói ghi "12 model" — chưa sửa.
4. **Iframe cũ `tVDxL7RbxEI` 425×349 vẫn còn trong bài** (sau checklist kỹ sư, trước mục so sánh cảo thủy lực), nên bài hiện có 2 video YouTube; gói bản cuối chỉ có 1 iframe `9xAo7RiIrYo`. Cần gỡ iframe cũ nếu muốn khớp gói.

### Không hồi quy

- HTTP 200, canonical đúng URL gốc, robots index/follow.
- TOC anchor 11/11 khớp id H2.
- FAQ hiển thị 8 câu == FAQPage schema 8 câu, khớp từng câu hỏi và đáp án.
- Khối `fv-faq-cta` nằm sau đáp án FAQ cuối, kèm link hotline.
- Lưới 12 sản phẩm (12 URL sản phẩm duy nhất trong lưới; sidebar SP nổi bật/mới hiển thị thêm ngoài lưới là đúng thiết kế).
- Cụm "máy cảo lắp ráp khung cao tần" 7 lần trong text trang, cánh tủ 6, khung ảnh 4.
- Title/H1 nguyên trạng bản sửa tay: "Máy Ghép Khung Cao Tần, Ép Khung Cửa, Tranh, Khổ 700–2800mm | Đại Phúc Vinh CNC".

### Kết luận nghiệm thu lại

Phần bổ sung theo video đã lên đủ. Còn 2 việc nhỏ: sửa meta "14 model" → "12 model" và gỡ iframe cũ `tVDxL7RbxEI` còn sót trong bài.
