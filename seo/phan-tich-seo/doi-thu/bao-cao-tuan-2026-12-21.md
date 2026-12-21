# Báo cáo audit đối thủ hàng tuần — 21/12/2026

Đối chiếu với daiphucvinh.com.vn. Mốc diff: snapshot 14/12/2026 (7 ngày).

## Entity mapping (bắt buộc) & điều kiện đo

| Thực thể | Domain |
|---|---|
| Cụm Quốc Duy (MỘT đối thủ) | quocduy.com.vn, semac.com.vn, cncnestingline.com, cabinetmaster.com.vn |
| KINGWOODMAC | kingwoodmac.com |
| Long Phát CNC | longphatcnc.com |
| Thương hiệu hệ nhà (KHÔNG phải đối thủ) | daiphucvinh.com.vn, daiphucvinh.com, holztek.com.vn, woodmaster.com.vn, irontek.com.vn, fuvico.com.vn |

- Crawl 21/12/2026: robots.txt + sitemap index/toàn bộ sitemap con của 6 domain
  đối thủ + daiphucvinh.com.vn; đọc chi tiết trang chủ 7 site, toàn bộ URL mới
  vào sitemap, mẫu URL rời sitemap và trang tương ứng của mình. Không đăng
  nhập, không gửi form, giãn cách crawl. Cả 6 domain đối thủ truy cập được.
- Chi phí/credits: 0 — chỉ crawl trực tiếp + công cụ tìm kiếm sẵn có, không
  dùng API trả phí. Không đo thứ hạng/lượt truy cập/doanh số: các số đó là
  `unknown`, không suy đoán. Một lần tìm kiếm là một mẫu, kèm caveat.
- `locations.kml` đổi trailing-slash trên 4 domain cụm Quốc Duy là artifact
  chuẩn hóa URL, không tính là trang mới/xóa (đã loại khỏi số đếm dưới đây).
- "URL mới" = mới vào sitemap so với 14/12, không đồng nghĩa mới xuất bản;
  "rời sitemap" không đồng nghĩa bị xóa. Số từ = ước lượng tổng trang gồm
  menu/footer, chỉ so tương đối cùng cách đo. Mọi nhận định kèm URL + ngày
  crawl 21/12/2026.

## Tóm tắt số liệu (so với 14/12/2026)

| Domain | 14/12 | 21/12 | Mới thật | Rời sitemap thật | lastmod ≥ 14/12 |
|---|---:|---:|---:|---:|---:|
| quocduy.com.vn | 1.935 | 1.929 | 3 | 9 | 347 |
| semac.com.vn | 1.369 | 1.369 | 0 | 0 | 10 |
| cncnestingline.com | 548 | 547 | 1 | 2 | 11 |
| cabinetmaster.com.vn | 242 | 242 | 0 | 0 | 8 |
| **Cụm Quốc Duy** | **4.094** | **4.087** | **4** | **11** | **376** |
| kingwoodmac.com | 1.276 | 1.276 | 1 | 1 | 2 |
| longphatcnc.com | 1.038 | 1.038 | 1 (thay URL cũ) | 1 | 2 |
| daiphucvinh.com.vn (mình) | 1.978 | 1.986 | — | — | sitemap không có lastmod |

## Phần 1 — Thay đổi theo từng thực thể

### 1.1 Cụm Quốc Duy

**quocduy.com.vn — 3 trang mới, 9 URL rời sitemap, refresh hàng loạt lần 2.**
Trang mới (lastmod):
- https://quocduy.com.vn/may-cha-nham-choi-5-truc-xa-son-lot/ (18/12) — ~3.835 từ, meta 131 ký tự, 6 H2, Product schema, không FAQ schema
- https://quocduy.com.vn/may-cua-lang-tam-tai-nang/ (17/12) — ~3.884 từ, meta 135, 7 H2, Product, không FAQ
- https://quocduy.com.vn/may-cua-soc-dung-nhieu-luoi/ (17/12) — ~3.948 từ, meta 137, 7 H2, Product, không FAQ

347 URL có lastmod ≥14/12 (18/12: 139; 15/12: 89; 14/12: 76; 17/12: 17;
19/12: 13; 16/12: 13) — tiếp tục refresh theo cụm chủ đề như tuần trước
(347 URL tuần 07–14/12): 18/12 tập trung panel saw (loạt
/may-cua-panel-saw/, /may-cua-panel-cnc-*/), dán cạnh PUR/laser/noline
(/cong-nghe-dan-canh-pur-laser-noline/ meta chỉ 35 ký tự, ~2.752 từ, 8 H2,
không FAQ schema), băng tải/bàn nâng; 19/12 chà nhám sơn/veneer.
9 URL rời sitemap: bào cuốn 1 mặt, cào cước 5 trục, cắt ván panel saw,
chà nhám sơn veneer 1 trục, cưa beam saw 2 lưỡi, gia công trung tâm CNC
5 trục 2 bàn, lăn keo bề mặt, lăn sơn rulo 2 mặt, phay router CNC 2 bàn.
Kiểm chứng mẫu 21/12: /may-cat-van-panel-saw/ vẫn 200 tại chính URL (chỉ
rời sitemap); /may-gia-cong-trung-tam-cnc-5-truc-2-ban/ và
/may-cua-beam-saw-2-luoi-chay/ trả 404 thật. Chưa kiểm chứng toàn bộ 9 URL.

**semac.com.vn — không trang mới, 10 URL refresh.** Đáng chú ý:
https://semac.com.vn/may-ep-cong-go/ (17/12, ~2.213 từ, meta 144, 7 H2,
không FAQ schema) — chạm đúng cụm ép cong mình vừa tách 17/12;
may-cnc-5-truc-3d + bản thay dao tự động (15/12), máy dán cạnh cong (15/12),
hệ thống sơn (15/12), ghép khung/ghép khối/cao ghép (19/12), chép hình dài
(19/12). Trang chủ meta 228 ký tự (ngoài chuẩn 150–160).

**cncnestingline.com — 1 trang mới, 2 URL rời, refresh cụm CNC 5 trục/3D.**
Trang mới https://cncnestingline.com/may-cnc-3d-5-truc-tai-nang/ (không
lastmod trong sitemap; phát hiện 21/12) — title "Công Nghệ Máy CNC 3D 5 Trục
Mới 2026", ~1.977 từ, meta 138, 2 H2, có cả FAQ + Product schema (giữ mẫu
FAQ schema diện rộng của domain này). 2 URL rời:
may-cnc-5-truc-gia-cong-san-pham-3d (kiểm chứng: redirect về trang chủ) và
may-gia-cong-trung-tam-5-truc — khả năng gộp/thay bằng trang tải nặng mới,
chưa kết luận. 11 URL refresh 15–19/12 đều quanh CNC trung tâm/5 trục/3D,
phay 4 trục 16 dao, tiện CNC 16 đầu, làm mộng âm dương.

**cabinetmaster.com.vn — không đổi số URL, 8 URL refresh 14–15/12** (dán
cạnh 7 chức năng/thẳng/biến dạng, CNC router, ép hút tay nắm cửa).

### 1.2 KINGWOODMAC

1 bài mới thật sau nhiều tuần đứng yên:
https://kingwoodmac.com/cong-nghe-cnc-ai-nesting-trong-nganh-go/ (15/12) —
bài định nghĩa/công nghệ, ~3.669 từ, 19 H2, meta 152 ký tự (đạt chuẩn
150–160), không FAQ/Product schema. Passage shape: bài dài nhiều H2 dạng
giải thích công nghệ (nhận diện phôi, phát hiện khuyết tật, tối ưu đường
cắt theo meta). 1 URL rời sitemap
(may-dan-canh-tron-day-tay-co-tay-do) kiểm chứng 21/12 vẫn 200 tại chính
URL, meta 148 — rời sitemap, không phải xóa trang; 31 URL rời tuần trước
chưa quay lại sitemap kỳ này.

### 1.3 Long Phát CNC

Không tăng trang thật: https://longphatcnc.com/xe-hut-bui-day-tay-2/ (16/12)
thay URL cũ /xe-hut-bui-day-tay/ (URL cũ redirect sang -2). Chất lượng
on-page vẫn yếu như tuần trước: meta 26 ký tự, ~865 từ, không FAQ schema;
trang chủ vẫn title "Home - Long Phát CNC", không H1, meta 156. Tuần này
Long Phát không đăng trang sản phẩm mới nào (khác đợt 03–08/12).

## Phần 2 — Đánh giá tác động lên daiphucvinh.com.vn

Đối chiếu trực tiếp 21/12:

| Chủ đề đối thủ đẩy | Trang của mình (kiểm 21/12) | Nhận xét |
|---|---|---|
| Panel saw: Quốc Duy refresh loạt panel 18/12, trang danh mục /may-cua-panel-saw/ ~3.056 từ, 11 H2, meta 143, không FAQ schema | /san-pham/may-cua-panel-saw-27/ ~4.317 từ, 4 H2, meta 110 (dưới chuẩn), có FAQ schema | Mình dài hơn + có FAQ schema; thua cấu trúc H2 và meta. HOLZTEK pilot panel saw đang chờ mình đăng trước — không nhân bản nội dung giữa hai site |
| Chà nhám chổi xả sơn lót 5 trục (Quốc Duy 18/12) + refresh chà nhám sơn 19/12 | /san-pham/may-cha-nham-choi-118/ ~5.317 từ, 13 H2, meta 154, FAQ schema (đã nâng cấp, kiểm live 21/12); nhóm chà nhám sơn riêng có danh mục /san-pham/may-cha-nham-son-trung-quoc-va-dai-loan/ | Danh mục chổi của mình nay sâu hơn hẳn trang đối thủ; điểm cần rà: độ phủ từ khóa "xả sơn lót" trong danh mục chổi/sơn, không tạo trang trùng |
| Cưa lạng tấm tải nặng + cưa sọc đứng nhiều lưỡi (Quốc Duy 17/12) | /san-pham/may-cua-lang-go-29/ ~4.974 từ, 13 H2, meta 158, FAQ schema; cưa sọc có 3 trang sản phẩm WM-200FS/300FS/400x200 | Mình đã phủ cả hai; danh mục lạng đạt chuẩn. Chỉ cần kiểm liên kết nội bộ danh mục ↔ sản phẩm |
| CNC 3D 5 trục tải nặng + FAQ schema (cncnestingline) và refresh CNC 5 trục SEMAC 15/12 | Nhiều trang CNC 3D 5 trục (HT Master, Pro Master…); trang gia công trung tâm 5 trục tuần trước ghi nhận 1 H2, không FAQ schema | Đối thủ vệ tinh giữ chuẩn FAQ schema; mình còn trang 5 trục chưa đồng bộ FAQ/H2 (đề xuất 2 tuần trước vẫn còn giá trị) |
| Ép cong (SEMAC refresh /may-ep-cong-go/ 17/12) | Cụm ép cong/hấp/sấy của mình vừa tách + nghiệm thu live 17/12 (lưới 12/6/6); hấp ~5.843 từ meta 156 FAQ schema, sấy ~6.377 từ meta 159 FAQ schema (kiểm 21/12) | Nội dung mình sâu hơn rõ; rủi ro chính là index (xem mục kiểm index dưới), không phải độ sâu |
| Bài công nghệ CNC AI Nesting (KINGWOODMAC 15/12, 19 H2, meta 152) | /may-cnc-ai-nesting ~4.766 từ, 9 H2, meta 141, FAQ schema + nhiều trang AI nesting laser/lọng | Mình phủ sớm và có FAQ schema; bài đối thủ mạnh ở số H2 giải thích. Cơ hội: khối trả lời trực tiếp + đoạn trích đứng độc lập cho từng H2 (passage shape định nghĩa/best-for), meta 141 → 150–160 |
| Hút bụi đẩy tay (Long Phát thay URL, meta 26) | /san-pham/may-hut-bui-87/ ~4.997 từ, 13 H2, meta 155, FAQ schema | Không đe dọa; không cần phản ứng |

Tổng thể: cụm Quốc Duy tiếp tục thu hẹp nhẹ (4.094 → 4.087 URL) nhưng
refresh 376 URL/tuần theo cụm chủ đề — chiến lược "làm mới + gộp trang"
rõ hơn tuần trước; KINGWOODMAC bắt đầu đăng bài công nghệ định nghĩa
(đúng sân nội dung giáo dục của mình); Long Phát chững lại tuần này.
Sitemap mình 1.986 URL (14/12: 1.978; 19/12 đo 1.987 — chênh 1 URL do thời
điểm/cách đếm, ghi nhận, chưa kết luận).

## Kiểm lại index cụm 17/12 (chỉ lần chạy 21/12)

Phương pháp: công cụ tìm kiếm sẵn có, 21/12/2026, 4 truy vấn:
`site:daiphucvinh.com.vn "may-hap-lam-mem-go"`,
`site:daiphucvinh.com.vn "may-say-go"` (cả hai: không có kết quả),
"daiphucvinh máy hấp làm mềm gỗ" và "daiphucvinh máy sấy gỗ" (kết quả
không chứa hai URL danh mục; có video YouTube hấp mềm và trang bên thứ ba).
Kết luận đúng giới hạn phương pháp: **cả
/san-pham/may-hap-lam-mem-go/ và /san-pham/may-say-go/ chưa thấy trong tìm
kiếm qua công cụ này — chưa thấy, chưa kết luận index** (một mẫu tìm kiếm
không phải trạng thái index trong GSC; Hải Triều tự request index 4 URL).
Hai trang vẫn live 200, canonical/FAQ schema đã đạt từ kiểm 19/12, nội dung
kiểm lại 21/12 ở bảng trên.

## Phần 3 — Kế hoạch nâng cấp cho daiphucvinh.com.vn (ĐỀ XUẤT, chờ Hải Triều duyệt)

Chuẩn áp dụng mọi đề xuất: khối trả lời trực tiếp 40–60 từ đầu mỗi H2 (đoạn
trích đứng độc lập, nêu thẳng thực thể), FAQ hiển thị == FAQ schema, meta
150–160 ký tự, thông số/giá chỉ khi có nguồn sản phẩm thật. Không tự sửa
live, không tự đăng bài. Không đề xuất nào dựa trên complaint/review kỳ này
(chưa có dữ kiện complaint kiểm chứng được — chuỗi complaint → demand →
page-one → proof point ghi `unknown`, không bịa).

### Ưu tiên cao

1. **Danh mục panel saw /san-pham/may-cua-panel-saw-27/.** Căn cứ: Quốc Duy
   refresh loạt panel saw 18/12, danh mục của họ 11 H2 (quocduy.com.vn/
   may-cua-panel-saw/). Trang mình meta 110, 4 H2. Hành động: meta → 150–160,
   cấu trúc H2 câu hỏi + khối trả lời 40–60 từ (passage shape: định nghĩa
   panel saw, best-for theo khổ ván/cấp phôi, bảng so sánh dòng máy thật của
   mình), giữ FAQ hiển thị == schema, liên kết nội bộ tới trang sản phẩm
   panel CNC. Phối hợp content-home với HOLZTEK pilot (không trùng nội dung).
2. **Trang AI Nesting /may-cnc-ai-nesting.** Căn cứ: KINGWOODMAC đăng bài
   công nghệ AI nesting 15/12 (19 H2, meta 152). Hành động: meta 141 →
   150–160; rà từng H2 có đoạn trích đứng độc lập (định nghĩa AI nesting,
   nhận diện phôi/khuyết tật, tối ưu đường cắt — chỉ khẳng định tính năng
   máy thật của mình có), bổ sung FAQ nếu chưa khớp hiển thị/schema, liên
   kết tới các trang WM-0630AI/2060AI và bài laser AI nesting.
3. **Giữ đà cụm ép cong/hấp/sấy trước SEMAC.** Căn cứ: SEMAC refresh
   /may-ep-cong-go/ 17/12 đúng ngày mình tách cụm. Hành động: không viết
   thêm trang mới; ưu tiên index (theo dõi GSC của Hải Triều), liên kết nội
   bộ ép cong ↔ hấp ↔ sấy ↔ uốn cong, kiểm khối trả lời đầu H2 phân biệt
   hấp (dẻo hóa lignin, uốn ngay) vs sấy (tách ẩm theo ngày) đứng độc lập
   được khi bị trích.

### Ưu tiên trung bình

4. **Rà độ phủ "xả sơn lót" + chà nhám sơn.** Căn cứ: Quốc Duy trang chổi
   5 trục xả sơn lót 18/12 + refresh chà nhám sơn 19/12. Hành động: kiểm
   danh mục chổi-118 và danh mục chà nhám sơn đã có khối trả lời cho "xả sơn
   lót" chưa; bổ sung mục/bảng chọn trục theo công đoạn sơn bằng dữ kiện máy
   thật, không tạo trang mới trùng nhà.
5. **Đồng bộ FAQ/H2 trang CNC 5 trục** (kế thừa đề xuất 2 tuần 14/12, vẫn
   chưa triển khai): cncnestingline trang mới có FAQ+Product schema, SEMAC
   refresh CNC 5 trục 15/12. Hành động như đề xuất cũ.
6. **Cưa lạng/cưa sọc:** kiểm liên kết nội bộ danh mục lạng ↔ sản phẩm tải
   nặng, danh mục/sản phẩm cưa sọc nhiều lưỡi; nội dung hiện đạt chuẩn,
   không viết lại.

### Ưu tiên thấp / theo dõi

7. KINGWOODMAC: theo dõi nhịp đăng bài công nghệ (nếu đều hàng tuần, đây là
   đối thủ nội dung giáo dục mới); 31+1 URL rời sitemap chưa quay lại.
8. Long Phát: chững đăng bài tuần này, on-page yếu — không phản ứng riêng.
9. Cabinetmaster refresh dán cạnh: gộp vào đề xuất dán cạnh nghiêng/profile
   tuần 14/12 khi triển khai.

### What to skip / what won't copy

- **Bỏ qua:** đua số lượng trang sản phẩm theo Quốc Duy/Long Phát (họ đang
  tự gộp/xóa trang); tạo trang "xả sơn lót"/"cưa lạng tấm" riêng khi danh
  mục mình đã phủ; phản ứng với trang hút bụi Long Phát; sao chép cấu trúc
  19 H2 của KINGWOODMAC nguyên xi (chỉ học passage shape).
- **Không sao chép được:** tuổi domain/brand "since 2003" của Quốc Duy, kho
  ~4.087 URL tích lũy của cụm, quan hệ link riêng của từng vệ tinh; ngược
  lại FAQ schema diện rộng của cncnestingline là chuẩn mình làm được và nên
  làm đồng bộ hơn.
