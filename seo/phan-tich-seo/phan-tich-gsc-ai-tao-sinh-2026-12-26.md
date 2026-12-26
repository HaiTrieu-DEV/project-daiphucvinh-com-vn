# Phân tích GSC Tính năng AI tạo sinh (thử nghiệm) — 26/12/2026

Nguồn: file Hải Triều xuất 26/12/2026, báo cáo Generative AI Features (thử nghiệm)
của Google Search Console. Đối chiếu báo cáo GSC 1 năm và 19–24/12 cùng ngày.
Không sửa live. Điểm `unknown` về dữ liệu AI trong báo cáo 1 năm được thay bằng
số thật dưới đây.

## 1. Cấu trúc file và giới hạn

- 5 sheet: Sơ đồ theo ngày, Trang (top 1.000), Quốc gia (100), Thiết bị (3),
  Bộ lọc (Web, 12 tháng). **Không có sheet truy vấn, không có vị trí** — không
  biết truy vấn nào kích hoạt trích dẫn AI, chỉ biết trang được trích.
- Chuỗi ngày chỉ bắt đầu **18/05/2026 đến 24/12/2026 (221 ngày)**: trước mốc
  này không có dữ liệu (tính năng/báo cáo chưa ghi nhận), không phải bằng 0.
- Trang là tổng cả kỳ top 1.000, không có chuỗi thời gian theo trang.
- Báo cáo thử nghiệm: định nghĩa impression/click trong tính năng AI do Google
  quy định và có thể thay đổi; không tách được click AI khỏi tổng click Web
  trong file 1 năm (chồng lấn `unknown`), nên không cộng/trừ hai báo cáo.

## 2. Toàn cảnh trong tính năng AI

- Tổng kỳ có dữ liệu: **3.336 click, 101.882 impression, CTR 3,27%**.
- Tháng 12/2026 (24 ngày): 20,0 click/ngày, 622 impression/ngày, CTR 3,22% —
  tương đương khoảng **1/5 impression và click toàn site** tháng 12
  (3.053 impression/ngày, 97 click/ngày theo báo cáo 1 năm; tỷ trọng là ước
  lượng vì hai báo cáo có thể chồng lấn cách đếm).
- Xu hướng: impression/ngày tăng gần gấp đôi từ 325 (nửa cuối 05/2026) lên
  614–622 (10–12/2026); click/ngày tăng 11 → 20. CTR trong AI ổn định quanh
  3,1–3,4%, không sụp.
- Thiết bị: di động 2.139 click, CTR 5,22%; máy tính 1.183 click nhưng
  60.656 impression, CTR chỉ 1,95%. AI trên desktop hiện diện nhiều, lấy click
  ít — cùng mẫu hình desktop yếu đã thấy ở báo cáo 1 năm (vị trí 8,78).
- Quốc gia: Việt Nam 3.234/3.336 click (96,9%), CTR 3,36%.

## 3. Đối chiếu giả thuyết "CTR toàn site giảm do tính năng AI"

- **Ủng hộ một phần:** trong khi CTR toàn site giảm 4,11–4,23% (03–05/2026)
  xuống 3,08% (12/2026) và vị trí cải thiện, impression trong AI tăng gần gấp
  đôi và đạt ~20% tổng impression. Nhiều truy vấn hơn được trả lời ngay trong
  khối AI là cơ chế hợp lý cho mẫu hình "vị trí giữ, CTR giảm".
- Cửa sổ core update: AI 19–24/12 CTR 2,65%, click/ngày 16,7 (nền 25/11–01/12:
  CTR 3,74%, 21,3 click/ngày) trong khi impression/ngày tăng 569 → 628 — cùng
  chiều với toàn site (CTR 3,33% → 2,74%). Nhiễu lễ vẫn áp dụng, không kết
  luận riêng cho AI.
- **Chưa chứng minh nhân quả:** không có truy vấn, không tách click AI khỏi
  tổng, trộn truy vấn theo mùa chưa loại trừ. Kết luận đúng mức: giả thuyết
  được củng cố, không còn là `unknown`, nhưng cần đọc sạch đầu tháng 1 và theo
  dõi tỷ trọng AI theo tháng để khẳng định.

## 4. Trang được AI trích dẫn nhiều nhất

Theo impression trong AI (tổng kỳ, top 1.000 trang cộng 3.384 click/105.807
impression — cộng dồn trang vượt tổng ngày vì một lượt hiện nhiều URL):

| Trang | Click | Impression | CTR |
|---|---|---|---|
| Trang chủ | 164 | 4.758 | 3,45% |
| Giá máy cưa bàn trượt (sản phẩm) | 80 | 3.894 | 2,05% |
| Danh mục máy cưa CNC nesting | 19 | 3.157 | 0,60% |
| Danh mục máy dán cạnh | 77 | 2.934 | 2,62% |
| 10 tips phân biệt keo EVA/PUR | 52 | 2.845 | 1,83% |
| Danh mục máy tiện gỗ CNC | 44 | 1.793 | 2,45% |
| /san-pham/ (trang tổng) | 27 | 1.730 | 1,56% |
| Top 5 máy hút bụi công nghiệp | 31 | 1.573 | 1,97% |
| Công nghệ gia công ván CNC | 22 | 1.566 | 1,40% |
| Danh mục máy ép cong cao tần | 13 | 1.420 | 0,92% |

- Theo loại trang (top 1.000): sản phẩm 643 trang, 1.755 click, CTR 3,64%;
  danh mục 98 trang, 668 click, CTR 2,25%; tin tức/khác 48 trang CTR 2,66%;
  trang khác 210 trang CTR 3,97%. **Trang sản phẩm là nguồn trích dẫn AI lớn
  nhất** — khớp kênh đoạn trích sản phẩm 48,5% click toàn site: dữ kiện sản
  phẩm có cấu trúc (thông số, giá) là thứ AI lấy và người dùng bấm.
- Nhóm slug (chồng lấn): CNC 241 trang/26.536 impression CTR 2,59%; cưa
  15.988 CTR 3,30%; ép/ghép 15.570 CTR 3,03%; dán cạnh 11.943 CTR 3,37%;
  định nghĩa/công nghệ 18.237 CTR 3,01%; giá/mua 7.825 CTR 2,21% (một trang
  giá cưa bàn trượt chiếm nửa nhóm).
- 95 trang trong top 1.000 có impression AI mà 0 click (4.851 impression):
  được trích nhưng không lấy được click — nhóm cần đoạn trích đứng độc lập
  kèm lý do bấm (số liệu, bảng, điều kiện chọn) thay vì định nghĩa thuần.

## 5. Trang có mặt trong AI nhưng CTR thấp — ưu tiên xử lý

1. **Danh mục CNC nesting: 3.157 impression, CTR 0,60%** — AI trích nhiều thứ
   ba toàn site nhưng gần như không trả click; khớp truy vấn "nesting là gì"
   CTR 0,74% ở báo cáo 1 năm. Khối định nghĩa A + phân định + bảng chọn theo
   điều kiện là việc đúng; gói AI Nesting đợt 1 chờ đăng đi cùng hướng.
2. **Danh mục ép cong cao tần: 1.420 impression, CTR 0,92%** và máy ghép cao
   tần 1.116/1,25%, ép nguội thủy lực 50 tấn 946/1,48% — cụm ép/ghép hiện diện
   AI rộng, click thấp; rà khối B không phù hợp/đánh đổi + yếu tố báo giá C.
3. **Bài công nghệ gia công ván CNC: 1.566 impression, CTR 1,40%** — bài định
   nghĩa/công nghệ bị trích thuần; cần đoạn trích có số liệu độc lập và liên
   kết xuống danh mục.
4. **Trang giá máy cưa bàn trượt: 3.894 impression, CTR 2,05%** — intent giá
   được AI trả lời một phần; bảo vệ bằng bảng yếu tố báo giá + điều kiện theo
   quy mô xưởng mà AI không tự suy được, không đua giá tuyệt đối.
5. **/san-pham/ tổng: 1.730 impression, CTR 1,56%** — trang nhà cho "máy chế
   biến gỗ" cần xác định một URL và đầu tư khối định nghĩa đầu ngành.

## 6. Trang đã thắng AI — bảo vệ

- Trang chủ (164 click), danh mục dán cạnh (77 click, CTR 2,62% trên nền
  impression lớn), tiện gỗ CNC (44), cưa bàn trượt danh mục (31, CTR 2,72%),
  panel saw (24, CTR 2,61%), khoan CNC 6 mặt (20, CTR 3,31%): giữ nguyên cấu
  trúc dữ kiện khi nâng cấp, chỉ bổ sung khối B/D, không viết lại đoạn đang
  được trích.
- Sản phẩm CTR cao trong AI (ép phủ melamine full-line 10,15%, noline dán cạnh
  4,58%, mài dao 5,68%): thông số + tên model rõ là mẫu trích dẫn tốt — giữ
  chuẩn bảng thông số + đặc điểm nổi bật, không gỡ schema sản phẩm.

## 7. Hành động ưu tiên (GEO áp dụng mục tiêu SEO)

1. Đăng gói AI Nesting + ô cắt ván v2 (đã sẵn) — hai danh mục AI trích nhiều,
   CTR thấp nhất.
2. Bổ sung khối định nghĩa A + đoạn trích đứng độc lập cho nesting, ép cong,
   bài công nghệ ván CNC khi chạm các trang này; đo lại impression/CTR AI sau
   28 ngày.
3. Đợt 2 B+D giữ nguyên đoạn đang thắng AI; thêm yếu tố báo giá C cho trang
   giá/intent mua.
4. Theo dõi hàng tháng: tỷ trọng impression AI, CTR AI desktop, top trang
   0-click; xuất lại báo cáo này đầu tháng 1 cùng lần đọc sạch core update.
5. Không viết nội dung chỉ để "được AI trích" nếu không có trang đích giao
   dịch đi kèm; what-to-skip giữ nguyên như báo cáo 1 năm.
