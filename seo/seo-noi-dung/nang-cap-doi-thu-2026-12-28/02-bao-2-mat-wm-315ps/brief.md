# Brief nâng cấp trang bào 2 mặt cưa chẻ phôi WM-315PS — 28/12/2026

Căn cứ: báo cáo audit đối thủ tuần 28/12/2026
(`project-daiphucvinh-com-vn/seo/phan-tich-seo/doi-thu/bao-cao-tuan-2026-12-28.md`),
ưu tiên cao 2, Hải Triều đã duyệt. Chuẩn viết:
`seo-repo/seo-noi-dung/chuan-viet-noi-dung-danh-muc-va-bai-viet.md`
(khối A định nghĩa, B best-for/không-phù-hợp, C báo giá, E bảng trích xuất).
**Chưa sửa live, chưa push GitHub.**

Trang mình: https://daiphucvinh.com.vn/may-bao-2-mat-cua-che-phoi-nhieu-luoi-phoi-ngan-wm-315ps
(live 28/12/2026: 2 H2, meta 127 ký tự, FAQ schema 3 câu, audit ghi ~2.208 từ
toàn trang gồm menu/footer).

## Đối chiếu đối thủ — học cấu trúc, không chép nội dung/thông số

Trang Quốc Duy `quocduy.com.vn/may-bao-2-mat-cua-che-phoi-nhieu-luoi/`
(audit 28/12: ~4.202 từ toàn trang, 8 H2, meta 160, không FAQ schema).
Cấu trúc học được: đặc điểm máy → thông số kỹ thuật → báo giá → FAQ.
Bài mới giữ khung đó và nâng theo chuẩn nhà: H2 dạng câu hỏi, khối trả lời
40–60 từ đầu mỗi H2, best-for/không-phù-hợp, bảng so sánh với máy của mình,
FAQ hiển thị == schema (lợi thế đối thủ chưa có), meta 155 ký tự.
Không lấy bất kỳ thông số, câu chữ hay model nào của đối thủ vào bài;
kiểm tự động: 0 lần nhắc Quốc Duy/model của họ trong nội dung.

## Nguồn dữ kiện (crawl raw HTML 28/12/2026)

Bản trích text bỏ hai pane tab nên đã tải HTML gốc và trích đúng
`#tabs-desc1` + `#tabs-tskt` theo bài học 17/12/2026 trong
`seo/cong-cu/README.md`:

- `#tabs-desc1` WM-315PS: Thương hiệu Woodmaster - Trung Quốc, mã WM-315PS,
  bảo hành 12 tháng, giá Liên hệ. Pane này **không có** trường Tình trạng và
  không có mục Đặc điểm nổi bật.
- `#tabs-tskt` WM-315PS (19 dòng + dao/lưỡi kèm theo): chiều rộng làm việc
  20–150mm; chiều dày 6–80mm; dài ngắn nhất 100mm; tốc độ 0–25m/phút;
  motor bào dưới 4kW, trên 5,5kW, trục bào 7.000 vòng/phút, cốt 40mm;
  motor cưa 11kW, trục cưa 3.800 vòng/phút, lưỡi 230mm, trục cưa 35mm;
  motor đưa phôi 2,2kW, nâng hạ 0,37kW, tổng công bố 23,44kW;
  họng hút D150 x1 và D120 x2; kích thước 2.200x1.100x1.400mm;
  nặng 1.200kg; kèm 2 dao bào xoắn ốc + 5 lưỡi cưa.
- Trang so sánh của mình: máy bào 2 mặt dao xoắn tải nặng WM-450ARD
  (`/may-bao-2-mat-dao-xoan-tai-nang-450mm-wm-450ard`, raw HTML cùng ngày):
  khổ 455mm, dày 9–200mm, phôi ngắn nhất 260mm, trục dao 5.800 vòng/phút,
  cuốn phôi 8–18m/phút, dao xoắn hạt 30x12mm, chỉnh dày bằng điện,
  tốc độ đưa phôi bằng biến tần. Bài dùng bảng `#tabs-tskt`, không dùng FAQ
  của trang đó (FAQ ghi khổ 450mm và công suất khoảng 15HP, lệch bảng).
- Internal link thật, đều HTTP 200 kiểm 28/12/2026: danh mục
  `/san-pham/may-bao-2-mat-33/`, trang WM-450ARD, chính trang WM-315PS
  (link bọc ảnh).
- Ảnh máy thật: `wm-315ps_52357.jpg` và `wm-450ard_44008.jpg` (bản độ nét
  cao dấu `_`), HTTP 200, đã mở nhìn duyệt — model đọc rõ trên thân máy,
  ảnh sản phẩm nền trắng, caption không gọi là ảnh showroom/bàn giao.
- Video `rw7pYUgiW_U` đang nhúng sẵn trên trang live, caption theo tiêu đề
  ghi ở alt thumbnail của trang; nhúng lại dạng iframe cổ điển 560x315.

## Cấu trúc bài mới

H2 tiêu đề + hook + khối định nghĩa A (55 từ) + phân định với bào dao xoắn
thường/cưa rong + TOC anchor 9 mục. Chín H2 câu hỏi: nguyên lý bào + cưa
chẻ một lần gá; best-for/không-phù-hợp phôi ngắn (khối B) kèm bảng chọn
nhanh điều kiện → lựa chọn → lý do → loại trừ; so sánh WM-315PS với
WM-450ARD (bảng E 5 cột chuẩn); thông số `fv-spec` trích nguyên bảng thật
+ checklist kỹ sư; yếu tố báo giá/hao mòn/giao lắp (khối C, không giá số);
lỗi thường gặp 4 H3 theo khuôn dấu hiệu → nguyên nhân → cách tránh; vì sao
mua tại Đại Phúc Vinh CNC; showroom bằng token `[HE_THONG_SHOWROOM]`;
FAQ 8 câu hiển thị == schema + CTA sau FAQ hotline 0918 744 343.
CTA giữa bài sau mục so sánh. Cụm ngành "chế biến gỗ" 5 lần dạng biến thể
tự nhiên. Bài 3.458 từ hiển thị (gồm TOC, bảng, FAQ) — không đua độ dài
với đối thủ, độ sâu đến từ thông số thật và bảng so sánh của mình.

Fan-out đã phủ trong cùng bài: máy là gì (định nghĩa + FAQ 1), nguyên lý
một lần gá (H2 1), phôi ngắn nhất/dày/tốc độ (H2 2, 4, FAQ 2–3), dao/lưỡi
kèm theo (H2 1, 4, FAQ 4), khác bào dao xoắn thường (H2 3, FAQ 5),
giá/báo giá (H2 5, FAQ 6), giao lắp (H2 5, FAQ 7), bảo hành/hotline
(H2 7, FAQ 8), lỗi vận hành phôi ngắn (H2 6). Câu hỏi đa điều kiện
(phôi ngắn + cần chẻ thanh / phôi bản rộng chỉ định dày / phôi cong chưa
thẩm) trả lời ở bảng chọn nhanh H2 2.

## Cổng kiểm tự chạy (28/12/2026)

Script `seo/cong-cu/kiem-tra-goi-danh-muc.py` trên `goi-wm-315ps.csv`:
**17 PASS, 0 WARN, 0 FAIL** (mã thoát 0). Gồm: CSV 18 cột UTF-8 không BOM;
FAQ hiển thị 8 == SchemaNew 8 khớp từng câu; CTA cuối FAQ đúng vị trí +
link Fancybox nguyên mẫu; meta 155 ký tự; TOC 9/9 anchor khớp id H2;
0 inline style; "chế biến gỗ" 5 lần; đoạn đầu mọi H2 53–60 từ;
token showroom đúng 1; đoạn trích đứng độc lập đạt; điểm văn phong AI 0,0;
khối A/B/C/D/E/K đạt.

Kiểm bổ sung tự chạy: đáp án FAQ hiển thị khớp schema từng câu (script cổng
chỉ so câu hỏi); HTML cân bằng thẻ, không thẻ chưa đóng; file HTML khớp
nguyên văn cột ContentNew trong CSV; 3 internal link + 2 ảnh HTTP 200;
hotline 0918 744 343 xuất hiện 5 lần, "bảo hành 12 tháng" 4 lần;
0 giá số, 0 marker chờ trong nội dung đăng.

## Điểm cần Hải Triều xác nhận trước khi dán CMS

1. **Chiều rộng làm việc 20–150mm** trong bảng thật: đây là chiều rộng phôi
   đưa vào, chiều rộng thanh sau chẻ hay dải điều chỉnh vị trí lưỡi? Bài
   chỉ trích nguyên văn trong bảng `fv-spec`, không dùng con số này trong
   văn xuôi/meta/FAQ để tránh khẳng định sai. Anh xác nhận ý nghĩa đúng,
   em bổ sung vào mục best-for nếu cần.
2. **Tổng công suất công bố 23,44kW** lệch tổng các motor thành phần
   (4 + 5,5 + 11 + 2,2 + 0,37 = 23,07kW; chênh đúng 0,37kW của motor nâng
   hạ). Bài ghi "tổng công suất công bố" theo bảng thật; anh xác nhận con
   số đúng để sửa cả trang live nếu bảng gốc sai.
3. Họng hút bụi bảng thật có 2 dòng trùng nhãn (D150 x1, D120 x2); bài gộp
   thành một dòng "D150 x 1 và D120 x 2" — xác nhận đúng cấu hình họng hút.
4. Token `[HE_THONG_SHOWROOM]` trong nội dung trang **sản phẩm**: template
   chi tiết sản phẩm có render token này như trang danh mục không? Nếu
   không, token sẽ hiện nguyên văn trên trang — cần anh/CMS xác nhận trước
   khi dán, hoặc bỏ H2 showroom + token khỏi bản dán.
5. Trường dán CMS: ContentNew dán vào trường nội dung chi tiết nào của
   trang sản phẩm, SchemaNew dán cột nào để thay FAQ schema 3 câu hiện tại,
   và meta mới (155 ký tự) ghi đè meta 127 ký tự hiện tại.
6. Video `rw7pYUgiW_U`: xác nhận thuộc kênh chính thức của công ty (em giữ
   video đang nhúng trên trang live, chưa kiểm oEmbed độc lập).
7. Sau khi dán: nghiệm thu live TOC bấm nhảy, CTA popup hotline mở/đóng,
   FAQ hiển thị == schema trên trang thật, 0 inline style, rồi bắn IndexNow
   theo quy trình.

## File trong gói

- `noi-dung-wm-315ps.html` — nội dung sẵn dán CMS (khớp cột ContentNew).
- `goi-wm-315ps.csv` — gói 18 cột chuẩn plan v5 (meta, ShortContentNew,
  ContentNew, SchemaNew FAQPage bọc sẵn thẻ script).
- `meta-faq-wm-315ps.csv` — bảng meta + 8 cặp FAQ hiển thị/schema để đối
  chiếu nhanh khi dán.
- `brief.md` — file này.
