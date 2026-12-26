# Phân tích GSC cửa sổ 19–24/12/2026 — bổ sung báo cáo 1 năm (26/12/2026)

File Hải Triều gửi 26/12/2026: `https___daiphucvinh.com.vn_-Performance-on-Search-2026-12-26_3.xlsx`
(bộ lọc: Web, 19–24/12/2026; 25/12 Google chưa cập nhật). Đối chiếu báo cáo
`phan-tich-gsc-1-nam-2026-12-26.md` và phiếu tách nhiễu core update 25–26/12.
Không sửa live. Parser chạy trong sandbox, xuất JSON trung gian rồi phân tích.

## 1. Cấu trúc file và tổng cửa sổ

| Sheet | Dòng dữ liệu | Ghi chú |
|---|---:|---|
| Sơ đồ (theo ngày) | 6 | 19–24/12, đủ từng ngày |
| Cụm từ tìm kiếm | 994 | top truy vấn, nhiều truy vấn bị ẩn danh |
| Trang | 1.000 | top trang, gồm 145 URL mảnh `#anchor` |
| Quốc gia | 77 | Việt Nam 486/501 click (97,0%) |
| Thiết bị | 3 | di động 285 click (56,9%), máy tính 214, máy tính bảng 2 |
| Hình thức xuất hiện | 2 | đoạn trích đánh giá 222 click; video 0 click/2 hiển thị |
| Bộ lọc | 2 | Web; 19–24/12/2026 |

**Tổng 6 ngày: 501 click, 18.317 hiển thị, CTR 2,74%, vị trí gia quyền 5,60**
(83,5 click/ngày, 3.053 hiển thị/ngày). Khớp nguyên văn số toàn site trong báo
cáo sáng nay (5,60 / 2,74% / click/ngày −20,6% so nền 25/11–01/12: 736 click,
22.134 hiển thị, CTR 3,33%, vị trí 7,47, 105,1 click/ngày) — file mới không
sửa số tổng, giá trị của nó nằm ở chi tiết trang/truy vấn.

Theo ngày: 19/12 (T7) 52 click, 20/12 (CN) 64, 21/12 104, 22/12 75
(hiển thị cao nhất 3.699 nhưng CTR thấp nhất 2,03%), 23/12 97, 24/12 109
(CTR 3,54%). Hai ngày cuối tuần đầu cửa sổ kéo trung bình xuống; nền
25/11–01/12 cũng có T7/CN nhưng click cuối tuần nền cao hơn (71 và 103).

Giới hạn đọc số của file này:

- Bảng truy vấn chỉ cộng 114 click và 4.995 hiển thị — khoảng 23% click toàn
  site; phần còn lại là truy vấn ẩn danh/đuôi dài. Vị trí trong bảng truy vấn
  đẹp hơn hẳn bảng trang (truy vấn đầu ngành vị trí 2–9) vì mẫu truy vấn hiện
  được không đại diện; **không dùng vị trí bảng truy vấn để kết luận thứ hạng**.
- Bảng trang cộng 517 click và 26.161 hiển thị, cao hơn tổng ngày vì 145 URL
  mảnh `#anchor` được tính riêng (3.812 hiển thị, 1 click) — hiển thị của cùng
  một trang bị nhân lên theo anchor. Khi so trang phải gộp mảnh hoặc chỉ đọc
  URL gốc.
- Không có chuỗi thời gian theo trang/truy vấn và không có cửa sổ nền
  25/11–01/12 theo trang/truy vấn, nên không tính được tăng/giảm từng URL so
  nền; chỉ so được với nhịp trung bình 12 tháng (giới hạn: trung bình năm gồm
  cả mùa cao điểm tháng 3, chỉ để tham chiếu độ lớn).

## 2. Tách bốn cụm nhiễu

| Cụm | Dấu vết trong cửa sổ 19–24/12 | Đọc thế nào |
|---|---|---|
| WM-0820AI (21/12) | Chỉ 1 URL mã cũ WM-2060AI-R2D xuất hiện: 0 click, 7 hiển thị, vị trí 4,14. Hai trang model mới RT/RT2D chưa vào top 1.000 trang | Chưa có dữ liệu đủ để đọc; click mã cũ gần như bằng 0 trong cửa sổ, chuyển hướng 301 không tạo nhiễu đo được ở lần đọc này |
| Panel saw v2 (23/12) | Danh mục `/san-pham/may-cua-panel-saw-27/`: 2 click, 112 hiển thị, CTR 1,79%, vị trí 5,57; cộng 3 URL mảnh anchor 56 hiển thị, 0 click. Cả cụm panel (17 URL) 4 click, 318 hiển thị | Chỉ 1–2 ngày sau đăng nằm trong cửa sổ; số quá nhỏ, tách riêng đúng phiếu, chưa kết luận hiệu quả v2 |
| C1 Top 6 (25/12) | Ngoài cửa sổ. Trong cửa sổ chỉ có URL cũ 2021: 0 click, 9 hiển thị, vị trí 6,67 | Chưa có dữ liệu bài mới; để cửa sổ tháng 1 |
| C2 Top 10 (25/12) | Ngoài cửa sổ. URL bài top-10 trong cửa sổ: 1 click, 3 hiển thị, vị trí 3,67; `/san-pham/` 7 click, 209 hiển thị, vị trí 6,16 | Chưa có dữ liệu sau khôi phục; chuyển click từ `/san-pham/` sang bài top-10 đọc ở cửa sổ sau |

Bốn cụm cộng lại chỉ khoảng 13 click trên 501 click toàn site, nên biến động
cửa sổ này **không bị chi phối bởi việc mình tự sửa trang**. Nhóm còn lại
(968 URL ngoài cụm) giữ 497 click theo bảng trang — tín hiệu cửa sổ này chủ
yếu là tín hiệu của nhóm không đổi, đúng điều kiện phiếu tách nhiễu đặt ra.

## 3. Tín hiệu core update lần 1 (tạm thời)

- Vị trí gia quyền cải thiện 7,47 → 5,60 so nền, hiển thị/ngày chỉ −3,5%,
  nhưng click/ngày −20,6% và CTR 3,33% → 2,74%. Trong giai đoạn rollout
  02–18/12 (từ file 1 năm): 100,3 click/ngày, CTR 3,17%, vị trí 6,09 — cửa sổ
  sau rollout vị trí tốt hơn nữa nhưng CTR thấp hơn nữa.
- Mẫu hình nhất quán với báo cáo 1 năm: **vị trí giữ/cải thiện, CTR giảm**.
  File cửa sổ củng cố thêm: đoạn trích đánh giá vẫn là kênh click lớn nhất
  (222/501 click, 44,3%; CTR 3,77%), di động vị trí 4,86 so máy tính 6,70
  nhưng CTR hai thiết bị gần bằng nhau (2,70% và 2,78%).
- Chưa kết luận thắng/thua core update: 6 ngày, nhiễu lễ/cuối tuần, không có
  nền theo trang để biết URL nào kéo vị trí lên và URL nào mất click. Giả
  thuyết tính năng AI/SERP chiếm click vẫn là giả thuyết, file không có dữ
  liệu Generative AI riêng (`unknown`).

## 4. Trang và truy vấn nổi bật trong cửa sổ

Trang click cao nhất: trang chủ 51 click/521 hiển thị (CTR 9,79%); bài
top-5 máy hút bụi 12 click nhưng 696 hiển thị, vị trí 11,89 (cộng 2 URL mảnh
479 hiển thị nữa — trang hút bụi đang gom hiển thị lớn ở vị trí trang 2);
trang giá máy cưa bàn trượt 7 click/507 hiển thị CTR 1,38% vị trí 6,30;
bài công nghệ gia công ván CNC 8 click/379 hiển thị.

Hiển thị lớn, CTR thấp, hành động được ngay (URL gốc, không tính mảnh):

| Trang | Click/Hiển thị | CTR | Vị trí | Nhịp hiển thị/ngày so trung bình 12 tháng |
|---|---:|---:|---:|---|
| top-5 máy hút bụi công nghiệp | 12/696 | 1,72% | 11,89 | 116 so 33 — tăng mạnh, vị trí xấu đi so 7,32 trung bình năm |
| giá máy cưa bàn trượt | 7/507 | 1,38% | 6,30 | 84 so 144 |
| danh mục máy dán cạnh | 4/354 | 1,13% | 5,39 | 59 so 79 |
| danh mục máy tiện gỗ CNC | 4/307 | 1,30% | 6,36 | 51 so 79 |
| danh mục máy cưa bàn trượt | 3/259 | 1,16% | 9,28 | 43 so 78 |
| bài keo EVA/PUR | 2/255 | 0,78% | 4,76 | 42 so 33 |
| danh mục ép nguội thủy lực 50 tấn | 2/205 | 0,98% | 8,12 | 34 so 43 |

Truy vấn (đọc độ lớn hiển thị, không đọc vị trí): "máy hút bụi công nghiệp"
274 hiển thị, 0 click, vị trí 19,65 — khớp trang top-5 hút bụi đang ở trang 2;
cụm ép thủy lực nhiều biến thể 41–71 hiển thị, 0 click; "máy cưa bàn" 61 hiển
thị 0 click; "nesting cnc" 43 hiển thị 0 click vị trí 22,16; "nesting là gì"
32 hiển thị 0 click. Thương hiệu chiếm 32/114 click bảng truy vấn.

Truy vấn mục tiêu trong cửa sổ (mẫu nhỏ, chỉ ghi nhận): "máy chế biến gỗ"
7 click/30 hiển thị; "máy cắt ván công nghiệp" 1/6; "máy cưa panel saw" 1/4;
"máy dán cạnh" 3/38; "máy cnc" 0/9. Không đủ mẫu để nói thứ hạng đổi.

Cơ hội hành động ngay, khớp hàng đợi đã có: cụm hút bụi (trang top-5 vị trí
11,89 + truy vấn đầu 274 hiển thị 0 click) là ứng viên nâng cấp sớm; danh mục
dán cạnh và cưa bàn trượt CTR thấp ở vị trí 5–9 là việc meta/snippet + khối
định nghĩa; ép thủy lực cần rà phân định intent như báo cáo sáng nay đã nêu.

## 5. Kết luận sửa đổi so báo cáo sáng nay và việc cần xuất thêm

Sửa đổi duy nhất về kết luận: nhờ chi tiết theo trang, bốn cụm nhiễu đo được
là rất nhỏ trong cửa sổ này (khoảng 13/501 click), nên mẫu hình vị trí cải
thiện/CTR giảm gần như thuộc về nhóm URL không đổi — tín hiệu tạm thời đáng
tin hơn một bậc so với đọc toàn site mù cụm. Mọi kết luận khác giữ nguyên:
chưa kết luận thắng/thua, CTR giảm là vấn đề chính, đoạn trích sản phẩm phải
bảo vệ, ô cắt ván v2 và dán cạnh đúng ưu tiên.

Cho lần đọc sạch đầu tháng 1, cần anh xuất thêm:

1. Cửa sổ nền 25/11–01/12 theo trang + truy vấn (cùng định dạng file này) để
   tính tăng/giảm từng URL nhóm không đổi.
2. Cửa sổ tuần làm việc đầu tháng 1 (7 ngày trọn, tránh lễ) theo trang +
   truy vấn; khi đó C1/C2/ô cắt ván/AI Nesting đã có dữ liệu sau đăng để đọc
   riêng từng cụm.
3. Nếu GSC có báo cáo Generative AI clicks/CTR + query groups, xuất kèm;
   không có thì giữ `unknown`, không suy từ CTR chung.
