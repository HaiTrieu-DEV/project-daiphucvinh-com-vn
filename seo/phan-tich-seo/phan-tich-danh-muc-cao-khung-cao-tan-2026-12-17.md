# Phân tích danh mục Cảo/Ghép khung cao tần — chuẩn hóa (17/12/2026)

Trang đích: https://daiphucvinh.com.vn/he-thong-cao-lap-rap-khung-cao-tan
Từ khóa chính (Hải Triều chốt): **Máy ghép khung cao tần**, **Máy ép khung cao tần** (volume CHƯA ĐO).
Kiểm kê sản phẩm: `seo/du-lieu/kiem-ke-sp-cao-khung-cao-tan-2026-12-17.csv` (14 SP).
Phương pháp: chỉ đọc live 17/12/2026. Giới hạn: text fetch không hiện menu/breadcrumb/source schema — các mục đó ghi rõ chưa xác minh.

## 1. Hiện trạng trang

- HTTP 200, canonical tự thân, title/H1 "MÁY ÉP KHUNG CAO TẦN ÉP KHUNG CỬA KHUNG TRANH", meta nhắc ghép/ép khung tranh khung cửa. Trang nằm **ngoài tiền tố /san-pham/** (sitemap chỉ có 1 URL danh mục "khung-cao-tan" là trang này), priority 0.9 trong sitemap.
- **Lưới 14 SP** (trang 1: 13, trang 2: 1 — WM-2500x800HF). Sidebar ghi "MÁY ÉP KHUNG CAO TẦN (19)" lệch lưới thực 14.
- Nội dung bài viết mỏng ~500–550 từ: 3 H2 (dùng để làm gì / công nghệ / ứng dụng) + H3 7 dòng máy + FAQ 3 câu. **Không thấy dấu hiệu FAQPage schema** (cần kiểm source khẳng định), không CTA giữa bài, CTA cuối lẫn trong block địa chỉ/hotline cũ (5 điểm, lệch block showroom hiện hành), không link chéo danh mục anh em, lỗi chính tả còn sót ("cách củ", "cánh tủ cáo", "chọc lọc"), claim "nhà sản xuất máy cao tần hàng đầu tại Việt Nam" cần xác nhận.
- **Lệch từ khóa:** toàn bài dùng "ép khung cao tần"; "ghép khung cao tần" gần như vắng mặt.
- Trang chủ danh sách 16 hệ thống phổ biến không có hệ cảo/ghép khung cao tần; vị trí menu/breadcrumb chưa xác minh qua text fetch.

### Quan hệ URL anh em (cannibalization)
| URL | Quan hệ |
|---|---|
| /san-pham/may-cao-lap-rap-thuy-luc/ | Cùng công đoạn lắp ráp khung, khác công nghệ (thủy lực chờ keo vs cao tần 6–20 giây). Nội dung đã chuẩn cao (bảng thông số 12 SP, FAQ schema 5, CTA đủ). Rủi ro trùng truy vấn không chứa "cao tần"; hiện **chưa có link chéo** hai chiều |
| /san-pham/may-ep-cong-cao-tan/ | Khác intent (uốn cong tấm); chồng lấn nhẹ tầng generic "máy ép cao tần" |
| /san-pham/may-ghep-cao-tan-207.html | Ghép tấm/ván; chạm generic "máy ghép cao tần" — trang đích phải phân biệt rõ khung vs tấm |
| day-chuyen-ghep-go-15, may-ghep-go-doc-72, may-ghep-go-ra-tam-73, may-ep-nong-may-ep-nguoi-20 | Không trùng chủ đề; cụm link chéo tiềm năng |

## 2. Sản phẩm (14 SP — chi tiết CSV kiểm kê)

Giá hiển thị "Liên hệ" (8 trang xác nhận); schema Product cả 14 trang giá 0 VND, rating 5 (1200 reviews) nhiều trang — dữ liệu schema cần rà. Mô tả mỏng ~90–200 từ/SP, FAQ 3–4 câu/SP có schema.

| Nhóm chuẩn hóa đề xuất | Model |
|---|---|
| Ghép khung 1 góc | WM-90HF (5kW, PLC, dày phôi max 50mm) |
| Cảo lắp ráp servo khổ cửa | WM-2800x850HF (9kW, 2800×850), WM-1350HF (6kW, 1350×850), máy 2000mm chưa rõ model (6kW, 2000×1000) |
| Gia nhiệt 6 điểm | WM-2500X1200HF, WM-2500x800HF (gần trùng, khác khổ rộng) |
| Lắp ráp hộc/ngăn kéo | WM-1200x600HF (4Kva), WM-70CHF (700×400), WM-120CHF (1200×800) |
| Cabinet băng tải tự động | WM-2308CFH (10kW, chu kỳ 10–25s) |
| Kiểu chữ A | 1 SP, model chỉ lộ qua alt video WM-1325HF, trống thông số |
| Ép khung tải nặng | FC-1325AH (FUVICO), trống thông số |
| **Lệch nhóm** | Cabinet 2400mm **thủy lực thuần không cao tần**; **Tủ điện cao tần 30kW** là phụ trợ rời |

### Bảng fv-spec đề xuất (chỉ mục ≥50% SP có dữ kiện)
Khổ làm việc tối đa/tối thiểu (~11/14), công suất (~11/14 — **nhãn không thống nhất**: tổng công suất/tổng vào Kva/cao tần tối đa/điện, chỉ 2 SP ghi đúng "công suất cao tần"), kích thước máy (9/14), điều khiển PLC/Servo (9/14), hãng/xuất xứ (8/14), trọng lượng (7/14). **Không đủ dữ kiện đưa vào bảng:** lực ép (1/14), số điểm/góc ép (4/14), điện áp (1/14), dày phôi (3/14).

### Dữ kiện bất thường cần xác nhận
1. WM-2500X1200HF: FAQ ~20kW + khung 2000×1000 mâu thuẫn bảng 8kW/5kW + 2500×1200.
2. Máy 2000mm: kích thước máy 26500mm (26,5m) — gần như chắc thừa số 0; thiếu model/hãng.
3. WM-120CHF: FAQ mô tả sai bản chất ("cạo ráp, đánh bóng"); title 2 trang ghi "Cạo" thay "Cảo".
4. Chữ A + FC-1325AH + Tủ điện 30kW: trống toàn bộ bảng thông số.
5. WM-1200x600HF dày gỗ 10–12mm rất hẹp; WM-70CHF thiếu công suất; khổ min "80-80mm" thiếu dấu ×.
6. Sidebar (19) ≠ lưới (14); alt ảnh phần lớn title SEO + mã số.
7. 4 trang khối đầu (hãng/model/giá/ảnh) không hiện qua text fetch — đối chiếu browser thật trước khi dùng.

## 3. Từ khóa
- Chính: Máy ghép khung cao tần, Máy ép khung cao tần — **CHƯA ĐO volume**.
- Phụ đề xuất (CHƯA ĐO): máy ép khung cửa cao tần, máy ghép khung cửa gỗ, máy ép khung tranh cao tần, máy ráp khung cao tần, cảo lắp ráp khung cao tần, cảo khung cao tần, máy ép góc cao tần, máy lắp ráp hộc kéo cao tần, máy ép khung cao tần 4/6/8 điểm, máy ép khung cao tần tải nặng, giá/báo giá máy ép khung cao tần.
- Quan sát SERP web search 17/12 (định hướng, không phải số đo ranking): cả 2 từ khóa chính, trang đích **không xuất hiện** trong tập kết quả; top là semac.com.vn/may-ep-khung-cao-tan/, mayghepgocaotan.com/may-rap-khung-cao-tan/, longphatcnc.com, phuvinhphi.com, hoangquanhf.com.

## 4. Đối thủ (quan sát, nguồn URL trong hồ sơ phân tích)
- **Quốc Duy cluster:** semac.com.vn trang SP chữ A SM 84H35A (~350 từ, video, không FAQ, schema giá placeholder 50.000 VND); mayghepgocaotan.com (bằng chứng thuộc cụm: email/hotline/địa chỉ Quốc Duy) có **trang danh mục đúng chủ đề** ~900–1.000 từ + FAQ schema 7 câu, phủ thuật ngữ "ráp khung". quocduy.com.vn/cncnestingline/cabinetmaster không có trang chủ đề trực tiếp.
- **KINGWOODMAC:** không thấy trang chủ đề khung cao tần (chỉ ép cong/ghép ván mỏng/ép chân không).
- **Long Phát CNC:** 2 trang SP đúng chủ đề (chữ A A6/A8/A16, cảo hộc kéo K25), bảng thông số rõ, không FAQ, không danh mục gom dòng.
- Ngoài danh sách nhưng chiếm SERP: phuvinhphi.com, hoangquanhf.com — đưa vào theo dõi.

## 5. Đề xuất chuẩn hóa + kế hoạch nội dung

### Chuẩn hóa danh mục
1. Giữ trang đích là trang duy nhất chủ đề ghép/ép khung cao tần; cân nhắc chuyển về cây /san-pham/ hay giữ URL gốc (quyết định của Hải Triều — giữ URL gốc tránh mất lịch sử, nhưng lệch cấu trúc cây).
2. Phân nhóm hiển thị theo 7 nhóm mục 2; xử lý 2 SP lệch nhóm: Cabinet thủy lực chuyển/nhân bản sang may-cao-lap-rap-thuy-luc, Tủ điện 30kW ghi rõ phụ trợ hoặc chuyển danh mục phụ kiện.
3. Thống nhất thuật ngữ: title SP dùng "ép khung" hay "ghép khung" một chuẩn; sửa "Cạo"→"Cảo"; bổ sung thông số trống (chữ A, FC-1325AH) hoặc hạ hiển thị.
4. Phân định ranh giới + link chéo hai chiều với may-cao-lap-rap-thuy-luc (khung, khác công nghệ) và may-ghep-cao-tan-207 (khung vs tấm).

### Outline bài danh mục (chuẩn viết hiện hành)
H2 khối trả lời định nghĩa máy ghép/ép khung cao tần → nguyên lý gia nhiệt điện môi + thời gian chết keo → phân loại 7 nhóm theo cấu hình (kèm model đại diện + link SP) → bảng fv-spec mục 2 → cách chọn theo khổ khung/loại keo/sản lượng → so sánh cao tần vs cảo thủy lực chờ keo → ứng dụng khung cửa/khung tranh/hộc kéo/cabinet → lỗi thường gặp → vì sao mua tại Đại Phúc Vinh CNC (bảo hành 12 tháng, showroom token) → FAQ 8 == schema → CTA cuối FAQ. TOC anchor, lớp từ khóa ngành "chế biến gỗ" 4–8 lần, tránh dấu hiệu AI, phủ cả hai từ khóa chính (ghép + ép) tự nhiên trong title/H1/mở đầu/H2.

### Điểm cần Hải Triều xác nhận trước khi viết
1. Định vị thuật ngữ: "ghép khung" và "ép khung" là một hay hai dòng khác nhau trong cách gọi của công ty?
2. URL: giữ /he-thong-cao-lap-rap-khung-cao-tan hay chuyển vào /san-pham/ + 301?
3. 2 SP lệch nhóm (Cabinet thủy lực, Tủ điện 30kW): chuyển đi hay giữ?
4. Thông số mâu thuẫn/thiếu mục 2 (đặc biệt WM-2500X1200HF 8kW hay 20kW; chữ A/FC-1325AH thông số; máy 2000mm model).
5. Claim "nhà sản xuất máy cao tần hàng đầu tại Việt Nam" và số liệu chu kỳ 6–20 giây/45 phút giữ được không, nguồn nào?
6. Sidebar 19 vs lưới 14: còn 5 SP nào chưa hiện?

### Thứ tự thi công đề xuất
Chốt 6 điểm trên → sửa dữ liệu SP (thông số/title/schema giá 0) → viết gói danh mục theo chuẩn + script cổng → đăng + nghiệm thu live + IndexNow → đo AI citation/ranking sau 28 ngày → cập nhật hồ sơ dòng máy.
