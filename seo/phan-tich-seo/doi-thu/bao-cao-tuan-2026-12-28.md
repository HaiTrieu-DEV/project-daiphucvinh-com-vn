# Báo cáo audit đối thủ hàng tuần — 28/12/2026

Đối chiếu với daiphucvinh.com.vn. Mốc diff: snapshot 21/12/2026 (7 ngày).

## Entity mapping (bắt buộc) & điều kiện đo

| Thực thể | Domain |
|---|---|
| Cụm Quốc Duy (MỘT đối thủ) | quocduy.com.vn, semac.com.vn, cncnestingline.com, cabinetmaster.com.vn |
| KINGWOODMAC | kingwoodmac.com |
| Long Phát CNC | longphatcnc.com |
| Thương hiệu hệ nhà (KHÔNG phải đối thủ) | daiphucvinh.com.vn, daiphucvinh.com, holztek.com.vn, woodmaster.com.vn, irontek.com.vn, fuvico.com.vn |

- **Phạm vi cache diff (chuẩn Tầng 1 mục 7, áp dụng từ 28/12/2026):** baseline
  snapshot 21/12/2026 (1 tuần, trong hạn 4 tuần — không bỏ cache, không có lý
  do crawl lại đầy đủ). Thu lại sitemap đầy đủ 6 domain đối thủ + site mình
  bằng script, diff URL thêm/mất/lastmod đổi. Crawl sâu 80 URL: trang chủ 6
  domain, toàn bộ URL mới vào sitemap (24), toàn bộ URL rời sitemap (13), mẫu
  URL lastmod mới nhất từng domain (≤6/domain), mẫu kiểm chứng URL không đổi
  (2/domain, chọn cố định theo vị trí danh sách; 1 mẫu Long Phát trùng URL mới)
  và 10 trang tương ứng của daiphucvinh.com.vn. Snapshot mới bổ sung canonical +
  hash nội dung/schema cho URL đã crawl sâu để tuần sau diff sâu hơn.
- **Giới hạn:** snapshot 21/12 chỉ có sitemap URL+lastmod và chi tiết trang chủ +
  URL mới, chưa có hash toàn site — URL ngoài mẫu crawl sâu **không** kết luận
  "nội dung không đổi", chỉ kết luận sitemap/lastmod không đổi. Mẫu kiểm chứng
  12 URL đều trả 200, canonical tự trỏ đúng (kiểm 28/12) — cache còn khớp ở mẫu.
- Cả 6 domain đối thủ truy cập được kỳ này. cabinetmaster.com.vn có 1 sitemap
  con `sitemap-externals.xml` trả 404 (đã ghi trong snapshot) nhưng sitemap
  chính thu đủ 242 URL như baseline. Sitemap daiphucvinh.com.vn lần fetch đầu
  timeout, tải lại thành công: 1.987 URL, không có lastmod.
- Chi phí/credits: 0 — crawl trực tiếp, không API trả phí, không chạm trần nào.
  Không đo thứ hạng/lượt truy cập/doanh số: các số đó là `unknown`.
- "URL mới" = mới vào sitemap so với 21/12, không đồng nghĩa mới xuất bản
  (trường hợp KINGWOODMAC dưới đây là trang cũ quay lại sitemap); "rời sitemap"
  không đồng nghĩa bị xóa (kiểm chứng từng URL ở phần 1). Số từ = ước lượng
  tổng trang gồm menu/footer, chỉ so tương đối cùng cách đo. Mọi nhận định kèm
  URL + ngày crawl 28/12/2026.

## Tóm tắt số liệu (so với 21/12/2026)

| Domain | 21/12 | 28/12 | Mới vào sitemap | Rời sitemap | lastmod đổi | lastmod ≥ 21/12 |
|---|---:|---:|---:|---:|---:|---:|
| quocduy.com.vn | 1.929 | 1.937 | 9 | 1 | 172 | 181 |
| semac.com.vn | 1.369 | 1.373 | 4 | 0 | 23 | 27 |
| cncnestingline.com | 547 | 547 | 0 | 0 | 5 | 5 |
| cabinetmaster.com.vn | 242 | 242 | 0 | 0 | 0 | 0 |
| **Cụm Quốc Duy** | **4.087** | **4.099** | **13** | **1** | **200** | **213** |
| kingwoodmac.com | 1.276 | 1.274 | 3 (trang cũ quay lại) | 5 (vẫn 200) | 0 | 0 |
| longphatcnc.com | 1.038 | 1.039 | 8 | 7 (vẫn 200) | 3 | 11 |
| daiphucvinh.com.vn (mình) | 1.986 | 1.987 | — | — | sitemap không có lastmod | — |

Số đếm tái lập được từ 3 snapshot `seo/du-lieu/doi-thu/<thực thể>/2026-12-28.json`
(gói bằng chứng dùng chung của lần chạy).

## Phần 1 — Thay đổi theo từng thực thể

### 1.1 Cụm Quốc Duy — đảo chiều: tăng trang trở lại + refresh 213 URL

Khác 2 tuần trước (thu hẹp/gộp trang), tuần này cụm **tăng ròng 12 URL**
(4.087 → 4.099) và vẫn refresh hàng loạt theo cụm chủ đề.

**quocduy.com.vn — 9 trang mới (lastmod 23–26/12), 1 URL rời (404 thật),
181 URL lastmod ≥ 21/12** (25/12: 62; 22/12: 43; 23/12: 30; 24/12: 19;
21/12: 18; 26/12: 9). Trang mới, đều Product schema, không FAQ schema,
~3.700–4.600 từ, 6–8 H2 (kiểm 28/12):

- https://quocduy.com.vn/may-bao-2-mat-cua-che-phoi-nhieu-luoi/ (24/12) — ~4.202 từ, meta 160, 8 H2
- https://quocduy.com.vn/may-boc-mang-co/ (25/12) — ~3.699 từ, meta 133, 7 H2
- https://quocduy.com.vn/may-cha-nham-son-say-uv-canh/ (24/12) — ~4.391 từ, meta 201 (quá dài), 7 H2
- https://quocduy.com.vn/may-cha-nham-veneer-dang-cuon/ (24/12) — ~4.025 từ, meta 147, 8 H2
- https://quocduy.com.vn/may-dan-canh-nhom-to-ong/ (26/12) — ~3.911 từ, meta 130, 8 H2
- https://quocduy.com.vn/may-dong-dai-tu-dong/ (24/12) — ~4.028 từ, meta 20 (rất ngắn), 8 H2
- https://quocduy.com.vn/may-dong-goi-oc-vit/ (25/12) — ~4.121 từ, meta 163, 8 H2
- https://quocduy.com.vn/may-ep-hut-chan-khong-tm/ (24/12) — ~4.635 từ, meta 163, 7 H2
- https://quocduy.com.vn/may-tan-dinh-thuy-luc/ (23/12) — ~3.849 từ, meta 161, 6 H2

Chủ đề trang mới: phụ trợ/hoàn thiện/đóng gói (bọc màng co, đóng đai, đóng gói
ốc vít, tán đinh) + chà nhám sơn/veneer + dán cạnh nhôm tổ ong — mở rộng phủ
công đoạn cuối dây chuyền. URL rời: /may-gia-cong-phay-khoan-xe-van-cnc-ket-hop/
trả 404 thật (kiểm 28/12). Refresh 181 URL tập trung: mộng (47 URL chứa
"mong"), CNC (21), bào (17), dán cạnh (16), chà nhám (14), khoan (13) — đếm
theo slug trong snapshot. Mẫu refresh kiểm sâu: /may-dan-canh-thang/ meta chỉ
18 ký tự, 13 H2, không schema; /may-say-tach-am-go/ meta 29; /san-pham/ meta
123 — refresh nội dung nhưng meta nhiều trang vẫn ngoài chuẩn 150–160.
Trang chủ: meta 139, 7 H2, có FAQ schema (kiểm 28/12).

**semac.com.vn — 4 trang mới, 27 URL refresh.** Trang mới (Product schema,
không FAQ, ~1.900–2.240 từ, chỉ 2 H2):

- https://semac.com.vn/he-thong-may-dong-dinh-pallet-ban-tu-dong/ (26/12) — meta 143
- https://semac.com.vn/may-cha-nham-son-say-canh-uv-23-chuc-nang/ (25/12) — meta 128; cùng chủ đề chà nhám sơn sấy UV cạnh với trang mới của quocduy.com.vn cùng tuần (đẩy đồng bộ trong cụm)
- https://semac.com.vn/may-cua-rong-cnc-phan-loai-go-tu-dong/ (26/12) — meta 37
- https://semac.com.vn/may-phay-tao-ngam-pallet-tu-dong-cap-phoi/ (24/12) — meta 143

Refresh quanh pallet (4), sơn (4), bào (4), nghiền/băm dăm (3) — SEMAC mở cụm
pallet + dăm bào. Trang chủ meta 228 ký tự (ngoài chuẩn, không đổi so tuần trước).

**cncnestingline.com — không trang mới, 5 URL refresh** (21–26/12):
may-cnc-3d-5-truc (kiểm sâu: chỉ ~653 từ, meta 0, 0 H2 nhưng có FAQ schema),
san-pham, đánh mộng âm CNC, làm mộng âm 2 đầu, phần mềm chạy máy CNC cắt gỗ
(~3.744 từ, FAQ schema). FAQ schema diện rộng vẫn là mẫu của domain này.

**cabinetmaster.com.vn — đứng yên hoàn toàn:** 242 URL, 0 lastmod đổi trong
tuần. Trang chủ 15 H2, meta 135, không FAQ schema.

### 1.2 KINGWOODMAC — không đăng mới; trang cũ quay lại sitemap, cụm ổ khóa rời sitemap

3 URL "mới" đều có lastmod 22/02/2025 — trang cũ quay lại sitemap, không phải
bài đăng tuần này: /may-cua-long-dung-cnc/ (meta 153), /may-cua-xe-go-nhieu-luoi/
(meta 144), /may-cua-xe-go-tu-dong/ (meta 144); đều ~1.900–2.250 từ, 1 H2,
Product schema, không FAQ. 5 URL rời sitemap đều thuộc cụm khoan/phay ổ khóa
bản lề cửa và **cả 5 vẫn trả 200 tại chính URL** (kiểm 28/12, meta 130–157) —
rời sitemap, không phải xóa trang; chưa rõ chủ ý (gộp trang hay lỗi sitemap),
ghi nhận theo dõi. Không URL nào có lastmod ≥ 21/12: sau bài AI Nesting 15/12,
KINGWOODMAC chưa đăng thêm bài công nghệ nào trong 2 tuần. Trang chủ không đổi
(meta 135, 3 H2, không FAQ schema).

### 1.3 Long Phát CNC — đăng loạt mới thật, on-page vẫn yếu

8 trang mới (lastmod 21–26/12), 7 URL rời sitemap (cụm cắt khoan cấy ốc/phay
hai đầu GS/LF — cả 7 vẫn 200, chỉ rời sitemap):

- https://longphatcnc.com/may-bao-bon-mat-6-truc-tai-nang/ + /may-bao-bon-mat-6-truc-toc-do-cao/ (26/12) — ~1.500 từ, **meta 0 ký tự**, 8 H2, Product schema
- https://longphatcnc.com/may-bao-hai-mat-noi-chuyen-danh-finger/ (21/12) — meta 158
- https://longphatcnc.com/may-cha-nham-thung-3-truc-1300mm/ (26/12) meta 36; /may-cha-nham-thung-hai-mat/ (25/12) meta 21
- https://longphatcnc.com/may-ghep-van-tu-dong-cao-tan/ (26/12) — meta 26
- https://longphatcnc.com/may-hut-bui-di-dong-dung-pin-giai-phap-thu-gom-bui-linh-hoat-cho-xuong-go/ (22/12) — bài dạng giải pháp ~2.338 từ, meta 128, 6 H2, không schema
- https://longphatcnc.com/may-lat-dao-chieu-phoi/ (26/12) — meta 27

Trang chủ vẫn title "Home - Long Phát CNC", không H1, meta 156. Nhịp đăng sản
phẩm đã quay lại (khác tuần chững 14–21/12) nhưng chất lượng meta/schema không
cải thiện: 6/8 trang mới meta ≤ 36 ký tự, không trang nào có FAQ schema.

## Phần 2 — Đánh giá tác động lên daiphucvinh.com.vn

Đối chiếu trực tiếp 28/12 (trang mình: số từ tổng trang, meta, H2, FAQ schema):

| Chủ đề đối thủ đẩy | Trang của mình (kiểm 28/12) | Nhận xét |
|---|---|---|
| Bào 2 mặt cưa chế phôi nhiều lưỡi (Quốc Duy 24/12, ~4.202 từ, 8 H2, meta 160, không FAQ) | /may-bao-2-mat-cua-che-phoi-nhieu-luoi-phoi-ngan-wm-315ps ~2.208 từ, 2 H2, meta 127, có FAQ schema | Mình có FAQ schema nhưng thua độ sâu + cấu trúc H2 + meta ở đúng trang sản phẩm cùng tên chủ đề |
| Chà nhám sơn sấy UV cạnh — cả quocduy.com.vn (24/12) và semac.com.vn (25/12, bản 23 chức năng) cùng đăng | /san-pham/may-cha-nham-son-say-uv-canh-4-lan-14-cong-doan.html ~2.224 từ, 1 H2, meta 144, FAQ + Product schema | Cụm Quốc Duy đẩy đồng bộ 2 domain cùng chủ đề trong 1 tuần — tín hiệu ưu tiên cụm sơn/UV cạnh; trang mình mỏng H2 nhất trong mẫu |
| Dán cạnh nhôm tổ ong (Quốc Duy 26/12, ~3.911 từ, 8 H2) | /may-dan-canh-nhom-cao-cap-keo-pur-16-chuc-nang ~2.304 từ, 2 H2, meta 155, FAQ schema | Mình phủ dán cạnh nhôm (PUR) nhưng chưa có trang riêng "nhôm tổ ong"; cân nhắc khối nội dung trong trang hiện có trước khi tạo trang mới (keyword master/content-home quyết) |
| Ép hút chân không không khung (Quốc Duy 24/12, ~4.635 từ, 7 H2) | /may-ep-hut-chan-khong-3d-3600mm-ht-v3600p ~2.169 từ, 1 H2, meta 141, FAQ schema | Cùng mẫu: mình thắng FAQ schema, thua độ sâu/H2 |
| Pallet: SEMAC 2 trang mới (đóng đinh bán tự động + phay ngàm cấp phôi) | /san-pham/day-chuyen-may-dong-pallet-tu-dong-woodmaster.html ~2.230 từ, 1 H2, meta 150, FAQ schema; sitemap mình có 10 URL pallet | Mình có dây chuyền pallet nhưng trang mỏng H2; SEMAC đang dựng cụm pallet theo công đoạn |
| Cưa lọng đứng CNC + cưa xẻ gỗ (KINGWOODMAC đưa lại vào sitemap) | /may-cua-long-cnc-ai-nesting-tu-van-chon-may ~5.288 từ, 9 H2, meta 156, FAQ schema; /san-pham/may-cua-xe-go-tam-nhieu-luoi-11661.html ~2.202 từ, 2 H2, **meta 56**, FAQ schema | Cưa lọng mình sâu hơn hẳn; cưa xẻ gỗ meta 56 là điểm yếu tự thân cần sửa bất kể đối thủ |
| Cụm ổ khóa bản lề rời sitemap KINGWOODMAC (5 URL vẫn 200) | /may-phay-o-khoa-ban-le-cua-cnc-full-option-ht-d3100cnc ~2.293 từ, 2 H2, meta 151, FAQ schema; sitemap mình 12 URL ổ khóa | Không đe dọa trực tiếp; nếu KINGWOODMAC thật sự rút cụm này khỏi sitemap lâu dài thì đây là khoảng trống mình đã phủ |
| Ghép ván cao tần (Long Phát 26/12, meta 26) + bào 4 mặt 6 trục meta 0 | /san-pham/may-ghep-van-cao-tan-fuvico-2500mm-ghep-day-80mm.html ~2.259 từ, 2 H2, **meta 91**, FAQ schema | Long Phát không đe dọa về chất lượng; meta 91 của mình là việc tự sửa |
| AI Nesting (không đối thủ nào đăng thêm tuần này) | /may-cnc-ai-nesting ~6.618 từ, 13 H2, meta 157, FAQ schema (kiểm 28/12) | Trang mình đã cải thiện rõ so với đo 21/12 (~4.766 từ, 9 H2, meta 141) — đề xuất ưu tiên cao tuần trước coi như đã được xử lý ở trang này; giữ theo dõi |

Mẫu chung kỳ này: **trang sản phẩm của mình ~2.200 từ, 1–2 H2, có FAQ schema;
trang mới của Quốc Duy ~3.700–4.600 từ, 6–8 H2, không FAQ schema.** Lợi thế
FAQ schema của mình còn nguyên, nhưng khoảng cách độ sâu/cấu trúc H2 ở trang
sản phẩm là điểm đối thủ đang vượt. (Số từ gồm menu/footer cả hai phía, cùng
cách đo; không suy ra thứ hạng — `unknown`.)

Tổng thể: cụm Quốc Duy đảo từ "gộp/thu hẹp" sang "mở rộng + refresh" (tăng ròng
12 URL, refresh 213 URL/tuần, đẩy đồng bộ chà nhám sơn UV cạnh trên 2 domain);
Long Phát đăng loạt trở lại nhưng on-page yếu; KINGWOODMAC đứng yên về nội dung
mới, chỉ xáo trộn sitemap. Sitemap mình 1.987 URL.

## Phần 3 — Kế hoạch nâng cấp cho daiphucvinh.com.vn (ĐỀ XUẤT, chờ Hải Triều duyệt)

Chuẩn áp dụng mọi đề xuất: khối trả lời trực tiếp 40–60 từ đầu mỗi H2 (đoạn
trích đứng độc lập, nêu thẳng thực thể — passage shape ghi kèm từng đề xuất),
FAQ hiển thị == FAQ schema, meta 150–160 ký tự, thông số/giá chỉ khi có nguồn
sản phẩm thật. Không tự sửa live, không tự đăng bài. Không đề xuất nào dựa trên
complaint/review kỳ này (chưa có dữ kiện complaint kiểm chứng được — chuỗi
complaint → demand → page-one → proof point ghi `unknown`, không bịa).

### Ưu tiên cao

1. **Cụm chà nhám sơn sấy UV cạnh.** Căn cứ: quocduy.com.vn/may-cha-nham-son-say-uv-canh/
   (24/12, ~4.391 từ, 7 H2) + semac.com.vn/may-cha-nham-son-say-canh-uv-23-chuc-nang/
   (25/12) đẩy đồng bộ. Trang mình /san-pham/may-cha-nham-son-say-uv-canh-4-lan-14-cong-doan.html
   chỉ 1 H2, meta 144. Hành động: cấu trúc H2 câu hỏi (định nghĩa chà nhám sơn
   sấy UV cạnh, best-for theo loại cạnh/ván, bảng công đoạn 14 bước từ dữ kiện
   máy thật), meta → 150–160, giữ FAQ hiển thị == schema, liên kết nội bộ tới
   hệ thống chà nhám sơn sấy 2 cạnh WM-EUV800 và danh mục chà nhám sơn.
2. **Trang bào 2 mặt cưa chế phôi WM-315PS.** Căn cứ: quocduy.com.vn/may-bao-2-mat-cua-che-phoi-nhieu-luoi/
   (24/12, ~4.202 từ, 8 H2, meta 160). Trang mình 2 H2, meta 127. Hành động:
   meta → 150–160; bổ sung H2 (nguyên lý bào + cưa chế phôi một lần gá, best-for
   phôi ngắn, bảng so sánh với bào 2 mặt dao xoắn của mình), khối trả lời
   40–60 từ/H2, FAQ khớp schema.
3. **Sửa meta 2 trang tự yếu bị đối thủ chạm chủ đề:** /san-pham/may-cua-xe-go-tam-nhieu-luoi-11661.html
   meta 56 → 150–160 (KINGWOODMAC đưa cưa xẻ gỗ nhiều lưỡi lại vào sitemap);
   /san-pham/may-ghep-van-cao-tan-fuvico-2500mm-ghep-day-80mm.html meta 91 →
   150–160 (Long Phát đăng ghép ván cao tần 26/12). Việc nhỏ, không cần viết lại trang.

### Ưu tiên trung bình

4. **Ép hút chân không 3D HT-V3600P** (1 H2, meta 141) trước trang ép hút chân
   không không khung của Quốc Duy (24/12, ~4.635 từ, 7 H2): bổ sung H2 phân
   biệt ép hút chân không 3D có khung/không khung bằng dữ kiện máy thật của
   mình (không khẳng định tính năng máy mình không có), meta → 150–160.
5. **Cụm pallet:** SEMAC dựng 2 trang công đoạn pallet trong 1 tuần; trang dây
   chuyền pallet của mình 1 H2. Hành động: H2 theo công đoạn (cắt, phay ngàm,
   đóng đinh) + liên kết nội bộ 10 URL pallet hiện có thành cụm, không tạo
   trang trùng; cân nhắc trang định nghĩa "dây chuyền đóng pallet" nếu keyword
   master cho phép.
6. **Dán cạnh nhôm tổ ong:** Quốc Duy có trang riêng 26/12; mình có dán cạnh
   nhôm PUR. Hành động: kiểm keyword master/content-home trước — ưu tiên khối
   H2 "nhôm tổ ong" trong trang dán cạnh nhôm hiện có, chỉ tạo trang riêng khi
   Hải Triều chốt nhà nội dung.

### Ưu tiên thấp / theo dõi

7. KINGWOODMAC: theo dõi cụm ổ khóa bản lề rời sitemap có quay lại không;
   nhịp bài công nghệ sau AI Nesting vẫn chưa thành đều đặn (2 tuần không bài mới).
8. Long Phát: nhịp đăng đã quay lại nhưng meta/schema yếu — không phản ứng
   riêng, chỉ giữ các trang cùng chủ đề của mình đạt chuẩn meta.
9. Cabinetmaster đứng yên 1 tuần; cncnestingline refresh mộng âm/CNC 3D —
   gộp vào đề xuất đồng bộ FAQ/H2 trang CNC 5 trục các tuần trước khi triển khai.
10. Đề xuất tuần 21/12 còn mở: panel saw (meta/H2), độ phủ "xả sơn lót", đồng
    bộ FAQ/H2 CNC 5 trục, liên kết cưa lạng/cưa sọc — chưa kiểm chứng triển
    khai kỳ này ngoài trang AI Nesting (đã cải thiện, xem Phần 2).

### What to skip / what won't copy

- **Bỏ qua:** đua số trang phụ trợ/đóng gói theo Quốc Duy (bọc màng co, đóng
  đai, đóng gói ốc vít, tán đinh) khi chưa có dữ kiện mình bán các dòng đó —
  kiểm danh mục thật trước, không tạo trang theo đối thủ; sao chép mẫu trang
  ~4.000 từ/8 H2 nguyên xi cho mọi sản phẩm (chỉ áp cho trang bị đối thủ chạm
  trực tiếp); phản ứng với loạt trang meta 0 của Long Phát; tạo trang "nhôm tổ
  ong" riêng trước khi chốt content-home.
- **Không sao chép được:** tuổi domain/brand "since 2003" và kho ~4.099 URL của
  cụm Quốc Duy, quan hệ link riêng của từng vệ tinh, nhịp refresh 213 URL/tuần
  của họ (nguồn lực biên tập khác nhau). Ngược lại, FAQ schema đồng bộ là lợi
  thế mình đang giữ và đối thủ chính chưa có ở trang sản phẩm mới — giữ chuẩn
  FAQ hiển thị == schema khi nâng độ sâu/H2.
