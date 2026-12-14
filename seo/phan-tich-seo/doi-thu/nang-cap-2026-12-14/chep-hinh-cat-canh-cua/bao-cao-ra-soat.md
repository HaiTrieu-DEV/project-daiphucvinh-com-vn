# GÓI 5 — Báo cáo rà soát chép hình trong/ngoài + CNC cắt 4 cạnh cửa

- Site: daiphucvinh.com.vn. Crawl live ngày 14/12/2026, khoảng 08:52–08:58 (Asia/Bangkok).
- Căn cứ: báo cáo tuần `seo/phan-tich-seo/doi-thu/bao-cao-tuan-2026-12-14.md` Phần 1.1, 3 (ưu tiên trung bình #5); snapshot `seo/du-lieu/doi-thu/quoc-duy/2026-12-14.json`.
- Cách rà soát: lấy sitemap live của mình (1.978 URL, khớp báo cáo tuần), lọc slug chứa `chep-hinh`, `tubi` (danh mục), `cat-4-canh/4-canh` (loại trang không liên quan: bào 4 cạnh, phun sơn UV 4 cạnh, ghép tấm 4 cạnh, V-cat 45°), crawl từng trang; crawl trực tiếp 4 trang Quốc Duy nêu trong báo cáo để đối chiếu.
- Số từ trong bảng là tổng trang gồm menu/footer/sản phẩm liên quan, chỉ so sánh tương đối cùng cách đo. Cột "chép hình trong"/"cắt 4 cạnh" là số lần xuất hiện cụm từ trong text hiển thị toàn trang (gồm menu/liên quan).

## 1. Toàn bộ URL đã rà soát (34 trang, tất cả HTTP 200)

Nhóm: `cat` = danh mục tubi/chép hình của mình (4), `chep` = trang sản phẩm chép hình của mình (17),
`cat4` = trang cắt 4 cạnh của mình (9), `comp` = trang Quốc Duy đối chiếu (4).

| Nhóm | URL | Status | Title | Meta (ký tự) | H1 | H2 | FAQ schema | Từ (tổng trang) | "chép hình trong" | "cắt 4 cạnh" |
|---|---|---:|---|---:|---:|---:|---|---:|---:|---:|
| cat | https://daiphucvinh.com.vn/san-pham/may-phay-tubi-router-9/ | 200 | Máy Phay Tubi Router - Phay Định Hình & Soi Chỉ Gỗ Tự Nhiên \| Đại Phúc Vinh CNC | 155 | 1 | 13 | Có | 5554 | 0 | 4 |
| cat | https://daiphucvinh.com.vn/san-pham/may-phay-tubi-truc-dung-66/ | 200 | Máy Phay Tubi Trục Đứng - Soi Chỉ & Định Hình Cạnh Gỗ Chuẩn Xưởng Mộc \| Đại Phúc Vinh CNC | 150 | 1 | 13 | Có | 5351 | 0 | 0 |
| cat | https://daiphucvinh.com.vn/san-pham/may-phay-tubi-cnc-67/ | 200 | Máy Phay Tubi CNC - Phay Định Hình Theo Chương Trình, Lặp Lại Chính Xác \| Đại Phúc Vinh CNC | 153 | 1 | 13 | Có | 5507 | 0 | 2 |
| cat | https://daiphucvinh.com.vn/san-pham/may-phay-tuapi-chep-hinh-cnc-68/ | 200 | Máy Phay Tuapi Chép Hình CNC - Chép Hình Chi Tiết Cong & Định Hình Hàng Loạt \| Đại Phúc Vinh CNC | 158 | 1 | 4 | Có | 3469 | 0 | 0 |
| chep | https://daiphucvinh.com.vn/may-phay-tubi-chep-hinh-2-dao-1-cha-nham-wm-28t2s | 200 | Máy phay Tubi chép hình 2 dao 1 chà nhám Woodmaster WM-28T2S chính hãng | 151 | 1 | 1 | Có | 2138 | 0 | 0 |
| chep | https://daiphucvinh.com.vn/may-phay-ranh-chep-hinh-tu-dong-wm-500ac | 200 | Máy Phay Rãnh Chép Hình Tự Động WM-500AC \| Tốc Độ 16,000v/ph | 149 | 1 | 1 | Có | 2072 | 0 | 0 |
| chep | https://daiphucvinh.com.vn/may-phay-tubi-chep-hinh-cnc-2-truc-nap-phoi-tu-dong-wm-350t2-cnc | 200 | Máy phay CNC chuyên làm khay dĩa thớt WM-350T2-CNC 2 trục tự động | 157 | 1 | 2 | Có | 2267 | 0 | 2 |
| chep | https://daiphucvinh.com.vn/may-phay-tubi-chep-hinh-nap-phoi-tu-ong-wm-300tah | 200 | Máy Phay Tubi Chép Hình WM-300TAH - Nạp Phôi Tự Động Woodmaster Chất Lượng Cao | 151 | 1 | 2 | Có | 2124 | 0 | 0 |
| chep | https://daiphucvinh.com.vn/may-phay-tubi-chep-hinh-tron-2-truc-wm-28t2 | 200 | máy phay tupi chép hình tròn hai trục WM-28T2 Woodmaster | 161 | 1 | 1 | Có | 2177 | 0 | 2 |
| chep | https://daiphucvinh.com.vn/may-cha-nham-canh-chep-hinh-tu-ong-wm-s100a.html | 200 | Máy Chà Nhám Cạnh Chép Hình Tự Động WM-S100A Woodmaster 2025 - Giá Tốt Nhất | 177 | 1 | 1 | Có | 2141 | 0 | 0 |
| chep | https://daiphucvinh.com.vn/san-pham/may-phay-tubi-chep-hinh-tu-dong-2-dao-wm-400ta.html | 200 | Máy Phay 2 Dao WM-400TA - Chép Hình Tự Động Tốc Độ Cao \| Giải Pháp Đồ Gỗ Tự Động Hoá | 136 | 1 | 2 | Có | 2174 | 0 | 0 |
| chep | https://daiphucvinh.com.vn/san-pham/may-phay-tubi-chep-hinh-tu-dong-nap-phoi.html | 200 | Máy Phay Tubi Chép Hình Tự Động Nạp Phôi - Thiết Bị Chế Biến Gỗ Hiệu Quả Cao | 166 | 1 | 2 | Có | 2334 | 0 | 0 |
| chep | https://daiphucvinh.com.vn/san-pham/may-phay-tubi-chep-hinh-2-dao-2-cha-nham.html | 200 | Máy Phay Tubi Chép Hình 2 Dao 2 Chà Nhám Woodmaster Cao Cấp \| Báo Giá Tốt Nhất | 79 | 1 | 1 | Có | 2170 | 0 | 0 |
| chep | https://daiphucvinh.com.vn/san-pham/may-phay-chep-hinh-chan-ghe-2-truc-2000mm-.html | 200 | Máy Phay Chép Hình CNC 2 Trục 2000mm: Sao Chép Chân Ghế Chính Xác 100% | 101 | 1 | 1 | Có | 2159 | 0 | 2 |
| chep | https://daiphucvinh.com.vn/san-pham/may-chep-hinh-2-mat-cnc-tdv2-1520.html | 200 | Máy Chép Hình 2 Mặt CNC TDV2-1520: Chép Hình Chính Xác Tuyệt Đối Cho Ngành Gỗ | 126 | 1 | 1 | Có | 2297 | 0 | 2 |
| chep | https://daiphucvinh.com.vn/san-pham/may-phay-tubi-chep-hinh-cha-nham-tu-dong.html | 200 | Máy Tubi Chép Hình Chà Nhám Tự Động - Thiết Bị Chế Biến Gỗ Hiện Đại | 148 | 1 | 2 | Có | 2313 | 0 | 3 |
| chep | https://daiphucvinh.com.vn/san-pham/may-chep-hinh-2-truc-cha-nham-100-inch-273.html | 200 | Máy Chép Hình 2 Trục + Chà Nhám 100 Inch: Gia Công Nội Thất Gỗ Tinh Xảo | 116 | 1 | 1 | Có | 2237 | 0 | 0 |
| chep | https://daiphucvinh.com.vn/san-pham/may-phay-tubi-chep-hinh-tu-dong-45.html | 200 | Máy Phay Chép Hình CNC 4 Dao Chà Nhám 2500mm: Giải Pháp Tối Ưu Cho Nội Thất Gỗ Phức Tạp | 114 | 1 | 5 | Có | 3310 | 0 | 0 |
| chep | https://daiphucvinh.com.vn/san-pham/may-phay-tubi-chep-hinh-cha-nham-80-inch-599.html | 200 | Máy Phay Tubi Chép Hình 80 Inch Tự Động: Phay & Chà Nhám Hai Trong Một | 139 | 1 | 2 | Có | 2351 | 0 | 0 |
| chep | https://daiphucvinh.com.vn/san-pham/may-phay-chep-hinh-cnc-2-truc-tu-dong-271.html | 200 | Máy Phay Chép Hình CNC 2 Trục Tự Động Đại Phúc Vinh - Gia Công Chính Xác Gỗ | 161 | 1 | 2 | Có | 2237 | 0 | 0 |
| chep | https://daiphucvinh.com.vn/san-pham/may-danh-tubi-chep-hinh-28-inch-269.html | 200 | Máy Đánh Tubi Chép Hình 28 Inch: Sao Chép Chính Xác Chân Ghế, Lưng Ghế Gỗ | 128 | 1 | 1 | Có | 2270 | 0 | 0 |
| cat4 | https://daiphucvinh.com.vn/may-cat-4-canh-van-tu-dong-full-auto-wm-48-4sl | 200 | Máy cắt 4 cạnh ván tự động Woodmaster WM-48-4SL \| Chính hãng, Giá tốt | 149 | 1 | 1 | Có | 2253 | 0 | 7 |
| cat4 | https://daiphucvinh.com.vn/may-cnc-cat-4-canh-canh-cua-tu-dong-4-cum-cat-ht-d3100s4 | 200 | Máy CNC Cắt 4 Cạnh Cánh Cửa Tự Động Holztek - Giải Pháp Siêu Năng Suất | 147 | 1 | 1 | Có | 2211 | 0 | 7 |
| cat4 | https://daiphucvinh.com.vn/may-cnc-cat-4-canh-canh-cua-tu-dong-tai-nang-ht-d3100s | 200 | Máy CNC cắt 4 cạnh cánh cửa tự động tải nặng Holztek \| Chính Xác - Năng Suất Cao | 161 | 1 | 2 | Có | 2270 | 0 | 10 |
| cat4 | https://daiphucvinh.com.vn/may-cua-cnc-cat-4-canh-canh-cua-tu-ong-ht-d2800s | 200 | Máy cưa CNC cắt 4 cạnh cánh cửa tự động HT-D2800S HOLZTEK | 202 | 1 | 2 | Có | 2516 | 0 | 17 |
| cat4 | https://daiphucvinh.com.vn/san-pham/may-cat-van-4-canh.html | 200 | Máy Cắt Ván 4 Cạnh Chính Xác Cao - Thiết Bị Chế Biến Gỗ Chuyên Nghiệp | 150 | 1 | 1 | Có | 2079 | 0 | 0 |
| cat4 | https://daiphucvinh.com.vn/san-pham/may-cua-cnc-cat-4-canh-canh-cua-tu-dong.html | 200 | Máy Cưa CNC Tự Động 4 Cạnh - Độ Chính Xác Cao, Tiết Kiệm Thời Gian | 102 | 1 | 2 | Có | 2197 | 0 | 6 |
| cat4 | https://daiphucvinh.com.vn/san-pham/may-cat-4-canh-canh-cua-tu-dong-11619.html | 200 | Máy Cắt 4 Cạnh Cửa Tự Động WM-24EC: Hiệu Suất Cao Cho Sản Xuất Cửa Gỗ | 91 | 1 | 1 | Có | 2140 | 0 | 3 |
| cat4 | https://daiphucvinh.com.vn/san-pham/may-cat-4-canh-canh-cua-tu-dong.html | 200 | Máy Cắt 4 Cạnh Tự Động WM-24EC WoodMaster - Giải Pháp Gia Công Cửa Gỗ Chính Xác | 119 | 1 | 1 | Có | 2172 | 0 | 8 |
| cat4 | https://daiphucvinh.com.vn/san-pham/he-thong-may-cat-2-dau-4-canh-tu-dong-789.html | 200 | Hệ Thống Máy Cắt 2 Đầu 4 Cạnh Tự Động: Hiệu Suất Vượt Trội Cho Ngành Gỗ | 133 | 1 | 3 | Có | 2402 | 0 | 3 |
| comp | https://quocduy.com.vn/may-chep-hinh-trong/ | 200 | MÁY CHÉP HÌNH TRONG \| MÁY GỖ QUỐC DUY | 155 | 1 | 1 | Không | 3543 | 8 | 0 |
| comp | https://quocduy.com.vn/may-chep-hinh-trong-2-dao/ | 200 | MÁY CHÉP HÌNH TRONG 2 DAO | 134 | 1 | 2 | Không | 3570 | 8 | 0 |
| comp | https://quocduy.com.vn/may-phay-router-chep-hinh-ngoai/ | 200 | MÁY PHAY ROUTER CHÉP HÌNH NGOÀI \| MÁY GỖ QUỐC DUY | 144 | 1 | 1 | Không | 3571 | 4 | 0 |
| comp | https://quocduy.com.vn/may-cnc-cat-4-canh/ | 200 | MÁY CNC CẮT 4 CẠNH CỬA TỰ ĐỘNG \| QUỐC DUY | 126 | 1 | 3 | Không | 3804 | 0 | 9 |

## 2. Hiện trạng trang chép hình của mình

- **4 danh mục** tubi/chép hình đều đã làm mới, meta 150–158 ký tự (đạt chuẩn), đều có FAQ schema:
  tubi router-9, tubi trục đứng-66, tubi CNC-67 (mỗi trang 13 H2, ~5.350–5.550 từ tổng trang) và
  **tuapi chép hình CNC-68 mỏng hơn rõ**: 4 H2, ~3.469 từ, FAQ schema 5 câu (chuẩn danh mục là 8 câu).
  Đối chiếu plan v5: dòng -68 ghi "Đã làm mới — live khớp bản chuẩn (H2 + FAQ trùng khớp, 1.431 từ)
  04/12/2026", meta live 158 khớp MetaDescription trong plan — không có độ lệch live/plan ở meta/title.
  Lưu ý slug danh mục dùng "tuapi" (may-phay-tuapi-chep-hinh-cnc-68) trong khi các danh mục còn lại
  dùng "tubi" — ghi nhận, không đề xuất đổi slug trong gói này.
- **17 trang sản phẩm chép hình**: model thật trên trang gồm WM-28T2S, WM-500AC, WM-350T2-CNC,
  WM-300TAH, WM-28T2, WM-S100A, WM-400TA, TDV2-1520 và các trang không mã model rõ trong title
  (2 dao 2 chà nhám, chân ghế 2 trục 2000mm, 100 inch, 80 inch, 28 inch…). Tất cả có FAQ schema,
  nhưng cấu trúc H2 mỏng: 16/17 trang chỉ có H2 FAQ (+ H2 video), chỉ 1 trang
  (may-phay-tubi-chep-hinh-tu-dong-45) có thêm H2 nội dung. Meta đạt chuẩn 150–160 chỉ 3/17 trang;
  các meta lệch nhất: 79 (2 dao 2 chà nhám), 101 (chân ghế 2000mm), 114 (trang -45), 116 (100 inch),
  177 (WM-S100A), 166 (tự động nạp phôi).
- Nội dung chép hình hiện tại tập trung chi tiết cong/chân ghế/lưng ghế/khay dĩa thớt/rãnh —
  **không trang nào trong 30 trang của mình đã crawl nhắc "chép hình trong" hay "chép hình ngoài"**
  (0 lần xuất hiện ở cả 30 trang).

## 3. Khoảng trống từ khóa 1: "chép hình trong" — CHƯA CÓ trang đích

Bằng chứng:
- Sitemap mình: 0 URL chứa `chep-hinh-trong` hoặc `chep-hinh-ngoai`; 30 trang liên quan đã crawl:
  0 lần xuất hiện hai cụm này trong text hiển thị.
- Đối thủ (snapshot 14/12/2026): cụm Quốc Duy có 14 URL `chep-hinh-trong`
  (quocduy.com.vn 7, semac.com.vn 4, cncnestingline.com 3) và 7 URL `chep-hinh-ngoai`.
  Ba trang mới 26/11/2026 đã crawl trực tiếp 14/12/2026:
  - https://quocduy.com.vn/may-chep-hinh-trong/ — H1 "MÁY CHÉP HÌNH TRONG", meta 155, 1 H2, không FAQ schema; model LH-23 theo meta, gia công tối đa 300 × 100 × 60mm theo trang.
  - https://quocduy.com.vn/may-chep-hinh-trong-2-dao/ — model SMMX 102C, meta 134, 2 H2, không FAQ schema; trang mô tả gia công "biên dạng trong sản phẩm", tối đa 380 × 100 × 40mm.
  - https://quocduy.com.vn/may-phay-router-chep-hinh-ngoai/ — meta 144, 1 H2, không FAQ schema; định hình phôi nhỏ (muỗng, thìa), tối đa 330 × 100 × 40mm.
  (Thông số trên là của đối thủ, chỉ ghi để hiểu ý định tìm kiếm, không dùng cho nội dung của mình.)
- Ý định tìm kiếm: "chép hình trong" = máy gia công biên dạng phía trong của phôi nhỏ
  (đối lập "chép hình ngoài" = biên dạng ngoài), khác nhóm chép hình chân ghế/chi tiết cong
  khổ lớn mà mình đang có trang.
- **Chưa xác minh được mình có máy chép hình trong thật hay không.** Ba trang gần nhất đã kiểm tra
  nội dung chi tiết: WM-500AC (phay rãnh chép hình), WM-350T2-CNC (khay/dĩa/thớt 350 × 300mm),
  TDV2-1520 (chép hình 2 mặt) — cả ba đều không tự mô tả là chép hình trong/biên dạng trong.
  Không đủ căn cứ để khẳng định tương đương, nên gói này **không viết bài chép hình trong**,
  chỉ đề xuất kèm điều kiện dữ kiện ở mục 5.

## 4. Khoảng trống từ khóa 2: "máy CNC cắt 4 cạnh cửa" — ĐÃ CÓ trang đích, nhưng mỏng

Bằng chứng:
- Mình đã có **6 trang sản phẩm cắt 4 cạnh cánh cửa** trong sitemap: HT-D3100S4 (4 cụm cắt),
  HT-D3100S (tải nặng), HT-D2800S, may-cua-cnc-cat-4-canh-canh-cua-tu-dong.html,
  may-cat-4-canh-canh-cua-tu-dong-11619.html và may-cat-4-canh-canh-cua-tu-dong.html (cùng model WM-24EC),
  cộng 3 trang cắt 4 cạnh ván/hệ thống liên quan (WM-48-4SL, may-cat-van-4-canh, hệ thống 2 đầu 4 cạnh).
- Đối thủ: https://quocduy.com.vn/may-cnc-cat-4-canh/ (lastmod 11/12/2026, crawl lại 14/12/2026):
  H1 "MÁY CNC CẮT 4 CẠNH CỬA TỰ ĐỘNG", meta 126 ký tự, 3 H2 (Đặc điểm / Thông số / Báo giá),
  ~3.804 từ tổng trang, có Product schema, không FAQ schema, model KW 1230 3S theo meta.
  Snapshot cụm Quốc Duy còn 4 URL cat-4-canh trên quocduy và 5 trên semac.
- Điểm mỏng của mình: trang chủ lực HT-D3100S4 chỉ có 1 H2 (FAQ), FAQ hiển thị 3 câu = schema 3 câu
  (chuẩn trang sản phẩm 6–8 câu), meta 147 ký tự (dưới chuẩn 150–160), chưa có khối định nghĩa
  "máy CNC cắt 4 cạnh cửa là gì", chưa có bảng so sánh các dòng của chính mình.
  Nhóm cat4: meta đạt chuẩn chỉ 1/9 trang; lệch nhất HT-D2800S 202 ký tự, trang 11619 là 91 ký tự.
  Hai URL cùng model WM-24EC (…-11619.html và ….html) cùng tồn tại trong sitemap — nguy cơ trùng lặp,
  cần Hải Triều quyết định trang giữ/canonical, gói này không tự xử lý.
- Kết luận: không cần bài định nghĩa tách riêng (tránh trùng ý định với trang sản phẩm);
  nâng cấp trang HT-D3100S4 thành trang đích chính cho từ khóa này. Bài mẫu đã viết:
  `bai-dinh-nghia-mau.html` (căn cứ sản phẩm thật HT-D3100S4/HT-D3100S/HT-D2800S/WM-24EC từ trang live).

## 5. Đề xuất cụ thể

### 5.1 Làm ngay được (đã có bài mẫu trong gói)
1. Nâng cấp trang HT-D3100S4 theo `bai-dinh-nghia-mau.html`: thêm khối định nghĩa + nguyên lý +
   bảng thông số + bảng so sánh 4 dòng của mình + mục chọn máy, FAQ 3 → 7 câu (hiển thị == schema),
   meta 147 → 156 ký tự. Liên kết nội bộ từ HT-D3100S/HT-D2800S/WM-24EC về HT-D3100S4 và ngược lại.
2. Rút/viết lại meta cho HT-D2800S (202 → 150–160) và trang WM-24EC giữ lại sau khi chốt trùng lặp
   (91/119 → 150–160) — chưa viết trong gói này, chờ quyết định trang giữ.

### 5.2 Chờ xác nhận dữ kiện rồi mới viết (chép hình trong/ngoài)
Điều kiện: Hải Triều xác nhận một trong hai:
- (a) Mình có/kinh doanh máy chép hình trong (biên dạng trong, phôi nhỏ) — cho model + thông số
  thật (khổ gia công, số dao, công suất) hoặc URL trang sản phẩm tương ứng; khi đó viết trang
  sản phẩm/bài định nghĩa "máy chép hình trong" và bổ sung mục phân loại trong/ngoài vào danh mục -68.
- (b) Một máy hiện có (vd WM-500AC, WM-350T2-CNC) thực chất làm được biên dạng trong — xác nhận
  phạm vi ứng dụng thật; khi đó nâng cấp trang máy đó + thêm khối giải thích trong/ngoài vào danh mục -68,
  không tạo trang mới trùng lặp.
- Nếu không có sản phẩm tương ứng: chỉ cân nhắc nội dung giáo dục định nghĩa trong/ngoài trong
  danh mục -68 (không gắn model/thông số), theo định hướng nội dung định nghĩa — cần Hải Triều duyệt riêng.
Đồng thời danh mục -68 nên nâng FAQ 5 → 8 câu và bổ sung H2 phân loại/cách chọn để ngang
3 danh mục tubi còn lại (13 H2); việc này làm cùng đợt với quyết định (a)/(b) để tránh sửa hai lần.
CSV 1 dòng plan v5 cho danh mục -68 **chưa xuất trong gói này** vì nội dung bổ sung phụ thuộc
quyết định trên; xuất CSV khi đã chốt hướng.

### 5.3 Ngoài phạm vi gói, ghi nhận
- Meta 14/17 trang sản phẩm chép hình ngoài chuẩn 150–160 và H2 nội dung mỏng — nên gộp vào đợt
  chuẩn hóa trang sản phẩm riêng, không sửa lẻ trong gói này.
- Trùng lặp WM-24EC hai URL; slug danh mục "tuapi" vs "tubi".

## 6. Dữ kiện chờ xác nhận
1. Mình có máy chép hình trong thật không? Model/thông số hoặc máy hiện có nào làm biên dạng trong?
2. Trang WM-24EC nào giữ làm trang chính (…-11619.html hay ….html), trang còn lại redirect/canonical?
3. HT-D2800S chưa công bố tốc độ chu trình trên trang — có số thật để bổ sung bảng so sánh không?
4. Giá HT-D3100S4 đang "Liên hệ" — giữ nguyên hay công bố khoảng giá trong FAQ?
