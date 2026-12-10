# Báo cáo Baseline đối thủ — Tuần 0 (20/11/2026)

Chương trình theo dõi đối thủ theo RB-04 · Theo dõi theo **thực thể**: Đại Phúc Vinh
(daiphucvinh.com.vn) · **Cụm Quốc Duy** (quocduy.com.vn, semac.com.vn,
cncnestingline.com, cabinetmaster.com.vn) · **KINGWOODMAC** (kingwoodmac.com) ·
**Long Phát CNC** (longphatcnc.com).

## Điều kiện đo & giới hạn (đọc trước khi dùng số liệu)

- **Đo từ khóa:** google.com, giao diện tiếng Việt, 17:58–18:03 ngày 20/11/2026.
  Vị trí Google xác nhận ở chân trang, nguyên văn: *"Kết quả không được cá nhân hoá ·
  Việt Nam · Hà Nội - Dựa trên địa chỉ IP của bạn"*. Chỉ xét trang 1; đếm các kết quả
  web (organic) liên tục, bỏ qua quảng cáo và các khối Hình ảnh/Địa điểm/Video.
  Trang 1 thường chỉ có 6–8 kết quả web, nên "ngoài top 10" nghĩa là không xuất hiện
  trong các kết quả web của trang 1. Không gặp chặn của Google trong lượt đo này.
- **Lưu ý về điều kiện "không đăng nhập":** hồ sơ trình duyệt đo đang đăng nhập tài
  khoản Google của chính anh (haitrieu.dev@gmail.com); không có thao tác đăng nhập
  trong lúc đo, mọi trang đều ghi "Kết quả không được cá nhân hoá" và phép đo dùng
  pws=0. Thẻ Search Console Insights (chỉ chủ site thấy) xuất hiện ở vài từ khóa và
  **không** được tính là kết quả organic. Muốn điều kiện đăng-xuất tuyệt đối thì đo
  lại bằng hồ sơ chưa đăng nhập — phương pháp và bộ từ khóa giữ nguyên.
- **Dao động trong ngày ở từ khóa đầu ngành:** lúc 14:11 cùng ngày, phép đo độc lập
  ghi daiphucvinh.com.vn **#1** cho "máy chế biến gỗ"; lượt baseline 17:58 ghi
  **#2** (quocduy.com.vn #1). Hai số đều thật tại thời điểm đo — vị trí #1/#2 của từ
  khóa này đang **dao động qua lại giữa mình và Quốc Duy**, chưa ổn định cho một phía.
- **Sitemap:** snapshot lấy sáng 20/11/2026, đã kiểm chứng lại từ file gốc lúc 17:25
  (bản kiểm chứng: `baseline-tuan-0-sitemap-kiem-chung-lai.md` cùng thư mục).
- Vị trí TP.HCM: **chưa đo được** (Google giữ vị trí theo IP; xem kế hoạch mục 4 —
  chờ DataForSEO hoặc người tại chi nhánh TP.HCM đo hộ). Không có số TP.HCM nào
  trong báo cáo này.

## Phần 1 — Quy mô nội dung (sitemap)

| Site | URL trong sitemap | Ghi chú |
|---|---:|---|
| quocduy.com.vn | 1.968 | Site tổng của cụm |
| semac.com.vn | 1.359 | Site tự động hóa của cụm |
| kingwoodmac.com | 1.307 | Độc lập — Bình Dương |
| longphatcnc.com | 1.030 | Độc lập |
| cncnestingline.com | 527 | Của cụm (đã đính chính từ 0 trong summary cũ) |
| cabinetmaster.com.vn | 242 | Của cụm — site vệ tinh nhỏ, chuyên ván công nghiệp |
| **Tổng 6 site** | **6.433** | |
| **Riêng cụm Quốc Duy** | **4.096 URL / 3.483 path riêng biệt** | Gấp ~2,1 lần toàn bộ sitemap của daiphucvinh.com.vn (1.965 URL) |

Cấu trúc URL của cả 6 site gần như **phẳng hoàn toàn** (98–99,9% slug ở cấp gốc, kiểu
WordPress) — khác hẳn cấu trúc `/san-pham/`, `/tin-tuc/` của mình. Hệ quả theo dõi:
phân loại thay đổi phải dựa vào nội dung slug, không dựa vào thư mục URL.

**Trùng lặp nội dung trong cụm Quốc Duy (mức đã kiểm chứng, không mở rộng thêm):**
545 path xuất hiện trên hơn 1 domain của cụm (quocduy + semac trùng nhiều nhất:
349 path; cả 4 domain cùng có: 7 path). Đã kiểm chứng trực tiếp 1 cặp live
`/ban-bi-ho-tro-dua-phoi/` trên quocduy.com.vn và semac.com.vn: cùng một sản phẩm,
cùng thông số, lời văn viết lại nhẹ, gắn nhãn thương hiệu khác nhau. Kết luận ở mức
bằng chứng hiện có: cụm này **nhân bản nội dung sản phẩm giữa các domain vệ tinh**.
(Lưu ý phụ: metadata giá trên 2 trang này không nhất quán — 45.000 GBP phía quocduy,
50.000 VND phía semac — có vẻ là lỗi metadata, không trích làm giá đối thủ.)

## Phần 2 — Thứ hạng 24 từ khóa (Hà Nội, 20/11/2026)

Số = vị trí organic trang 1; "–" = ngoài top 10. Cột AIO = AI Overview có trích
daiphucvinh.com.vn làm nguồn không. Dữ liệu gốc: `baseline-tuan-0-tu-khoa.csv`.

| # | Từ khóa | ĐPV | Quốc Duy | SEMAC | Nesting | Cabinet | KING | Long Phát | #1 | AIO trích ĐPV |
|---|---|---:|---:|---:|---:|---:|---:|---|---|---|
| 1 | máy chế biến gỗ | 2 | 1 | 5 | – | – | – | – | quocduy | Có |
| 2 | máy chế biến gỗ công nghiệp | 1 | 2 | 6 | – | 7 | – | – | **ĐPV** | Có |
| 3 | máy gỗ công nghiệp | 1 | 2 | 5 | – | 6 | – | – | **ĐPV** | Có |
| 4 | máy cnc nesting | 1 | 2 | 3 | 5 | 4 | – | – | **ĐPV** | Có |
| 5 | máy cnc router | – | 2 | 3 | 5 | 4 | – | – | vietmachine | Có |
| 6 | máy gia công trung tâm cnc | 3 | – | 1 | 4 | – | – | – | semac | Có |
| 7 | máy khoan cnc 6 mặt | 1 | 3 | 2 | 7 | 5 | – | – | **ĐPV** | Có |
| 8 | máy cnc ai nesting | 1 | 2 | 5 | 3 | – | – | – | **ĐPV** | Có |
| 9 | máy dán cạnh tự động | 1 | 3 | 2 | – | 5 | – | – | **ĐPV** | Có |
| 10 | máy cưa panel saw | 1 | 3 | 2 | 4 | 5 | – | – | **ĐPV** | Có |
| 11 | máy chà nhám thùng | 2 | – | 1 | – | – | – | – | semac | Có |
| 12 | máy ép cao tần | – | – | – | – | – | – | 6 | mucinthanhdat | Không |
| 13 | máy tiện gỗ cnc | 1 | 3 | 2 | – | – | – | – | **ĐPV** | Có |
| 14 | máy cắt laser fiber | – | – | – | – | – | – | – | thietbivntech | Không |
| 15 | dây chuyền sản xuất nội thất | 4 | – | 1 | – | 5 | 6 | – | semac | Có |
| 16 | dây chuyền cnc nesting | 1 | 2 | 5 | 3 | 6 | – | – | **ĐPV** | Có |
| 17 | máy chế biến gỗ hà nội | –* | – | – | – | – | – | – | daiphucvinh.com* | Không* |
| 18 | máy chế biến gỗ tphcm | – | – | 5 | – | – | – | – | trangvangvietnam | Có |
| 19 | máy chế biến gỗ bình dương | 7 | – | – | – | – | – | – | maychebiengobinhduong | Có |
| 20 | máy cưa bàn trượt | 2 | 1 | 4 | – | 5 | – | – | quocduy | Có |
| 21 | máy bào 4 mặt | 1 | 4 | 3 | – | – | 6 | – | **ĐPV** | Có |
| 22 | máy khoan cnc | – | 5 | 2 | – | – | – | – | cokhi24h | Không† |
| 23 | máy cnc gỗ | – | 3 | 4 | – | – | – | – | vietmachine | Có |
| 24 | máy ghép gỗ | –* | 2 | 4 | – | – | – | – | daiphucvinh.com* | Chưa xác định‡ |

\* Từ khóa 17 và 24: vị trí #1 và nguồn AIO là **daiphucvinh.com (không có .vn)** —
domain thứ hai của chính mình — nên theo đúng domain theo dõi, daiphucvinh.com.vn
đứng ngoài top 10 ở 2 từ này.
† Từ khóa 22: AIO có video YouTube của Đại Phúc Vinh nhưng không có link web .com.vn.
‡ Từ khóa 24: khối AIO vẫn đang tạo sau ~20 giây và sau 1 lần tải lại, không xác
định được trích dẫn; vị trí organic lấy từ lần tải lại hoàn chỉnh.

**Tổng hợp theo domain:**
- **daiphucvinh.com.vn:** top 10 ở **16/24** từ, **#1 ở 10/24** từ; AIO trích dẫn
  **19/24** (không trích 4, chưa xác định 1).
- **semac.com.vn:** top 10 ở **20/24** từ — độ phủ rộng nhất trong tất cả các domain
  được đo, dù chỉ #1 ở 3 từ.
- **quocduy.com.vn:** top 10 ở 15/24, #1 ở 2 (gồm từ khóa đầu ngành ở lượt đo này).
- **cabinetmaster.com.vn:** top 10 ở 10/24 · **cncnestingline.com:** 6/24.
- **kingwoodmac.com:** chỉ 2/24 (đều #6) · **longphatcnc.com:** chỉ 1/24 (#6).

**Độ phủ của cụm Quốc Duy:** cộng cả 4 domain, cụm chiếm **51 vị trí top 10** trên
24 trang kết quả, và có **từ 2 vị trí top 10 trở lên ở 18/24 từ khóa**. Đây là sức
mạnh thật của chiến lược vệ tinh: thua mình ở số lần #1 (5 so với 10) nhưng thắng
áp đảo về độ phủ trang 1.

## Phần 3 — Scorecard mẫu (mốc tuần 0 cho các tuần sau)

| Tiêu chí | Đại Phúc Vinh | Cụm Quốc Duy | KINGWOODMAC | Long Phát CNC |
|---|---|---|---|---|
| URL sitemap | 1.965 (1 site) | 4.096 (4 site) | 1.307 | 1.030 |
| Từ khóa top 10 / 24 | 16 | 20 (ít nhất 1 domain của cụm) | 2 | 1 |
| Số lần #1 / 24 | **10** | 5 | 0 | 0 |
| Tổng vị trí top 10 chiếm được | 16 | **51** | 2 | 1 |
| AIO trích dẫn domain chính | 19/24 | Chưa đo theo domain đối thủ ở lượt này | — | — |
| Điểm mạnh lộ rõ | Giữ đỉnh ở nhóm CNC cốt lõi & từ khóa sản phẩm chủ lực | Độ phủ SERP + nhân bản nội dung đa domain | Mạnh offline/gỗ tự nhiên, yếu ở bộ từ khóa này | Tư vấn giải pháp, gần như vắng mặt ở bộ từ khóa này |
| Điểm yếu lộ rõ | 8 từ ngoài top 10 (xem Phần 4) | Ít #1 hơn mình dù phủ rộng | Chưa phải đe dọa SEO trực tiếp | Chưa phải đe dọa SEO trực tiếp |

## Phần 4 — Phát hiện chính & điểm cần theo dõi

1. **Từ khóa đầu ngành đang tranh chấp dao động.** "Máy chế biến gỗ" đổi ngôi #1
   giữa mình và quocduy.com.vn ngay trong cùng một ngày (14:11 mình #1; 17:58
   Quốc Duy #1). Theo ngưỡng cảnh báo của kế hoạch, đây là mục theo dõi số 1 hàng
   tuần — chưa thể tuyên bố ai "giữ chắc" vị trí này.
2. **SEMAC là domain phủ rộng nhất** (20/24 top 10) — đối thủ SEO đáng gờm nhất
   trong cụm xét theo độ phủ, dù quocduy mới là site tổng.
3. **8 từ khóa mình ngoài top 10** — đây là danh sách keyword gap đợt 1 cho
   Keyword & Cluster (qua cổng CR-01 trước khi sản xuất nội dung):
   máy cnc router · máy cnc gỗ · máy khoan cnc · máy cắt laser fiber ·
   máy ép cao tần · máy chế biến gỗ tphcm · máy chế biến gỗ hà nội* · máy ghép gỗ*.
   (Hai từ * do daiphucvinh.com đứng thay — cần quyết định chiến lược hợp nhất
   tín hiệu về .com.vn thay vì làm nội dung mới.)
4. **Từ khóa địa phương yếu:** "máy chế biến gỗ tphcm" ngoài top 10 và "bình dương"
   chỉ #7 — nhưng phép đo đặt tại Hà Nội nên số địa phương chỉ mang tính tham khảo;
   kết luận phải chờ phép đo đúng vị trí (DataForSEO/chi nhánh).
5. **KINGWOODMAC và Long Phát CNC gần như không hiện diện** ở bộ 24 từ khóa đo tại
   Hà Nội — với SEO, đe dọa hiện tại tập trung gần như toàn bộ vào cụm Quốc Duy.
6. **AI Overview xuất hiện ở 24/24 từ khóa** và trích daiphucvinh.com.vn ở 19 —
   kênh hiển thị mới này đang có lợi cho mình; 4 từ không được trích (ép cao tần,
   laser fiber, hà nội, khoan cnc) trùng với nhóm ngoài top 10.

## Phần 5 — Việc tiếp theo theo kế hoạch

- Hàng tuần (RB-04): diff sitemap 6 site từ snapshot mốc này + đo lại 24 từ khóa;
  cảnh báo ngay nếu có thực thể vượt mình ở bất kỳ từ nào hoặc cụm Quốc Duy chiếm
  ≥3 vị trí top 10 của một từ khóa đầu ngành/CNC cốt lõi.
- Sửa `summary.json` gốc (cncnestingline 0 → 527) hoặc dùng bản kiểm chứng lại làm
  mốc chính thức, tránh diff giả "tăng 527 URL" ở tuần 1.
- Chuyển danh sách 8 từ khóa gap (Phần 4.3) cho Keyword & Cluster phân tích.
- Khi khóa DataForSEO gắn xong: bổ sung phép đo đúng vị trí TP.HCM và Bình Dương
  cho nhóm từ khóa địa phương.


## Phụ lục (bổ sung 20/11/2026, 18:35) — Danh mục site của chính Đại Phúc Vinh

Hải Triều cung cấp danh sách 5 domain của bên mình; đã kiểm chứng trực tiếp trên
trang chủ từng site cùng ngày:

| Domain | Vai trò (theo nội dung site tự giới thiệu) |
|---|---|
| daiphucvinh.com.vn | Site chính — Đại Phúc Vinh CNC / FUVICO |
| daiphucvinh.com | Domain thứ hai của Đại Phúc Vinh CNC (nội dung giải pháp CNC/AI); đang giữ #1 cho "máy chế biến gỗ hà nội" và "máy ghép gỗ" ở lượt baseline |
| holztek.com.vn | Thương hiệu HOLZTEK của Đại Phúc Vinh CNC — máy chế biến gỗ công nghiệp/CNC (nesting, router, panel saw, dán cạnh) |
| woodmaster.com.vn | Thương hiệu Woodmaster — dòng máy gỗ tự nhiên, do Đại Phúc Vinh CNC phân phối |
| irontek.com.vn | Thương hiệu IRONTEK — máy gia công kim loại CNC laser (cắt, hàn, uốn ống), cùng hệ thống hotline bán hàng |

**Đính chính cách đọc 2 kết quả đo trước đó trong ngày:** vị trí #4 của
holztek.com.vn (lượt đo 14:11, từ khóa "máy chế biến gỗ") và #10 của
woodmaster.com.vn (lượt đo tại Bắc Ninh) là **thương hiệu của chính Đại Phúc Vinh**,
không phải đối thủ. Như vậy ở lượt đo 14:11, cụm của mình giữ #1, #4 và có mặt ở
khối video/map pack trên cùng một trang kết quả.

**Giới hạn của baseline hiện tại:** phép đo 24 từ khóa mới theo dõi
daiphucvinh.com.vn (và ghi nhận .com khi nó xuất hiện). Độ phủ thật của cụm
Đại Phúc Vinh (5 domain) trên cùng bộ từ khóa **chưa được đo** — cần một lượt đo
bổ sung theo dõi đủ 5 domain để đặt cạnh con số 51 vị trí top 10 của cụm Quốc Duy.
