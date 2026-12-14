# Báo cáo audit đối thủ hàng tuần — 14/12/2026

Đối chiếu với daiphucvinh.com.vn. Theo dõi theo **thực thể**: cụm Quốc Duy
(quocduy.com.vn, semac.com.vn, cncnestingline.com, cabinetmaster.com.vn),
KINGWOODMAC (kingwoodmac.com), Long Phát CNC (longphatcnc.com).

## Điều kiện đo & giới hạn

- Crawl ngày 14/12/2026 (02:00 Asia/Bangkok): robots.txt, sitemap index và toàn bộ
  sitemap con của 6 domain đối thủ + sitemap daiphucvinh.com.vn; đọc chi tiết
  trang chủ 7 site, toàn bộ 48 URL mới vào sitemap so với mốc, và mẫu URL đã rời
  sitemap. Không đăng nhập, không gửi form, tốc độ crawl giãn cách.
- **Đây là lần chạy tuần đầu tiên nên mốc diff là baseline tuần 0 ngày 20/11/2026**
  (snapshot sitemap trong `ke-hoach-phan-tich-doi-thu/baseline-tuan-0/sitemaps/`),
  tức khoảng 24 ngày, không phải 7 ngày. Các thay đổi trong riêng tuần
  07–14/12 được ghi rõ ngày lastmod để phân biệt. Từ tuần sau diff với snapshot
  14/12/2026 trong `seo/du-lieu/doi-thu/<thuc-the>/2026-12-14.json`.
- "URL mới" nghĩa là mới xuất hiện trong sitemap so với baseline — không đồng
  nghĩa mới xuất bản (xem cncnestingline.com, nhiều lastmod cũ). "URL rời
  sitemap" không đồng nghĩa bị xóa (xem KINGWOODMAC: trang vẫn live, vẫn index).
- Số từ là ước lượng tổng trang (gồm menu/footer), chỉ dùng so sánh tương đối
  trong cùng cách đo. Không đo thứ hạng/lượt truy cập trong lần chạy này;
  không suy đoán số liệu đối thủ. Mọi nhận định kèm URL + ngày crawl 14/12/2026.
- Cả 6 domain đối thủ đều truy cập được kỳ này (Long Phát trả 500 ở lần thử
  sitemap.xml đầu, nhưng sitemap_index.xml đọc được đầy đủ sau đó).

## Tóm tắt số liệu

| Domain | Baseline 20/11 | 14/12 | Mới vào sitemap | Rời sitemap | lastmod ≥ 07/12 |
|---|---:|---:|---:|---:|---:|
| quocduy.com.vn | 1.968 | 1.935 | 7 | 40 | 271 |
| semac.com.vn | 1.359 | 1.369 | 11 | 1 | 23 |
| cncnestingline.com | 527 | 548 | 22 | 1 | 11 |
| cabinetmaster.com.vn | 242 | 242 | 0 | 0 | 42 |
| **Cụm Quốc Duy** | **4.096** | **4.094** | **40** | **42** | **347** |
| kingwoodmac.com | 1.307 | 1.276 | 0 | 31 | 0 |
| longphatcnc.com | 1.030 | 1.038 | 8 | 0 | 3 |
| daiphucvinh.com.vn (mình) | 1.965 | 1.978 | — | — | sitemap không có lastmod |

## Phần 1 — Thay đổi theo từng thực thể

### 1.1 Cụm Quốc Duy

**quocduy.com.vn — 7 URL mới, 40 URL rời sitemap, làm mới hàng loạt.**
URL mới (lastmod trong ngoặc):
- https://quocduy.com.vn/may-cnc-cat-4-canh/ (11/12) — máy CNC cắt 4 cạnh cửa tự động
- https://quocduy.com.vn/may-cha-nham-choi-4-mat-ket-hop-dao-bo-goc/ (10/12)
- https://quocduy.com.vn/may-dan-boc-canh-chi-tiet-profile/ (09/12)
- https://quocduy.com.vn/may-chep-hinh-trong-2-dao/ (26/11),
  https://quocduy.com.vn/may-chep-hinh-trong/ (26/11),
  https://quocduy.com.vn/may-phay-router-chep-hinh-ngoai/ (26/11)
- https://quocduy.com.vn/may-dan-canh-tu-dong-da-nang/ (25/11)

Trang mới của quocduy có độ dài tổng trang trung vị ~3.600 từ, meta trung vị
143 ký tự, có Product schema, không có FAQ schema (7/7). Đồng thời 271 URL có
lastmod từ 07/12 trở đi (riêng 08/12: 119 URL; 12/12 loạt trang chà nhám chổi/
chà nhám thùng/bo góc) — cụm đang refresh nội dung theo cụm chủ đề, không chỉ
đăng trang mới.

40 URL rời sitemap gồm các nhóm: máy sơn (cán màng/rulo, 11 URL), máy ép
(nguội/nóng/ghép, ~10 URL), máy mài dao/lưỡi cưa (4), máy làm dây thỏ (3),
CNC router/phay (6), còn lại lẻ. Kiểm chứng mẫu 6 URL ngày 14/12: 4 URL
redirect sang slug mới (vd /bang-tai/ → /bang-tai-cheo-may-dan-canh/,
/may-ep-nguoi-100-tan/ → /may-ep-nguoi/) và 2 URL trả 404 thật
(/may-ghep-ep-nhiet-300-tan/, /may-son-can-mang-1m3/). Kết luận: một phần là
đổi slug, một phần xóa hẳn nhóm sơn/ép — chưa kiểm chứng toàn bộ 40 URL.

**semac.com.vn — 11 URL mới, 1 URL rời (404 thật).** Đợt đăng tập trung
03–05/12: máy bào 4 mặt phôi ngắn, chà nhám băng thanh tròn, chà nhám chổi
4 mặt bo 4 góc, cưa rong CNC 3 lưỡi, dán cạnh tự động 11 chức năng, khoan chân
ghế 2 chiều, khoan liên kết 6 giàn đưa phôi tự động (04/12), phay chà nhám
cạnh, phay CNC router 3 đầu 2 bàn (05/12), tiện cán dao khoan lỗ tự động
(04/12); trước đó máy cắt khoan 2 đầu khung bao cửa (27/11). URL đầy đủ trong
snapshot. Trang mới: trung vị ~2.043 từ, meta trung vị 153 ký tự, Product
schema 11/11, FAQ schema 0/11. URL rời duy nhất
https://semac.com.vn/may-cat-loai-bo-khuyet-tat-go/ trả 404 ngày 14/12.
Đáng chú ý: "chà nhám chổi 4 mặt" xuất hiện cả trên semac (03/12) và quocduy
(10/12) — tiếp tục mẫu nhân bản chủ đề giữa các domain vệ tinh đã ghi ở baseline.

**cncnestingline.com — 22 URL mới vào sitemap nhưng phần lớn không phải bài
mới.** Chỉ 1 URL có lastmod trong tuần này:
https://cncnestingline.com/may-cnc-gia-cong-do-choi-4-dau/ (11/12). 21 URL còn
lại có lastmod từ 03/2025–11/2026 hoặc không có lastmod (máy CNC 1–4 đầu thay
dao, panel saw tự động, khoan 6 mặt 2 đầu khoan kép, làm mộng âm dương 4 trục
16 đầu, tiện CNC 6 chức năng, chép hình chi tiết nhỏ…) — khả năng cao là đưa
thêm sản phẩm cũ vào sitemap, không phải xuất bản mới. Cả 22/22 trang đều có
FAQ schema và 21/22 có Product schema — điểm khác biệt rõ nhất trong cụm;
meta trung vị 131 ký tự, trung vị ~1.779 từ. Có trùng lặp trong chính nhóm
này: /may-cnc-router-2-dau/ và /may-cnc-2-dau-doc-lap-thay-dao/ cùng một title;
 /may-phay-mong-cnc-2-dau-5-truc/ và /may-phay-mong-cnc-5-truc/ cùng title,
cùng độ dài. 1 URL rời sitemap (/may-cat-phay-router-cnc-cao-toc/) redirect về
trang chủ. Ngày 11/12 site cũng refresh loạt trang CNC trung tâm/router.

**cabinetmaster.com.vn — không đổi số URL, refresh hàng loạt 11/12.**
42 URL có lastmod 11/12 (dán cạnh 9 chức năng keo PUR, CNC router 2–4 đầu,
khoan/phay ổ khóa bản lề…) — cập nhật nội dung diện rộng trên site vệ tinh
nhỏ nhất, tập trung ván công nghiệp và phụ kiện cửa.

### 1.2 KINGWOODMAC

0 URL mới, 31 URL rời sitemap (nhóm cưa lọng ~17 URL, cưa xẻ gỗ tròn/nhiều
lưỡi ~7, phay CNC router 4 trục 2, còn lại lẻ), 0 URL có lastmod từ 07/12 —
lastmod mới nhất trong sitemap là 20/11/2026. Kiểm chứng mẫu 6/31 URL rời
sitemap ngày 14/12: **cả 6 vẫn trả 200 tại chính URL đó, meta robots vẫn
"follow, index"** (vd https://kingwoodmac.com/may-cua-long-dai-loan/,
https://kingwoodmac.com/automatic-veneer-splicing-machine/). Đây là loại khỏi
sitemap, không phải xóa trang; chưa rõ chủ ý (lỗi cấu hình sitemap hay chủ động
thu hẹp) — ghi nhận để theo dõi tuần sau, không suy diễn. Trang chủ vẫn ổn định
(title "MÁY CHẾ BIẾN GỖ KINGWOODMAC", meta 135 ký tự).

### 1.3 Long Phát CNC

8 URL mới, 0 URL rời; đợt đăng rõ rệt nhất trong 3 thực thể xét theo trang
thật sự mới: dán cạnh nghiêng & thẳng tự động (03/12), dán cạnh nghiêng thẳng
LF-570 (05/12), dán cạnh nghiêng 45 độ LF-368D (07/12), bộ máy ép uốn cong
160T (03/12), CNC chép hình tự động LP-7225A (04/12), CNC 5 trục 2 đầu làm
việc đồng thời LF-WZ2-4D-2Z (08/12); trước đó gia công trung tâm CNC 5 trục
(25/11) và làm mộng âm CNC 4 đầu (21/11). Chất lượng on-page yếu rõ: meta
description trung vị chỉ 18 ký tự (7/8 trang dưới 40 ký tự), tổng trang trung
vị ~1.071 từ, title bị dính chữ "ZaloZalo" ở cuối 8/8 trang, trang chủ không
có H1 và title là "Home - Long Phát CNC". Có Product schema 8/8, FAQ schema 0/8.

## Phần 2 — Đánh giá tác động lên daiphucvinh.com.vn

Đối chiếu trực tiếp ngày 14/12 với các trang tương ứng của mình:

| Chủ đề đối thủ đẩy | Trang của mình | Nhận xét |
|---|---|---|
| Dán cạnh nghiêng 45° (Long Phát 3 trang 03–07/12; Quốc Duy dán bọc profile 09/12, dán cạnh đa năng 25/11; SEMAC 11 chức năng 03/12) | /may-dan-canh-tu-dong-45-va-90-do-full-option-pro-45mf (meta 150, có FAQ schema, nhưng chỉ 1 H2); /may-dan-canh-tu-dong-90-45-do (meta 160, không FAQ schema); danh mục /san-pham/may-dan-canh-13/ (meta 169 — vượt chuẩn 150–160, có FAQ schema) | Mình đã có trang 45/90°, không thua về độ phủ; thua ở tính hệ thống: đối thủ tách trang theo góc nghiêng/profile, mình chưa có khối so sánh nghiêng–thẳng–profile và FAQ đồng bộ |
| CNC 5 trục / gia công trung tâm (Long Phát 25/11 + 08/12; cncnestingline refresh 11/12) | /may-gia-cong-trung-tam-cnc-5-truc-4-ban-thay-dao-tu-ong (meta 160, ~2.305 từ, 1 H2, không FAQ schema) | Nội dung dài hơn hẳn trang Long Phát (~1.136–1.243 từ) nhưng thiếu FAQ schema và cấu trúc H2 trả lời trực tiếp |
| Chà nhám chổi 4 mặt bo góc (SEMAC 03/12 + Quốc Duy 10/12; Quốc Duy refresh loạt chà nhám 12/12) | Danh mục /san-pham/may-cha-nham-choi-118/ (meta 154, ~3.812 từ, 9 H2, không FAQ schema) | Danh mục mình sâu; chưa xác minh mình có sản phẩm "4 mặt bo góc" thật hay không — không viết khi chưa có dữ kiện sản phẩm |
| FAQ schema (cncnestingline 22/22 trang mới vào sitemap) | Mẫu 9 trang mình kiểm tra: 3/9 có FAQ schema | Đối thủ vệ tinh đang chuẩn hóa FAQ schema diện rộng; mình mới có ở một số danh mục |
| Meta description | Trang chủ mình meta 192 ký tự; /san-pham/may-khoan-cnc-6-mat/ 233; bài cấu tạo khoan 6 mặt 289; danh mục panel saw 110; danh mục dán cạnh 169 | Nhiều trang chủ lực ngoài chuẩn 150–160 ký tự của chính site, trong khi SEMAC trang mới đạt trung vị 153 |
| KINGWOODMAC thu hẹp sitemap | — | Chưa phải đe dọa tăng thêm; nếu họ khôi phục sitemap tuần sau sẽ thấy ngay trong diff |

Tổng thể: cụm Quốc Duy không tăng quy mô (4.096 → 4.094 URL) nhưng tăng tốc
refresh theo cụm chủ đề (347 URL lastmod trong tuần) và nhân bản chủ đề chéo
domain; Long Phát đăng đều trang sản phẩm mới nhưng on-page yếu — cơ hội
vượt bằng chất lượng chuẩn hóa, không cần đua số lượng trang. Sitemap của
mình 1.978 URL (baseline 1.965).

## Phần 3 — Kế hoạch nâng cấp cho daiphucvinh.com.vn (ĐỀ XUẤT, chờ Hải Triều duyệt)

Chuẩn áp dụng cho mọi đề xuất: khối trả lời trực tiếp 40–60 từ đầu mỗi H2,
FAQ hiển thị == FAQ schema, meta description 150–160 ký tự, thông số/giá chỉ
ghi khi có nguồn từ dữ liệu sản phẩm thật. Không tự sửa live, không tự đăng bài.

### Ưu tiên cao

1. **Cụm dán cạnh nghiêng 45°/profile.** Căn cứ: Long Phát 3 trang dán cạnh
   nghiêng 03–07/12 (longphatcnc.com/may-dan-canh-nghieng-45-do-tu-dong-lf-368d/
   và 2 trang LF-570/nghiêng-thẳng), Quốc Duy dán bọc cạnh profile 09/12,
   SEMAC dán cạnh 11 chức năng 03/12. Trang mình: hai trang dán cạnh 45/90° và
   danh mục /san-pham/may-dan-canh-13/. Hành động: bổ sung khối trả lời trực
   tiếp + FAQ hiển thị/schema đồng bộ cho cả hai trang 45/90° (trang 90-45 hiện
   chưa có FAQ schema), thêm mục so sánh dán thẳng/nghiêng 45°/bọc profile
   trong danh mục (chỉ dùng thông số máy thật của mình), rút meta danh mục
   169 → 150–160 ký tự, liên kết nội bộ hai chiều danh mục ↔ trang 45/90°.
2. **Trang gia công trung tâm CNC 5 trục.** Căn cứ: Long Phát đăng CNC 5 trục
   2 đầu 08/12 và gia công trung tâm 5 trục 25/11; cncnestingline refresh cụm
   CNC trung tâm 11/12. Trang mình:
   /may-gia-cong-trung-tam-cnc-5-truc-4-ban-thay-dao-tu-ong (1 H2, không FAQ
   schema). Hành động: cấu trúc lại theo H2 câu hỏi (khối trả lời 40–60 từ),
   thêm FAQ hiển thị == schema, liên kết tới các trang CNC router 4/5 trục
   hiện có; giữ meta 160 ký tự hiện tại.
3. **Chuẩn hóa meta + FAQ cho trang chủ lực đang ngoài chuẩn.** Căn cứ:
   cncnestingline 22/22 trang có FAQ schema, SEMAC meta trung vị 153; mình có
   trang chủ meta 192, khoan 6 mặt 233/289, panel saw 110, dán cạnh 169 ký tự.
   Hành động: rút/viết lại meta về 150–160 cho 5 trang trên; bổ sung FAQ
   hiển thị == schema cho danh mục chà nhám chổi, khoan 6 mặt, panel saw
   (panel saw đã có FAQ schema — kiểm tra khớp nội dung hiển thị).
4. **Kiểm tra độ phủ "chà nhám chổi 4 mặt bo góc".** Căn cứ: SEMAC 03/12 +
   Quốc Duy 10/12 cùng chủ đề, Quốc Duy refresh loạt chà nhám 12/12. Hành
   động: xác minh mình có dòng máy tương ứng thật không; nếu có, nâng cấp
   danh mục /san-pham/may-cha-nham-choi-118/ (thêm khối trả lời + FAQ schema);
   nếu không có sản phẩm, chỉ làm nội dung định nghĩa/giải thích công nghệ
   theo định hướng nội dung giáo dục, không bịa thông số.

### Ưu tiên trung bình

5. **Chép hình trong/ngoài + CNC cắt 4 cạnh cửa.** Căn cứ: Quốc Duy 3 trang
   chép hình 26/11 và máy CNC cắt 4 cạnh cửa 11/12. Hành động: rà soát trang
   chép hình hiện có của mình (đã có nhiều trang tubi chép hình), kiểm tra
   khoảng trống từ khóa "chép hình trong" và "cắt 4 cạnh cửa"; đề xuất bài
   định nghĩa nếu có sản phẩm/giải pháp thật tương ứng.
6. **Nhóm máy phụ trợ SEMAC đăng 03–04/12** (khoan liên kết 6 giàn, khoan chân
   ghế 2 chiều, bào 4 mặt phôi ngắn, cưa rong CNC 3 lưỡi). Hành động: đối
   chiếu danh mục tương ứng của mình, bổ sung khối trả lời trực tiếp cho trang
   nào đang mỏng; không tạo trang mới trùng lặp chỉ để đua số lượng.

### Ưu tiên thấp / theo dõi

7. **KINGWOODMAC:** theo dõi diff tuần sau xem 31 URL có quay lại sitemap
   không; chưa cần hành động nội dung.
8. **Long Phát:** on-page yếu (meta ~18 ký tự, title dính "ZaloZalo", trang
   chủ không H1) — không cần phản ứng riêng ngoài các đề xuất 1–2; chất lượng
   chuẩn hóa của mình là lợi thế sẵn có.
9. **Cabinetmaster refresh dán cạnh PUR/khoan bản lề 11/12:** ghi nhận, đối
   chiếu khi làm đề xuất 1 (dán cạnh) và nhóm khoan bản lề nếu mình có trang.

## Sản phẩm của lần chạy

- Báo cáo này: `seo/phan-tich-seo/doi-thu/bao-cao-tuan-2026-12-14.md`
- Snapshot 14/12/2026: `seo/du-lieu/doi-thu/quoc-duy/2026-12-14.json`,
  `seo/du-lieu/doi-thu/kingwoodmac/2026-12-14.json`,
  `seo/du-lieu/doi-thu/long-phat-cnc/2026-12-14.json`
  (URL + lastmod toàn bộ sitemap; title/meta/H1/số từ cho trang chủ và URL mới)
- Không push GitHub, không sửa nội dung live. Kế hoạch ở Phần 3 chờ Hải Triều duyệt.
