# Phân tích GSC 1 năm daiphucvinh.com.vn — áp dụng mục tiêu SEO (26/12/2026)

Nguồn: file Hải Triều xuất 26/12/2026, Web search, 12 tháng 25/12/2025–24/12/2026.
Không sửa live. Mọi số dưới đây ghi rõ cửa sổ; chỗ file không có ghi `unknown`.

## 1. Cấu trúc file và giới hạn đọc

- 7 sheet: Sơ đồ (365 ngày), Cụm từ tìm kiếm (1.000 truy vấn), Trang (1.000 trang),
  Quốc gia (204), Thiết bị (3), Hình thức xuất hiện (4), Bộ lọc (Web, 12 tháng).
- Truy vấn/trang là **tổng 12 tháng top 1.000**, không có chuỗi thời gian theo
  truy vấn/trang. Hệ quả: cửa sổ core update chỉ đọc được ở cấp toàn site theo
  ngày; **không tách được 4 cụm nhiễu (WM-0820AI 21/12, panel v2 23/12, C1 25/12,
  C2 25/12) bằng file này** — cần xuất riêng hai cửa sổ theo trang+truy vấn hoặc
  BigQuery bulk export cho lần đọc sạch đầu tháng 1.
- Top 1.000 truy vấn chỉ chiếm 9.569/43.857 click (21,8%) và 22,9% impression:
  gần 4/5 click đến từ đuôi dài ngoài top 1.000 và truy vấn bị ẩn. Mọi tỷ trọng
  nhóm truy vấn dưới đây là tỷ trọng trong top 1.000, không phải toàn site.
- Top 1.000 trang chiếm 98,0% click. Impression cấp trang cộng dồn vượt impression
  toàn site (120%) vì một lượt tìm kiếm hiện nhiều URL của site — không cộng
  impression trang để so với toàn site.
- Không có dữ liệu Generative AI clicks/CTR riêng trong file (`unknown`), không
  có tách Images/Video/News, không có vị trí theo địa phương (TP.HCM `unknown`).

## 2. Toàn cảnh 12 tháng

- Tổng: **43.857 click, 1.149.463 impression, CTR 3,82%, vị trí bình quân gia
  quyền impression 6,57**.
- Theo tháng (click/ngày): 01/2026: 123 → 02: 93 (Tết) → **03: 150 (đỉnh)** →
  04: 136 → 05: 131 → 06: 117 → 07–09: 121–122 → 10: 115 → 11: 106 →
  12 (24 ngày): 97. Impression/ngày tương đối ổn định quanh 3.050–3.200 từ
  tháng 6, riêng 03 đạt 3.651.
- Đọc xu hướng: **impression không sụp, click giảm dần từ đỉnh tháng 3** chủ yếu
  qua CTR: 4,11–4,23% (03–05) → 3,43% (11) → 3,08% (12). Vị trí tháng 12 lại
  tốt hơn (6,01 so với 6,71 tháng 11). Mẫu hình "vị trí giữ/cải thiện, CTR giảm"
  khớp giả thuyết SERP nhiều tính năng AI/trích đoạn chiếm click và/hoặc trộn
  truy vấn dịch xuống intent rộng — nhưng file không có dữ liệu AI Overview nên
  đây là giả thuyết cần kiểm chứng, không phải kết luận.
- Thiết bị: di động 25.973 click (59%), vị trí 4,95; máy tính 17.747 click,
  vị trí 8,78. Chênh vị trí desktop là điểm cần rà (trải nghiệm desktop, trộn
  truy vấn B2B giờ hành chính) — nguyên nhân `unknown` từ file này.
- Quốc gia: Việt Nam 42.670/43.857 click (97,3%). Ngoài VN đáng chú ý chỉ ở
  impression (Mỹ 23.243 impression, 94 click) — không phải thị trường mục tiêu,
  không đầu tư.
- Hình thức xuất hiện: **đoạn trích sản phẩm 21.270 click (48,5% click toàn
  site)**, đoạn trích đánh giá 4.037 click. Dữ liệu sản phẩm có cấu trúc đang
  là kênh click lớn nhất — mọi thay đổi schema/giá/tình trạng hàng trên trang
  sản phẩm tác động trực tiếp, và là lý do không gỡ schema sản phẩm khi xử lý
  Merchant Center.

## 3. Cửa sổ core update — kết luận tạm thời

| Cửa sổ | Click/ngày | Impression/ngày | CTR | Vị trí gia quyền |
|---|---|---|---|---|
| 25/11–01/12 (nền) | 105,1 | 3.162 | 3,33% | 7,47 |
| 02–18/12 (rollout) | 100,3 | 3.165 | 3,17% | 6,09 |
| 19–24/12 (sau rollout, dữ liệu tới 24/12) | 83,5 | 3.053 | 2,74% | 5,60 |

- Vị trí cải thiện rõ qua ba cửa sổ (7,47 → 5,60), impression/ngày gần như giữ
  (−3,5% so nền), nhưng click/ngày −20,6% và CTR −0,59 điểm phần trăm.
- Không kết luận thắng/thua core update từ số này: (1) cửa sổ sau chỉ 6 ngày,
  chứa cuối tuần 19–20/12 và cận Giáng sinh; (2) 4 cụm nhiễu tự sửa nằm trong
  cửa sổ và file không tách được theo URL; (3) CTR giảm trong khi vị trí tăng
  là mẫu hình trộn truy vấn/tính năng SERP, cần dữ liệu theo trang.
- Việc đúng: đọc sạch đầu tháng 1 bằng xuất theo trang+truy vấn hai cửa sổ
  tương đương, tách 4 cụm nhiễu theo phiếu 25/12 + cập nhật C2 26/12.

## 4. Nhóm truy vấn (trong top 1.000, các nhóm chồng lấn)

- Thương hiệu: khoảng 2.400+ click (đại phúc vinh 977, đại phúc vinh cnc 422,
  daiphucvinh 325...) — nền thương hiệu khỏe, vị trí ~2–3.
- CNC/router/nesting: 206 truy vấn, 2.249 click, 61.370 impression, CTR 3,66% —
  cụm lớn nhất, đúng trục công nghệ. Nhưng truy vấn rộng "máy cnc" 9.214
  impression, CTR 0,47%, vị trí 6,91 và "máy cnc gỗ" CTR 2,0%, vị trí 10,59:
  trang đích cho intent rộng chưa thắng được click.
- Cưa: 1.244 click; "máy cưa bàn trượt" là truy vấn không thương hiệu số 1
  (393 click, vị trí 3,41). Panel/cắt ván: 1.028 click, CTR 4,33% — cụm đang
  được đầu tư đúng hướng; riêng "máy cắt ván công nghiệp" vị trí 15,51, CTR
  1,77% (902 impression) là điểm yếu của danh mục ô, gói v2 chờ đăng là việc
  đúng ưu tiên.
- Dán cạnh: 1.052 click, CTR 5,99% — cụm giao dịch mạnh nhất theo CTR; nhưng
  truy vấn đầu "máy dán cạnh" vị trí 9,78 trong khi biến thể dài thắng lớn
  ("8 chức năng" CTR 24,6%, "noline" 20,3%). Danh mục dán cạnh cần nâng cấp để
  kéo truy vấn đầu, không chỉ biến thể.
- Đầu ngành "máy chế biến gỗ": 175 click, 3.357 impression, CTR 5,21%, vị trí
  7,53 (GSC 12 tháng; thứ hạng TP.HCM `unknown`). Chưa phải vị trí đầu ngành
  tương xứng mục tiêu — trang nhà cho từ khóa này cần xác định rõ một URL và
  đầu tư nội dung chuẩn mới.
- Giá/mua: 107 truy vấn, CTR 5,38% — intent giao dịch chuyển đổi click tốt;
  "thanh lý máy cưa bàn trượt cũ" 81 click, vị trí 4,3 là nhu cầu thật, liên
  quan quyết định mua lại máy cũ còn treo.
- Định nghĩa/công nghệ: CTR 5,03%; nhưng "nesting là gì" 1.628 impression,
  CTR 0,74%, vị trí 4,32 và "nesting" CTR 0,31% — bài định nghĩa nesting đang
  hiện diện tốt mà không lấy được click, đúng dạng bị AI Overview trích.
  Khối định nghĩa 40–60 từ + phân định (đề xuất A) là thuốc đúng bệnh này.
- Cụm CTR thấp hệ thống: ghép/ép 1,45%, hút bụi 1,27%, tiện 1,85%, chà nhám
  1,98%, sơn 1,51%. "Máy ép thủy lực" 6.207 impression CTR 0,11% vị trí 10,94;
  "máy chà nhám" 2.228 impression CTR 0,45% vị trí 10,8; "máy hút bụi công
  nghiệp" CTR 0,10%. Đây là các danh mục hiện diện rộng nhưng intent/trang đích
  lệch — ưu tiên rà phân định trước khi viết thêm.
- Địa phương: chỉ 6 truy vấn trong top 1.000 (31 click) — nhu cầu địa phương
  nằm ở đuôi dài/trang showroom, không đọc được từ file này (`unknown`).

## 5. Trang thắng, trang cơ hội

Thắng: trang chủ 4.433 click; trang giá cưa bàn trượt 1.513 click/52.468
impression (trang đơn lẻ lớn nhất — intent giá thắng); danh mục dán cạnh 1.163;
bài công nghệ gia công ván CNC 739; danh mục tiện gỗ CNC 709 click nhưng vị trí
8,55, CTR 2,45% (cơ hội kéo vị trí); panel saw 300 click, vị trí 5,31, CTR
4,52% trước cả bản v2 — nền tốt để v2 phát huy.

Cơ hội impression lớn CTR thấp (chi tiết CSV kèm): danh mục cưa bàn trượt
28.642 impression CTR 1,40% vị trí 8,83; danh mục CNC nesting 16.078 CTR 1,27%
vị trí 5,77; ép nguội 50 tấn 15.720 CTR 1,74%; top 5 hút bụi 11.876 CTR 1,59%;
ô cắt ván 9.238 CTR 1,92% vị trí 8,02; chà nhám tròn 8.469 CTR 1,52%. Nhóm
vị trí ≤5 mà CTR <3% (giá cưa bàn trượt, keo EVA/PUR, tubi, cắt tấm compact...)
là lỗi title/meta/trích đoạn, sửa nhanh không cần viết lại.

Đối chiếu hàng đợi 23/12: dữ kiện GSC **nâng ưu tiên** dán cạnh (truy vấn đầu
vị trí 9,78), cưa bàn trượt danh mục, CNC nesting danh mục, tiện gỗ CNC, hút
bụi; giữ nguyên đợt 2 khối B+D cho gói nhẹ; khoan 6 mặt (118 click, vị trí
5,9) vẫn cần viết lại văn phong trước đăng như đã xếp.

## 6. Mười hành động ưu tiên

1. Anh đăng ô cắt ván v2 + AI Nesting (đợt 1 đã giao) — hai URL intent tiền
   đang yếu nhất cụm cắt ván/CNC. HAKU nghiệm thu live.
2. HAKU nâng cấp danh mục dán cạnh theo A–K, mục tiêu truy vấn đầu "máy dán
   cạnh" từ vị trí 9,78; anh duyệt/đăng.
3. HAKU rà trang đích "máy cnc"/"máy cnc gỗ"/"nesting là gì": một nhà cho mỗi
   intent, khối định nghĩa A, sửa title/meta; không tạo trang mới trùng intent.
4. Xác định một URL nhà cho "máy chế biến gỗ", đầu tư chuẩn mới + link nội bộ
   từ danh mục dòng máy; đo bằng GSC, TP.HCM giữ `unknown` tới khi có đo thật.
5. Sửa title/meta nhóm vị trí ≤5 CTR <3% (CSV kèm) — việc nhanh, đo CTR sau
   28 ngày.
6. Rà phân định cụm ép thủy lực/hút bụi/chà nhám đầu ngành trước khi viết:
   trang nào giữ intent nào, tránh hiện diện rộng mà không click.
7. Đợt 2 khối B+D theo hàng đợi, thứ tự lại theo impression: dán cạnh, chà
   nhám 02/04/08/09, khoan liên kết, tiện CNC.
8. Bảo vệ kênh đoạn trích sản phẩm: kiểm schema giá/tình trạng/đánh giá trên
   trang sản phẩm top click trước mọi thay đổi Merchant.
9. Anh quyết nhu cầu thanh lý/mua lại máy cũ (81+53 click truy vấn cũ/thanh
   lý cưa bàn trượt) để chốt trang nhà cho cụm này.
10. Đầu tháng 1: xuất GSC theo trang+truy vấn hai cửa sổ sạch, đọc core update
    tách 4 cụm nhiễu; đồng thời chốt billing BigQuery để không còn phụ thuộc
    xuất tay top 1.000.

What-to-skip: không đua truy vấn ngoài ngành ("900k", "băng tải pvc" impression
lớn nhưng lệch intent), không đầu tư thị trường ngoài VN từ impression Mỹ,
không kết luận core update từ cửa sổ lễ, không tạo trang riêng cho biến thể
định nghĩa.

Chỉ số theo dõi lần đọc sạch: vị trí + CTR nhóm URL không đổi, CTR truy vấn đầu
5 cụm (chế biến gỗ, dán cạnh, cưa bàn trượt, cắt ván công nghiệp, cnc nesting),
click đoạn trích sản phẩm, tỷ trọng thương hiệu/không thương hiệu.
