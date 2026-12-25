# Nghiệm thu live C1 Top 6 CNC Nesting — 25/12/2026

Kiểm chứng HTML gốc + header ngày 25/12/2026, đối chiếu gói v2
`goi-c1-top6-cnc-nesting-2026-12-25-v2`. Không sửa live.

URL mới: https://daiphucvinh.com.vn/tin-tuc-su-kien/top-6-may-phay-cnc-nesting-dang-dau-tu-2027

## Đạt

- URL mới trả **200**; og:url khớp URL mới.
- Khung năm đã nhất quán **2027**: slug, title, H1, meta description
  (152 ký tự, khớp nguyên văn gói v2) và mở đầu bài đều 2027. Các mốc
  2026 còn lại là ngày kiểm chứng/cập nhật dữ kiện, đúng ngữ cảnh.
- Cấu trúc đúng gói v2: H1 bài, TOC 13 anchor khớp id (0 anchor gãy),
  3 bảng, FAQ hiển thị 8 câu khớp FAQPage schema 8 câu cả câu hỏi và
  câu trả lời, CTA giữa bài + cuối FAQ.
- 6 model đúng danh sách v2: HT-1830x2R4ATC, HT-R1M, HT-MASTER-T4M,
  HT-R1V9M, WM-0820AI-RT2D, WM-0630AI-R2D. Không còn MK4, PRO-R4F,
  PRO-R1V9F trong HTML.
- Ảnh bìa tổng hợp + 6 ảnh model + ảnh showroom đều HTTP 200;
  og:image đã là ảnh bìa thật của bài (không còn placeholder
  `lg_null.gif`), HTTP 200.
- Token `[HE_THONG_SHOWROOM]` đã render thành danh sách showroom,
  không còn token thô trong HTML.
- Link sản phẩm/danh mục chính trong bài trả 200.
- **URL cũ 2021 đã 301 đúng một bước** về URL mới:
  `top-6-may-cnc-nesting-dang-dau-tu-nhat-2021.html` → 301 →
  `tin-tuc-su-kien/top-6-may-phay-cnc-nesting-dang-dau-tu-2027` → 200.
- Sitemap đã có URL mới với lastmod 2026-12-25.

## Chưa đạt / sai lệch so gói v2

1. **Sitemap vẫn còn URL cũ 2021** (lastmod 2021-04-01) dù URL đã 301.
   Cần gỡ URL cũ khỏi sitemap để không khai báo URL chuyển hướng.
2. **URL 2027 bản trước ở gốc**
   `/top-6-may-phay-cnc-nesting-dang-dau-tu-2027.html` trả 301 về `/404`
   rồi 410, không 301 về URL mới. Nếu URL gốc này đã được index/chia sẻ
   trong ngày, nên 301 thẳng về URL mới thay vì 404/410.
3. **Không có thẻ canonical** trong HTML gốc của bài mới (giống tình
   trạng ghi nhận trước). og:url đúng, nhưng canonical tự trỏ vẫn nên bổ
   sung nếu CMS hỗ trợ.
4. Title/H1 live thêm chữ "Phay" so với MetaTitle gói v2
   ("Top 6 Máy **Phay** CNC Nesting...") — sửa tay khi đăng, nhất quán
   slug, ghi nhận không phải lỗi.
5. Inline style vùng nội dung 26 lần do CKEditor/CMS thêm khi đăng
   (gói gốc 0) — lệch chuẩn, không chặn hiển thị.
6. Điểm chờ xác nhận dữ kiện trong brief v2 giữ nguyên: vai mở rộng
   HT-MASTER-T4M, hạng mục nạp phôi/phần mềm HT-1830x2R4ATC, cấu hình
   full line HT-R1V9M.

## Kết luận

Bài đạt nghiệm thu nội dung theo gói v2 và chuyển hướng 2021 đã đúng.
Việc còn lại phía kỹ thuật: gỡ URL 2021 khỏi sitemap, cân nhắc 301 URL
gốc 2027 bản trước về URL mới, bổ sung canonical nếu CMS hỗ trợ.
