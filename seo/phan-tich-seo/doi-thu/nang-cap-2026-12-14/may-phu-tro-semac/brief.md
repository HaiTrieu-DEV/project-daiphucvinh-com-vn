# Brief Gói 6 — Máy phụ trợ SEMAC (14/12/2026)

## Trang đích + crawl live
Crawl live khoảng **08:52 giờ VN 14/12/2026** (sitemap 1.978 URL + 12 trang chi tiết).
Chi tiết đối chiếu: `bao-cao-doi-chieu-4-chu-de.md` cùng thư mục.

Danh mục (CSV 18 cột/1 dòng + preview):
1. https://daiphucvinh.com.vn/san-pham/may-khoan-lien-ket-44/ → `dm-may-khoan-lien-ket-44.csv`
2. https://daiphucvinh.com.vn/san-pham/may-khoan-ban-ghe-115/ → `dm-may-khoan-ban-ghe-115.csv`
3. https://daiphucvinh.com.vn/san-pham/may-bao-4-mat-34/ → `dm-may-bao-4-mat-34.csv`
4. https://daiphucvinh.com.vn/san-pham/may-cua-rong-nhieu-luoi-26/ → `dm-may-cua-rong-nhieu-luoi-26.csv`

Trang sản phẩm (nội dung HTML + FAQ schema JSON + preview):
5. https://daiphucvinh.com.vn/san-pham/may-khoan-lien-ket-6-gian-tu-dong-bang-tai-11782.html (Z6AT) → `sp-may-khoan-lien-ket-6-gian-z6at-*`
6. https://daiphucvinh.com.vn/san-pham/may-khoan-2-dau-2-chieu-tu-dong-nap-phoi-11697.html (WM-2T2A) → `sp-may-khoan-2-dau-2-chieu-wm-2t2a-*`
7. https://daiphucvinh.com.vn/may-bao-4-mat-4-truc-nap-phoi-tu-dong-phoi-ngan-wm-412va → `sp-may-bao-4-mat-phoi-ngan-wm-412va-*`
8. https://daiphucvinh.com.vn/san-pham/may-cua-rong-ripsaw-cnc-5-luoi-1-co-dinh-4-di-chuyen-11618.html (MJSY845) → `sp-may-cua-rong-ripsaw-cnc-5-luoi-mjsy845-*`

## Độ lệch so với tài liệu/plan (live thắng)
- **Khoan liên kết:** plan v5 ghi "chưa đăng lại, live bản gốc", ContentNew plan
  4.255 từ + FAQ 8. Live 14/12 là bản rút gọn khác plan: 3.188 từ biên tập, FAQ 5,
  TOC list thuần, H2 chưa có id. CSV gói này dựng từ **nội dung live** (khối showroom
  render đổi lại thành token `[HE_THONG_SHOWROOM]`, gỡ inline style trên ảnh, thêm
  id H2 + TOC fv-toc), không ghi đè bằng bản plan dài hơn.
- Ba danh mục còn lại live khớp ContentNew plan v5 100% theo so khớp văn bản
  (trừ khối showroom render) — CSV lấy plan làm nền đúng quy tắc.
- **Z6AT:** FAQ cũ ghi công suất 3–5kW, bảng thông số ghi 16kW. Bản mới lấy 16kW
  theo bảng thông số, FAQ ghi rõ điểm sửa này.
- **MJSY845:** title/FAQ cũ ghi "cưa rồng"; bản mới dùng "cưa rong". Title trang
  không sửa trong gói (chỉ meta + nội dung + FAQ) — Hải Triều cân nhắc sửa title khi đăng.
- Cưa rong nhiều lưỡi: bản plan còn 12 inline style cũ; CSV mới đã gỡ toàn bộ.

## Việc đã làm
### Danh mục (cả 4)
- Thêm 1 H2 chủ đề SEMAC trước mục Showroom/FAQ + mục TOC liên kết tương ứng:
  so sánh khoan liên kết 4/5/6 giàn; khoan chân ghế hai chiều (WM-2T2A vs FC-3WD);
  bào 4 mặt phôi ngắn theo chiều dài phôi ngắn nhất (WM-412VA vs WM-415GH);
  cưa rong CNC lưỡi di động (MJSY845 1 cố định + 4 di động).
- Chèn khối trả lời trực tiếp 47–60 từ ở đầu mỗi H2 chính hiện có (giữ nguyên đoạn
  cũ phía sau), chưng cất từ chính nội dung mục đó, không thêm dữ kiện mới.
- FAQ hiển thị 5 → **8 câu** (giữ 5 câu cũ nguyên văn, thêm 3 câu chủ đề từ thông
  số sản phẩm thật), SchemaNew khớp 1:1. Meta giữ nguyên (154–158, trong chuẩn).
- Chỉ sửa cột ContentNew, SchemaNew, FAQ schema (câu), Số từ, Trạng thái live,
  Việc còn lại. Token `[HE_THONG_SHOWROOM]` giữ nguyên dạng token, đúng 1 lần/trang.

### Trang sản phẩm (cả 4)
- Cấu trúc 3 H2 nội dung + H2 FAQ (trước: 0 H2 nội dung), mỗi H2 mở đầu bằng khối
  trả lời trực tiếp 48–60 từ, bảng thông số lấy nguyên từ trang live, link nội bộ
  về danh mục + model đối chiếu.
- FAQ 3–4 → **7 câu** hiển thị == schema; meta viết lại về chuẩn 150–160 (bảng dưới).
- Khi đăng phải giữ nguyên ảnh, bảng giá/tình trạng và video hiện có trên live;
  file gói thay phần mô tả biên tập + FAQ + SchemaLD + meta.

## Số liệu tự kiểm chứng (script trên file đầu ra, không ước lượng)
| Trang | Từ biên tập trước → sau | FAQ hiển thị == schema | Meta trước → sau |
|---|---|---|---|
| DM khoan liên kết 44 | 3.188 → 4.330 | 8 == 8 khớp từng câu/trả lời | 156 → 156 (giữ) |
| DM khoan bàn ghế 115 | 3.215 → 4.301 | 8 == 8 khớp | 155 → 155 (giữ) |
| DM bào 4 mặt 34 | 2.681 → 3.638 | 8 == 8 khớp | 154 → 154 (giữ) |
| DM cưa rong nhiều lưỡi 26 | 1.652 → 2.449 | 8 == 8 khớp | 158 → 158 (giữ) |
| SP Z6AT | ~345 → 1.031 | 7 == 7 khớp | 145 → 158 |
| SP WM-2T2A | ~343 → 935 | 7 == 7 khớp | 116 → 154 |
| SP WM-412VA | ~262 → 883 | 7 == 7 khớp | 147 → 154 |
| SP MJSY845 | ~349 → 955 | 7 == 7 khớp | 163 → 156 |

- Khối trả lời trực tiếp: danh mục 47–60 từ ở đầu mọi H2 chính (trừ H2 tiêu đề bài,
  Showroom, FAQ); sản phẩm 48–60 từ ở đầu cả 3 H2 nội dung. Đo bằng script lấy
  đoạn `<p>` đầu tiên sau từng H2 trong file đầu ra.
- CSV: đúng 1 dòng/18 cột mỗi file; HTML mới 0 inline style; token showroom đúng
  1 lần mỗi danh mục, không còn khối showroom render trong ContentNew.
- Số từ "trước" của sản phẩm đếm phần biên tập trích được từ live (đặc điểm +
  thông số + FAQ cũ); "sau" đếm file nội dung mới (gồm bảng thông số + FAQ 7 câu).

Meta mới trang sản phẩm:
- Z6AT (158): "Máy khoan liên kết 6 giàn Z6AT băng tải tự động, 132 mũi khoan, chi tiết dài 220–2500mm, tốc độ làm việc 10–30 thanh/phút. Xem thông số tại Đại Phúc Vinh CNC."
- WM-2T2A (154): "Máy khoan 2 đầu 2 chiều WM-2T2A Woodmaster nạp phôi tự động, chi tiết dài 200–2000mm, rộng 30–120mm, dày 15–35mm. Xem bảng thông số tại Đại Phúc Vinh CNC."
- WM-412VA (154): "Máy bào 4 mặt phôi ngắn WM-412VA Woodmaster 4 trục, phôi ngắn nhất 120mm, rộng 20–120mm, nạp phôi tự động 6–30 m/phút. Xem thông số tại Đại Phúc Vinh CNC."
- MJSY845 (156): "Máy cưa rong ripsaw CNC 5 lưỡi MJSY845 gồm 1 lưỡi cố định, 4 lưỡi di động, chiều rộng làm việc 450mm, dày phôi 10–100mm. Xem thông số tại Đại Phúc Vinh CNC."

## Dữ kiện chờ xác nhận (không đưa vào nội dung)
1. **Khoan chân ghế 2 chiều:** WM-2T2A có được định vị/bán cho chân ghế không, hay
   có model khoan chân ghế 2 chiều thật khác? Nếu có model thật (thông số, ảnh),
   mới mở trang/chủ đề riêng; hiện nội dung chỉ nói chi tiết thanh trong dải kích thước.
2. **Cưa rong CNC 3 lưỡi:** có bán model 3 lưỡi thật không, hay MJSY845 chạy cấu
   hình 3 lưỡi chính thức được không? Chưa có xác nhận thì không tạo trang 3 lưỡi.
3. **Z6AT công suất:** xác nhận 16kW (bảng thông số) là đúng để chốt sửa FAQ cũ 3–5kW.
4. **WM-415GH** (meta 172, FAQ 4) và **FC-3WD** (meta 80, FAQ 3), **WM-525MSA**:
   chưa làm gói riêng đợt này; xác nhận có đưa vào đợt chuẩn hóa trang sản phẩm tiếp theo không.
5. **MJSY845 title** còn chữ "cưa rồng" trên live — xác nhận sửa title khi đăng gói.

## Checklist thao tác CMS cho Hải Triều
- [ ] 4 danh mục: nhập ContentNew + SchemaNew từ CSV tương ứng (FAQ 8 câu), meta
      giữ nguyên; kiểm tra token `[HE_THONG_SHOWROOM]` render đúng, TOC nhảy tới
      mục chủ đề mới, FAQ hiển thị đủ 8 câu.
- [ ] Riêng khoan liên kết: bản CSV dựng từ live rút gọn hiện tại, không phải bản
      plan 4.255 từ — xác nhận giữ hướng này trước khi đăng.
- [ ] 4 trang sản phẩm: dán nội dung `-noi-dung.html` vào mô tả, **giữ nguyên ảnh,
      giá/tình trạng, video hiện có**; thay SchemaLD FAQ bằng `-faq-schema.json`
      (7 câu); cập nhật meta theo bảng trên.
- [ ] Sau đăng: mở live kiểm tra FAQ 8/8 danh mục, 7/7 sản phẩm, link danh mục ↔
      sản phẩm bấm được, meta hiển thị đúng độ dài.
- [ ] Trả lời mục chờ xác nhận 1–3 để quyết định mở chủ đề riêng hay giữ nguyên.


> Cập nhật 15/12/2026: đã bổ sung lớp từ khóa ngành "chế biến gỗ" theo chuẩn viết mới (chi tiết vị trí sửa trong brief đợt bổ sung 8 dòng). CSV + preview trong gói này là bản mới nhất để đăng CMS.


> Cập nhật 15/12/2026: đã bổ sung lớp từ khóa ngành "chế biến gỗ" theo chuẩn viết mới (chi tiết vị trí sửa trong brief đợt bổ sung 8 dòng). CSV + preview trong gói này là bản mới nhất để đăng CMS.


> Cập nhật 15/12/2026: đã bổ sung lớp từ khóa ngành "chế biến gỗ" theo chuẩn viết mới (chi tiết vị trí sửa trong brief đợt bổ sung 8 dòng). CSV + preview trong gói này là bản mới nhất để đăng CMS.

> Rà soát văn phong AI 15/12/2026 (dm-may-khoan-ban-ghe-115): viết lại 14 câu gạch dài chèn giải thích bằng dấu phẩy/hai chấm/ngoặc đơn/tách câu, đồng bộ FAQ sang SchemaNew. Điểm AI 9,5 → 2,0; gạch dài 22 → 7 lần (còn lại: 2 tên model trong bảng, 1 CTA, 4 câu nhấn ý); in đậm 19 thẻ (4,4/1.000 từ) không đổi; số từ 4.326 → 4.321; cụm "chế biến gỗ" giữ 7 lần; meta/bảng/TOC/CTA/thông số không đổi. CSV + preview trong gói này là bản mới nhất để đăng CMS; chi tiết trong notes của đợt bổ sung 8 dòng.
