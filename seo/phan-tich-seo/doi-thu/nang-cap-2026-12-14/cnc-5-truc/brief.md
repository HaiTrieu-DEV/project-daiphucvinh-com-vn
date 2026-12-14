# Brief GÓI 2 — CNC 5 trục (ưu tiên cao #2)

## Trang đích
- URL live đã crawl: https://daiphucvinh.com.vn/may-gia-cong-trung-tam-cnc-5-truc-4-ban-thay-dao-tu-ong — HTTP 200, crawl 14/12/2026 ~08:52 Asia/Bangkok (01:52 UTC).
- Model trên live: WM-3216ATC4/5A, Woodmaster - Trung Quốc, bảo hành 12 tháng, giá "Liên hệ".

## Độ lệch live so với báo cáo tuần (live thắng)
- Báo cáo ghi ~2.305 từ, 1 H2, không FAQ schema. Live hiện tại: tổng trang ~1.960 từ (gồm menu/footer, đã bỏ script/style); phần nội dung sản phẩm (đặc điểm + bảng thông số + FAQ hiển thị) chỉ **465 từ**; 1 H2 (tiêu đề FAQ); **đã có FAQPage schema 4 câu** khớp FAQ hiển thị 4 câu.
- Hệ quả: việc chính không phải "sắp xếp lại bài dài" mà là dựng cấu trúc H2 câu hỏi quanh toàn bộ đặc điểm/thông số thật đang có, mở FAQ 4 → 7 câu. Không cắt thông số nào.

## Việc đã làm
- `noi-dung-cap-nhat.html`: HTML sạch trong `div.dDescP`, không inline style (kiểm chứng: 0 thuộc tính style), TOC `.fv-toc` có link neo, giữ 2 ảnh đang có trên live (đã kiểm tra HTTP 200, chỉ đổi alt từ "banner" sang alt chứa tên máy/model — cần Hải Triều nhìn duyệt ảnh trước khi đăng theo chuẩn trình bày), giữ toàn bộ đặc điểm + 27 dòng thông số trong bảng `fv-spec`.
- 6 H2 dạng câu hỏi, mỗi H2 mở đầu bằng khối trả lời trực tiếp 48–59 từ (đo bằng script: 59 / 58 / 52 / 50 / 48 / 52 từ), cộng H2 tiêu đề bài và H2 FAQ = **8 H2**.
- FAQ hiển thị 7 câu trong khối `fv-faq` chuẩn + `faq-schema.json` (FAQPage) khớp tuyệt đối 7/7 câu hỏi và câu trả lời (đo bằng script so khớp text).
- 5 link nội bộ tới trang CNC router 4/5 trục, tất cả đã crawl xác minh HTTP 200 ngày 14/12/2026 (xem mục dưới).
- Meta description giữ nguyên tuyệt đối, không sửa.

## Số liệu tự kiểm chứng (script, không ước lượng)
| Chỉ số | Trước (live) | Sau (file cập nhật) |
|---|---:|---:|
| Số H2 | 1 | 8 (1 tiêu đề + 6 câu hỏi + 1 FAQ) |
| Số từ phần nội dung | 465 | 1.330 |
| FAQ hiển thị / FAQPage schema | 4 / 4 | 7 / 7, khớp tuyệt đối |
| Meta description | 160 ký tự | 160 ký tự, nội dung không đổi (so khớp chuỗi = True) |
| Inline style | có | 0 |

Meta giữ nguyên: "Khám phá máy gia công CNC 5 trục 4 bàn thay dao tự động, lý tưởng cho chế biến gỗ chính xác cao. Tăng năng suất, giảm thời gian sản xuất với công nghệ hiện đại." (160 ký tự)

## Link nội bộ đã chèn (đã xác minh 200 ngày 14/12/2026)
1. https://daiphucvinh.com.vn/may-phay-cnc-router-3d-5axis-chuyen-dong-5-huong-truc-ht-master-a5s — 200
2. https://daiphucvinh.com.vn/may-phay-cnc-3d-5-truc-2-ban-thay-dao-tu-dong-pro-master-t1a5 — 200
3. https://daiphucvinh.com.vn/may-phay-cnc-router-4-truc-4-axis-thay-dao-tu-dong-atc-full-option-gia-cong-5-mat-ht-master-a5 — 200
4. https://daiphucvinh.com.vn/san-pham/may-phay-cnc-4-truc-16-dao/ — 200
5. https://daiphucvinh.com.vn/san-pham/may-gia-cong-trung-tam-cnc-router-116/ — 200

Không có URL ứng viên nào bị loại vì không xác minh được.

## Dữ kiện chờ xác nhận (không đưa vào nội dung mới)
1. **"4 bàn" trong tên máy vs thông số:** thông số chỉ ghi 4 trục dao, 8 dầm cốc hút, 16 cốc hút (2x8), bàn hút chân không — không mô tả 4 bàn làm việc riêng. FAQ cũ "4 bàn cho phép gia công liên tục, xử lý nhiều vật liệu cùng lúc" và "tăng hiệu suất lên đến 50%" không có căn cứ trong thông số nên đã bỏ khỏi FAQ mới; cần kỹ sư xác nhận cấu trúc bàn thật và có khôi phục claim 50% hay không.
2. **"Thay dao 4x8 dao":** chưa rõ là 4 trục × 8 dao dự trữ hay cấu hình khác; nội dung mới chỉ ghi đúng nguyên văn "cấu hình 4x8 dao" và nêu cần xác nhận trước khi chốt.
3. **Kích thước máy** live ghi "4.6L*2.93W*3.03H (đóng công opentop)" — đơn vị mét suy từ ngữ cảnh, đã viết 4,6×2,93×3,03 m trong đoạn chọn máy; cần xác nhận đơn vị.
4. Hai ảnh banner giữ từ live chưa được nhìn duyệt nội dung (chỉ kiểm tra HTTP 200); alt mới giả định ảnh là máy WM-3216ATC4/5A.

## Checklist thao tác CMS cho Hải Triều
- [ ] Mở sản phẩm WM-3216ATC4/5A, sao lưu nội dung + SchemaLD hiện tại trước khi sửa.
- [ ] Dán `noi-dung-cap-nhat.html` vào trường nội dung mô tả sản phẩm (thay phần đặc điểm/thông số/FAQ cũ; giữ nguyên khối thông tin thương hiệu/giá/nút báo giá do template sinh nếu CMS tách riêng).
- [ ] Dán `faq-schema.json` (bọc `<script type="application/ld+json">...</script>` nếu trường SchemaLD yêu cầu) thay FAQPage cũ 4 câu; không để trùng 2 FAQPage.
- [ ] Không sửa meta description (giữ nguyên 160 ký tự hiện tại) và không sửa title/H1.
- [ ] Nhìn duyệt 2 ảnh, kiểm tra TOC nhảy đúng mục, accordion FAQ mở/đóng, nút "Gọi ngay Hotline" mở popup (data-fancybox còn nguyên sau khi lưu qua CKEditor).
- [ ] Xác nhận 4 mục "chờ xác nhận" ở trên với kỹ sư; nếu cấu trúc bàn/claim 50% đúng, bổ sung lại vào FAQ và đồng bộ schema.
- [ ] Sau khi đăng: kiểm tra live H2/FAQ schema bằng Rich Results Test, báo lại để HAKU nghiệm thu live.
