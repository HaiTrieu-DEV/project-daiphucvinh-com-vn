# Hồ sơ kiến thức dòng máy — Máy chà nhám

- **Dòng máy:** Máy chà nhám (nhóm cha "Máy chà nhám" trên daiphucvinh.com.vn)
- **Site:** daiphucvinh.com.vn
- **Ngày lập hồ sơ:** 15/12/2026 — **Cập nhật lần cuối:** 15/12/2026
- **Nguồn nền:**
  - Phân tích danh mục: `seo/seo-noi-dung/phan-tich-danh-muc-may-cha-nham-2026-12-14.md` (14/12/2026)
  - Kiểm kê sản phẩm: `seo/seo-noi-dung/kiem-ke-san-pham-may-cha-nham-2026-12-14.csv` (149 URL sản phẩm có "chà nhám" trong slug, nền crawl 20–21/11/2026)
  - Gói chuẩn hóa danh mục 14–15/12/2026: `your_files/chuan-hoa-cha-nham-2026-12-14/` — brief tổng hợp CMS `00-brief-tong-hop-cms.md`, danh sách chuyển danh mục `danh-sach-chuyen-danh-muc-cha-nham.csv` (208 dòng), brief 10 gói nội dung 01–10. Lưới sản phẩm chốt từ crawl live 14/12/2026 23:53–23:58 (12/12 danh mục, đủ phân trang) — số lưới trong hồ sơ này theo mốc đó, **chưa thi công CMS** tính đến 15/12/2026.

> Đọc hồ sơ này trước khi viết bất kỳ nội dung nào về máy chà nhám. Chuẩn viết (cách làm) ở repo trung tâm `seo-knowledge-base`; hồ sơ này chỉ giữ dữ kiện của dòng máy trên site này.

## 1. Phân loại và cây danh mục

Nhóm cha "Máy chà nhám" hiện hữu gồm **12 danh mục**: 11 danh mục chà nhám + `may-chuot-go-83` (máy chuốt gỗ — họ hàng gần của chà nhám chổi, dùng đầu chổi nhám cho khâu hoàn thiện tinh/sơn lót; giữ ngoài cây chà nhám, liên kết chéo hai chiều).

Đợt chuẩn hóa 14–15/12/2026 (cây đã duyệt 14/12/2026) **tạo mới 2 danh mục** và **gộp 1 danh mục**:

- **Mới:** `may-cha-nham-choi-thung` — Máy chà nhám chổi thùng, **21 SP** (tách khỏi `may-cha-nham-choi-118`; slug đã chốt giữ nguyên 15/12/2026).
- **Mới:** `may-cha-nham-thung-7-tac` — Máy chà nhám thùng 7 tấc, **3 SP** (WM-700RP, WM-700RRP, WM-700RP-B chuyển từ danh mục Woodmaster; chốt tạo 15/12/2026).
- **Gộp:** `may-cha-nham-thung-woodmaster` (danh mục thùng theo thương hiệu, chồng chéo danh mục theo khổ, lẫn 3 máy sơn lót) — chuyển hết sản phẩm về danh mục theo khổ/sơn lót/7 tấc, sau đó đặt **301** `/san-pham/may-cha-nham-thung-woodmaster/` → `/san-pham/may-cha-nham-thung-1300mm-59/`, rà soát link nội bộ trỏ về URL Woodmaster thay bằng link danh mục đích theo ngữ cảnh khổ máy (không phụ thuộc 301), rồi ẩn/xóa khỏi menu. **Chờ thi công CMS.**
- **Đổi tên hiển thị, giữ URL:** `may-cha-nham-son-trung-quoc-va-dai-loan` đổi tên hiển thị thành **"Máy chà nhám sơn lót"**, giữ nguyên slug/URL. **Chờ thi công CMS.**
- **Đổi vai trò:** `he-thong-may-cha-nham-11` (danh mục chính) từ vai trò cũ "máy chà nhám thùng" thành **trang họ generic "máy chà nhám"** — phân loại toàn hệ, bảng đại diện mỗi lớp máy, link xuống từng danh mục con; đăng cuối cùng sau khi 2 danh mục mới + tên sơn lót đã live để link không 404.

### Lưới đích từng danh mục (sau chuyển, theo CSV chuyển 208 dòng)

CSV chuyển: giữ 119 · chuyển 31 · thêm vào danh mục mới 24 · đưa lại vào lưới 12 · chờ xác nhận 22.

| Danh mục (slug) | Vai trò / từ khóa chính | Lưới đích (SP) | Trạng thái 15/12/2026 |
|---|---|---|---|
| `he-thong-may-cha-nham-11` | Trang họ generic — "máy chà nhám" | 1 chờ (trang thùng tại Hà Nội; 3 máy 700 đã sang danh mục 7 tấc) | Nội dung gói 07 đã nghiệm thu, chờ thi công |
| `may-cha-nham-thung-1300mm-59` | Thùng khổ 1300mm (gồm khối veneer/piano/trục bào/2 mặt) — "máy chà nhám thùng 1300mm" | **32** | Gói 03 đã nghiệm thu, chờ thi công; nhận 301 Woodmaster |
| `may-cha-nham-canh-62` | Chà nhám cạnh (gồm cạnh cong) — "máy chà nhám cạnh" | **25** | Gói 09 đã nghiệm thu, chờ thi công |
| `may-cha-nham-choi-118` | Chổi cạnh/2 bên/trục đứng/2 mặt + chổi 4 mặt + bắn cát/cạo cước — "máy chà nhám chổi" | **23** | Gói 02 (bản thu hẹp) đã nghiệm thu, chờ thi công |
| `may-cha-nham-choi-thung` | **Mới** — chổi thùng 4/6/7/8/12 hàng trục — "máy chà nhám chổi thùng" | **21** | Gói 01 đã nghiệm thu, chờ tạo danh mục trong CMS |
| `may-cha-nham-son-trung-quoc-va-dai-loan` | Sơn lót (đổi tên hiển thị "Máy chà nhám sơn lót", giữ URL) — "máy chà nhám sơn lót" | **19** | Gói 06 đã nghiệm thu, chờ đổi tên + đăng |
| `may-cha-nham-bang` | Chà nhám băng (gồm 2 máy 2 mặt trên dưới cơ cấu băng) — "máy chà nhám băng" | **13** | Gói 08 đã nghiệm thu, chờ thi công |
| `may-cha-nham-tron-114` | Chà nhám tròn — "máy chà nhám tròn" | **11** | Chưa viết lại đợt này (xem mục 8) |
| `may-cha-nham-thung-6-tac-57` | Thùng 6 tấc — "máy chà nhám thùng 6 tấc" | **10** (9 chính thức + 1 chờ WM-400VRR) | Gói 04 đã nghiệm thu, chờ thi công |
| `may-cha-nham-thung-9-tac-58` | Thùng 9 tấc — "máy chà nhám thùng 9 tấc" | **10** chính thức (gồm WM-1000RRK) | Gói 05 đã nghiệm thu, chờ thi công |
| `may-cha-nham-bo-60` | Bo / giảm bén cạnh — "máy chà nhám bo" | **5** | Chưa viết lại đợt này (xem mục 8) |
| `may-cha-nham-thung-7-tac` | **Mới** — thùng 7 tấc (khổ 700mm) — "máy chà nhám thùng 7 tấc" | **3** | Gói 10 đã nghiệm thu, chờ tạo danh mục trong CMS |
| `may-cha-nham-thung-woodmaster` | Danh mục theo thương hiệu — **gộp, chờ 301** về `may-cha-nham-thung-1300mm-59` | 0 sau chuyển | Chờ thi công CMS |
| `may-chuot-go-83` | Máy chuốt gỗ (ngoài cây chà nhám, liên kết chéo) — "máy chuốt gỗ" | 16 (giữ nguyên) | Không thuộc đợt chuẩn hóa |

Bối cảnh trước chuẩn hóa (phân tích 14/12/2026, nền crawl 21/11/2026): bảng thông số các danh mục chỉ "kể tên" khoảng 95/149 sản phẩm; 54/149 sản phẩm không nằm trong bảng thông số danh mục chà nhám nào; 13 trường hợp lẫn danh mục rõ (chổi thùng/drum trong choi-118, băng trong canh-62, sơn lót trong Woodmaster, bo trong tron-114) và 4 trang sản phẩm mồ côi khỏi lưới. Số lượng theo lớp máy trong phân tích (ví dụ chổi thùng 13 SP) đã bị lưới live 14/12 vượt qua — **không dùng lại số cũ**, dùng lưới đích ở bảng trên.

## 2. Phân loại họ máy và thuật ngữ

| Họ máy | Dấu hiệu nhận diện | Danh mục đích |
|---|---|---|
| **Thùng (drum)** | Trục thùng mang băng nhám chà mặt phẳng khổ rộng; phân theo khổ làm việc (6 tấc / 7 tấc / 9 tấc / 1300mm); gồm biến thể veneer, piano, trục bào, 2 mặt | `thung-6-tac-57`, `thung-7-tac`, `thung-9-tac-58`, `thung-1300mm-59` |
| **Chổi thùng** | Nhiều **hàng trục chổi** (4/6/7/8/12 hàng trục) trong thân máy khổ rộng dạng thùng; phá sơn lót/xả lót, làm nổi vân (kèm điều kiện chạy thử mẫu), hoàn thiện bề mặt tấm | `may-cha-nham-choi-thung` (21 SP; phân nhóm theo số hàng trục 4 / 6 / 7–8 / 12 + hai mặt + phôi ngắn) |
| **Chổi cạnh / 2 bên / trục đứng** (chổi khác) | Đầu chổi xử lý cạnh, 2 bên, 2 mặt, trục đứng, 3 vùng — chi tiết định hình, phào chỉ, khung cửa, chân ghế, nan gỗ | `may-cha-nham-choi-118` |
| **Chổi 4 mặt** | Chổi bao quanh 4 mặt phôi (8/9 trục trở lên theo model); **không bo góc được** (xem mục 4) | `may-cha-nham-choi-118` (chưa tách danh mục riêng; xét tách khi có thêm model hoặc từ khóa 4 mặt đo có volume) |
| **Băng** | Băng nhám chạy vòng: băng nằm, băng đứng, băng tam giác; gồm 2 máy "2 mặt trên dưới" cơ cấu băng (11719/11720) | `may-cha-nham-bang` (13 SP) |
| **Cạnh** | Chà cạnh thẳng/cạnh cong của tấm, cánh tủ | `may-cha-nham-canh-62` (25 SP) |
| **Tròn** | Chà chi tiết tròn: cây tròn, song tròn, núm tròn, con tiện (WM-1200S chờ xác nhận) | `may-cha-nham-tron-114` (11 SP) |
| **Bo / giảm bén cạnh** | Bo cạnh, bo cong, giảm bén (làm tù cạnh sắc) | `may-cha-nham-bo-60` (5 SP) |
| **Sơn lót** | Thùng sơn: chà xả lớp sơn lót giữa các lớp sơn; gồm dòng Woodmaster (Trung Quốc) + Sherng Yuan/ShengShing (Đài Loan) | `may-cha-nham-son-trung-quoc-va-dai-loan` (19 SP, tên hiển thị mới "Máy chà nhám sơn lót") |
| **Chuốt gỗ** | Đầu chổi nhám hoàn thiện tinh/sơn lót, họ hàng gần của chà nhám chổi | `may-chuot-go-83` (ngoài cây, liên kết chéo) |
| **Bắn cát xả lót + cạo cước** | Máy bắn cát xả lót WM-16PC2 và máy cạo cước 5 trục (cạo cước vân gỗ) — xếp **họ chổi** theo chốt 14/12/2026 | `may-cha-nham-choi-118` |

**Điểm phân biệt dễ nhầm nhất:**

- **Chổi thùng vs thùng drum:** cùng thân khổ rộng dạng thùng nhưng cơ cấu khác hẳn — chổi thùng dùng nhiều hàng trục **chổi** (xả lót, nổi vân, hoàn thiện chi tiết/bề mặt không phẳng tuyệt đối), thùng drum dùng trục thùng mang **băng nhám** chà phẳng mặt tấm. Đây là lỗi lẫn danh mục cũ: 5 máy chổi thùng + 1 máy drum từng nằm trong `may-cha-nham-choi-118`.
- **Chổi thùng vs chổi 4 mặt:** chổi thùng chà mặt trên (hoặc hai mặt) của tấm khổ rộng theo hàng trục; chổi 4 mặt bao quanh 4 mặt của phôi thanh/chi tiết. Chổi 4 mặt **không bo góc được**; nhu cầu vát cạnh có máy trang bị **4 trục vát cạnh** riêng (mục 4).
- **Chổi cạnh/2 bên/trục đứng vs chổi thùng:** cùng họ chổi nhưng khác khổ và bề mặt xử lý (cạnh/chi tiết định hình vs mặt tấm khổ rộng) — từ đợt chuẩn hóa tách thành hai danh mục riêng.
- **Sơn lót vs thùng thường:** cùng dạng thùng nhưng sơn lót chuyên chà xả lớp sơn lót; máy sơn veneer SYC-1300RR-I giữ ở danh mục sơn lót theo bản chất sơn, không chuyển sang khối veneer của thùng 1300mm.
- **Bo/giảm bén vs tròn:** máy bo tròn giảm bén cạnh thuộc họ bo, không thuộc họ tròn (từng lẫn trong `tron-114`, đã đưa về `bo-60` trong lưới đích).

**Quy ước khổ (Hải Triều chốt 15/12/2026):**

- Khổ làm việc **700mm → 7 tấc**; khổ **1000mm → 9 tấc**. Danh mục 9 tấc chứa **cả khổ 910mm lẫn 1000mm** (4 model Sherng Yuan 910mm + 6 model Woodmaster 1000mm).
- Khổ 700mm toàn cây có **9 SP** (kiểm chứng trang sản phẩm thật 15/12/2026): thùng thường chỉ **3** (WM-700RP, WM-700RRP, WM-700RP-B — lập danh mục 7 tấc), veneer/trục bào 2 (ở thùng 1300mm), sơn lót 3, chổi thùng 1. Máy veneer/piano/trục bào chuyên dụng vẫn ở danh mục 1300mm theo lưới hiện tại; danh mục 6 tấc không nhận máy khổ 700mm.
- Quy ước cũ (1000mm xếp về 1300mm) đã bị thay thế — không dùng lại.

**Thuật ngữ cần dùng đúng:**

- "Hàng trục" cho chổi thùng (4/6/7/8/12 hàng trục); "trục" cho thùng drum/sơn lót (2 trục, 3 trục…).
- Tên hiển thị chuẩn "Máy chà nhám sơn lót" thay cho tên cũ theo xuất xứ; yếu tố Trung Quốc/Đài Loan chỉ giữ ở từ khóa phụ, mục phân loại và FAQ so sánh xuất xứ vì đúng dữ kiện sản phẩm.
- Từ khóa chính đã chuẩn hóa bỏ dạng plan v5 cũ: "máy chà nhám thùng 1300mm" (bỏ "thông tin tổng hợp về…"), "máy chà nhám thùng 6 tấc" (bỏ "top 3 máy chá nhám thùng 6 tấc tốt nhất 2025" — lỗi chính tả + ý định xếp hạng theo năm), "máy chà nhám sơn lót" (bỏ "máy chà nhám sơn trung quốc và đài loan uy tín hàng đầu"), trang họ "máy chà nhám" (bỏ vai trò "máy chà nhám thùng" của danh mục chính).

## 3. Câu hỏi người mua và hiểu lầm thường gặp

| Câu hỏi / hiểu lầm | Trả lời đúng (theo dữ kiện đã xác nhận) | Đã phủ ở đâu |
|---|---|---|
| "Có máy chà nhám cầm tay / máy chà nhám rung không?" | **Không có hàng** chà nhám cầm tay/rung (chốt 14/12/2026). Nội dung phủ từ khóa trung thực: giải thích khác biệt cầm tay/rung với máy công nghiệp (sửa chữa tại chỗ vs hàng loạt, giữ biên dạng/lẹm góc, năng suất, bụi) và dẫn về máy công nghiệp tương ứng — không bịa sản phẩm. | Danh mục chính (mục riêng + bảng so sánh + 2 FAQ), canh-62 (mục riêng + 2 FAQ), bang (1 FAQ + bảng so sánh), choi-118 (1 FAQ). Đề xuất bổ sung 1 FAQ cho bo-60, tron-114, sơn lót — chưa làm. |
| "Chổi 4 mặt có bo góc được không?" | **Không.** Có máy trang bị 4 trục vát cạnh cho nhu cầu vát cạnh (chốt 14/12/2026). | Gói choi-118 (bản thu hẹp) |
| "Chổi thùng khác thùng drum thế nào, chọn loại nào?" | Khác cơ cấu: hàng trục chổi (xả lót, nổi vân, hoàn thiện) vs trục thùng băng nhám (chà phẳng mặt tấm) — xem mục 2. | Gói chổi thùng (bảng phân biệt chổi thùng / drum / 4 mặt / chổi cạnh), gói thùng 1300mm |
| "Máy khổ 700mm / 1000mm thuộc mấy tấc?" | 700mm = 7 tấc, 1000mm = 9 tấc (9 tấc gồm cả 910mm) — quy ước chốt 15/12/2026, ghi kèm trong bài. | Các gói thùng theo khổ, chổi thùng |
| "Máy 2 mặt trên dưới là cơ cấu chổi hay băng?" | Cơ cấu **băng nhám** (11719/11720, chốt 14/12/2026) — thuộc họ băng. | Gói bang |
| "Máy bắn cát / cạo cước thuộc họ nào?" | Họ **chổi** (WM-16PC2 + cạo cước 5 trục, chốt 14/12/2026). | Gói choi-118 |
| "Chà veneer/piano dùng máy nào?" | Khối veneer/piano/trục bào/2 mặt nằm trong danh mục thùng 1300mm; máy sơn veneer SYC-1300RR-I ở danh mục sơn lót theo bản chất sơn. | Gói thùng 1300mm, gói sơn lót |
| "WM-700RP-B chà mặt dưới cơ cấu thế nào?" | **Chờ xác nhận** — trang sản phẩm chỉ có tên gọi, không mô tả cơ cấu; nội dung ghi trung thực, hướng khách xác nhận với kỹ sư. | Gói thùng 7 tấc |

## 4. Dữ kiện đã xác nhận

| Dữ kiện | Ngày | Người xác nhận | Nguồn |
|---|---|---|---|
| Duyệt cây danh mục chuẩn hóa: tạo mới danh mục chổi thùng, gộp Woodmaster, đổi tên hiển thị sơn lót giữ URL | 14/12/2026 (23:52) | Hải Triều | Brief tổng hợp CMS; phân tích danh mục mục 4 |
| 2 máy "chà nhám 2 mặt trên dưới" 11719/11720 cơ cấu **băng nhám** → họ băng, đưa lại vào lưới `may-cha-nham-bang` | 14/12/2026 | Hải Triều | Brief tổng hợp CMS; brief gói 08 |
| Máy bắn cát xả lót WM-16PC2 + máy cạo cước 5 trục xếp **họ chổi** (`may-cha-nham-choi-118`) | 14/12/2026 | Hải Triều | Brief tổng hợp CMS |
| Công ty **không có hàng** máy chà nhám cầm tay/rung — nội dung phủ từ khóa trung thực, không khẳng định có hàng | 14/12/2026 | Hải Triều | Brief tổng hợp CMS |
| Chổi 4 mặt **không bo góc được**; có máy trang bị **4 trục vát cạnh** | 14/12/2026 | Hải Triều | Brief tổng hợp CMS; brief gói 02 |
| Quy ước khổ: **700mm → 7 tấc, 1000mm → 9 tấc** (9 tấc chứa cả 910 lẫn 1000mm); nếu chưa có danh mục 7 tấc mà số SP khổ 700 đủ dày thì bổ sung danh mục 7 tấc mới | 15/12/2026 | Hải Triều | Brief tổng hợp CMS; brief gói 04/05 |
| Khổ 700mm toàn cây 9 SP thật (thùng thường 3, veneer/trục bào 2, sơn lót 3, chổi thùng 1); chưa có danh mục thùng 7 tấc trên live lẫn plan v5 | 15/12/2026 | Kiểm chứng trang sản phẩm thật | Brief tổng hợp CMS |
| WM-1000-S4R + WM-1300-S4R (4 hàng trục) vào danh mục chổi thùng mới (19 → **21 SP**, dải 4/6/7/8/12 hàng trục) | 15/12/2026 | Hải Triều | Brief tổng hợp CMS; brief gói 01 |
| **Giữ slug `may-cha-nham-choi-thung`** | 15/12/2026 | Hải Triều | Brief tổng hợp CMS |
| **Giữ TOC anchor link** (`fv-toc` neo tới H2) trong nội dung danh mục — cả 9 gói đầu đã bổ sung lại anchor khớp H2 | 15/12/2026 | Hải Triều | Brief tổng hợp CMS; brief các gói |
| WM-1000RRK vào **bảng chính thức** danh mục 9 tấc (9 → **10 model**; máy **3 trục duy nhất** trong 10 model, 9 model còn lại 2 trục) | 15/12/2026 (09:26) | Hải Triều | Brief tổng hợp CMS; brief gói 05 |
| **Tạo danh mục thùng 7 tấc với 3 SP** (WM-700RP, WM-700RRP, WM-700RP-B); từ khóa chính "máy chà nhám thùng 7 tấc" | 15/12/2026 (09:26) | Hải Triều | Brief tổng hợp CMS; brief gói 10 |
| Lưới sản phẩm chốt từ crawl live 12/12 danh mục; CSV chuyển 208 dòng (giữ 119, chuyển 31, thêm vào danh mục mới 24, đưa lại vào lưới 12, chờ xác nhận 22) | 14/12/2026 (23:53–23:58) | Crawl live | Brief tổng hợp CMS; `danh-sach-chuyen-danh-muc-cha-nham.csv` |
| Phủ từ khóa ngành "chế biến gỗ" bổ sung vào cả 10 gói theo nhận xét Hải Triều — sau bổ sung mỗi bài **5–8 lần** (xem mục 6) | 15/12/2026 | Hải Triều (nhận xét) + đếm script từng gói | Brief các gói 01–10 |

## 5. Lỗi dữ liệu trang sản phẩm đã biết

Nguyên tắc đã áp dụng trong 10 gói: anomaly **loại khỏi kết luận/bảng/dải thông số**, chỉ flag trong brief, không trích số sai vào nội dung; giữ nguyên theo lưới live, chờ sửa ở nguồn khi thi công CMS. Danh sách còn mở tính đến 15/12/2026:

| Sản phẩm / model | Lỗi dữ kiện | Cách xử lý trong nội dung |
|---|---|---|
| WM-1300-S6TB (chổi thùng) | Bảng thông số lẫn khổ 1000/1300mm (block đầu ghi 1000mm, block sau 1300mm — nghi copy từ bản 1000) | Không dùng giá trị lẫn để kết luận |
| WM-1000-S8D / WM-1300-S8D (chổi thùng) | Tốc độ băng tải ghi "120m/giờ", khác hẳn các model còn lại | Loại khỏi dải tốc độ |
| STA-1000 (chổi thùng) | Chưa công bố số hàng trục | Ghi trung thực trong bài |
| WM-700-S6TB (chổi thùng) | Tên lưới ghi 700mm/12 hàng trục nhưng slug ghi `2-mat-600mm-12-hang-truc` | Flag, chờ sửa nguồn |
| WM-WB9 (chổi) | Kích thước máy ghi "…1500m" thiếu đơn vị mm | Loại khỏi dải kích thước |
| WM-S8B4 (chổi) | FAQ trang sản phẩm ghi công suất 15 kW lệch bảng thông số 18 kW | Không trích FAQ |
| GB-100 (chổi) | "Tốc độ băng nhám 0=1102m/ph" bất thường | Không dùng |
| SL-300-8S (chổi 4 mặt) | Dài ngắn nhất 840mm cao bất thường so với nhóm 4 mặt | Giữ nguyên vì là số công bố (đầu trên dải 150–840mm) |
| WM-1300RP-B (thùng 1300mm) | Trang sản phẩm ghi chiều rộng làm việc 1000mm, băng nhám 1030×2000 (giống bản 1000RP-B) trong khi tên/model là 1300mm | Không dùng để kết luận dải bảng; cần sửa trang sản phẩm |
| WM-25RP (thùng 6 tấc) | Motor trục thứ hai ghi "7.5w (10Hp)" — lỗi đơn vị, hiểu là 7,5 kW theo cặp HP | Dải bảng dùng 7,5–11 kW; nên sửa trang sản phẩm |
| WM-40RP (thùng 9 tấc) | FAQ trang sản phẩm ghi công suất "khoảng 5–7,5 kW", "độ dài 1000mm", mâu thuẫn bảng thông số 15+11 kW | Dùng bảng thông số; nên sửa FAQ trang sản phẩm |
| WM-40RP-TB (thùng 9 tấc) | Chiều rộng ghi "40–1000mm"; tổng công suất 27,87 kW lặp cho cả cụm trên và dưới | Bảng ghi rõ tính theo mỗi cụm |
| WM-1000RK (thùng 9 tấc) | Tốc độ băng tải ghi "6–30/phút" thiếu đơn vị m | Dải tốc độ không dựa riêng vào model này |
| WM-1000RP-B (thùng 9 tấc) | Tên file ảnh đại diện chứa "wm-1300rp-b" dù model 1000mm | Chưa dùng ảnh model này; kiểm tra lại ảnh trang sản phẩm |
| WM-1300RRS (sơn lót) | Tốc độ đưa phôi ghi "5-26kw" (lỗi đơn vị, phải là m/phút) | Dải tốc độ lấy từ model còn lại; nên sửa trang sản phẩm |
| WM-EG1600 (cạnh) | Bản URL cũ ghi trọng lượng "1700mm"; GF-506NE ghi trọng lượng "550/630 kgs" | Loại "1700mm" khỏi dải trọng lượng |
| WM-700RP-B (thùng 7 tấc) | "Mặt dưới" chỉ có tên gọi, không mô tả cơ cấu; thứ tự kích thước máy 3 model 7 tấc không có nhãn D×R×C; WM-700RP công bố HP còn 2 model kia kW | Ghi trung thực; bảng ghi "theo thứ tự công bố", giữ nguyên đơn vị gốc, không quy đổi |
| Video gói 9 tấc | Chú thích video nhúng hiện tại ghi máy 6 tấc SY-2560RP (kế thừa nền cũ) | Chưa thay vì chưa kiểm chứng được video đúng dòng 9 tấc thuộc kênh công ty; cân nhắc thay khi thi công |

**Trùng mã model còn mở** (giữ nguyên theo lưới live, chờ CMS xử lý khi chuyển lưới): WM-250S ×2 (băng 2400/2500), WM-48H (băng đứng trùng máy cạnh đứng), EG1600 ×2 (URL mới/cũ), WM-C2 ×2, WM-1300-P2C2 (chổi thùng 6 hàng trục trùng model 4 hàng trục ở choi-118), SP-2130 (thùng 1300mm trùng sơn lót; trong sơn lót cũng có 2 trang SP-2130), SY-1300RP ×2 trong thùng 1300mm.

## 6. Từ khóa chính, phụ và từ khóa ngành

- **Bản đồ từ khóa:** 69 dòng chứa "chà nhám", tổng volume ghi trong bản đồ ≈ **12.200/tháng** (phân tích 14/12/2026). Từ khóa generic "máy chà nhám" 5.000/tháng đang hiển thị tại danh mục chính — đúng vai trò trang họ sau chuẩn hóa.
- **Từ khóa chính theo danh mục:** xem cột "Vai trò / từ khóa chính" ở bảng mục 1. Từ khóa phụ giữ biến thể khổ/số trục/giá (ví dụ 6 tấc: 600mm/630mm/2 trục/2 mặt/giá; sơn lót: giữ yếu tố Trung Quốc/Đài Loan; bo: phụ "giảm bén cạnh", "bo cong"). Bản đồ không có dòng riêng cho biến thể 700mm/2 trục/3 trục của khổ 7 tấc (chỉ có dòng chung "máy chà nhám thùng 2 trục/3 trục") — từ khóa phụ gói 7 tấc là gợi ý biến thể, không bịa volume; dòng "máy chà nhám thùng 7 tấc" trong bản đồ chưa ghi volume, URL đang hiển thị là trang sản phẩm WM-700RRP.
- **Khoảng trống trước đợt chuẩn hóa:**
  - **Chổi thùng chưa có trang đích:** "máy chà nhám chổi thùng" 50/tháng chưa gán được; "máy chà nhám chổi 6 trục" 50 hiển thị bằng trang sản phẩm; "máy chà nhám chổi" 50 hiển thị bằng trang sản phẩm chổi 4 mặt 8 trục mồ côi. → Đã xử lý bằng danh mục mới `may-cha-nham-choi-thung` (chờ thi công live).
  - **Cầm tay/rung không có sản phẩm:** "máy chà nhám cầm tay" 500 + "máy chà nhám gỗ cầm tay" 500 + "máy chà nhám rung" 500/tháng, cùng "máy chà nhám điện", "máy chà nhám đánh bóng", "máy chà nhám vuông/rung vuông" — khoảng trống sản phẩm, không chỉ nội dung. Chủ trương đã chốt: phủ trung thực bằng nội dung giải thích + dẫn về máy công nghiệp (mục 3), không khẳng định có hàng.
  - 14 dòng "chưa gán được" trong bản đồ (đáng chú ý: "chà nhám gỗ" 500, "quy trình chà nhám gỗ" 50 — ý định thông tin, hợp bài định nghĩa, chưa viết) và 16 dòng hiển thị bằng trang sản phẩm thay vì danh mục (lớn nhất "máy chà nhám băng" 500 — gói bang 13 SP củng cố lấy lại; "máy chà nhám thùng 1300mm"/"6 tấc" gán lại về đúng danh mục con đã tồn tại).
  - Veneer/piano/trục bào (~9 SP trong họ thùng) chưa có khối nội dung riêng trước đợt này → đã bổ sung khối vào thùng 1300mm; "máy chà nhám bo" chưa có volume đo trong bản đồ, chưa có từ khóa "giảm bén/bo cong" — bo-60 chưa viết lại (mục 8).
- **Từ khóa ngành "chế biến gỗ":** sau đợt bổ sung 15/12/2026 theo nhận xét Hải Triều, mỗi bài trong 10 gói phủ cụm "chế biến gỗ" **5–8 lần** trong văn bản hiển thị (đếm bằng script từng gói: chổi thùng 6, choi-118 5, thùng 1300mm 8, 6 tấc 6, 9 tấc 6, sơn lót 6, danh mục chính 8, cạnh 5, băng 5, 7 tấc 5). Cách viết: sửa câu có sẵn, viết tự nhiên theo góc riêng của từng trang (xưởng / dây chuyền / ngành / máy chế biến gỗ), không nhồi cụm trơ, không thổi phồng quy mô; đúng **1 link** anchor "máy chế biến gỗ" theo mẫu sẵn có của từng gói, không thêm link/anchor mới; sửa trong FAQ phải đồng bộ SchemaNew nguyên văn.

## 7. Liên kết nội bộ chuẩn

- **Trang họ xuống danh mục con:** `he-thong-may-cha-nham-11` link xuống toàn bộ danh mục con của cây mới (gồm chổi thùng, thùng 7 tấc, sơn lót tên mới) — đăng **cuối cùng** để link không 404.
- **Chéo họ chổi:** `may-cha-nham-choi-thung` ↔ `may-cha-nham-choi-118` ↔ `may-chuot-go-83` (chuốt gỗ liên kết chéo hai chiều với cả choi-118 và chổi thùng); chổi thùng link sang thùng drum `may-cha-nham-thung-1300mm-59` ở bảng phân biệt, và ngược lại khi so sánh cơ cấu.
- **Thùng theo khổ link chéo nhau:** 6 tấc ↔ 7 tấc ↔ 9 tấc ↔ 1300mm (link chéo 7 tấc đã bổ sung vào gói 03/04/06/07/08); ngữ cảnh khổ 630mm/6 tấc trỏ về danh mục 6 tấc, ngữ cảnh máy sơn Woodmaster trỏ về danh mục sơn lót — thay link Woodmaster cũ theo ngữ cảnh, không phụ thuộc 301.
- **Thứ tự đăng để tránh link 404:** tạo 2 danh mục mới trước → chuyển sản phẩm theo CSV → đổi tên sơn lót → gộp Woodmaster + 301 → đăng các gói còn lại (trang đích trước, trang họ cuối) → báo nghiệm thu live → IndexNow/sitemap. Chi tiết 6 bước ở brief tổng hợp CMS.
- **TOC anchor:** giữ block `fv-toc` neo tới H2 (chốt 15/12/2026); khi đăng kiểm tra anchor nhảy đúng từng H2 và text TOC khớp nguyên văn H2.

## 8. Lịch sử đợt nội dung

| Ngày | Đợt nội dung | Phạm vi | Trạng thái / việc còn lại |
|---|---|---|---|
| 14/12/2026 | Phân tích danh mục máy chà nhám + kiểm kê 149 SP | Toàn cây 12 danh mục | Hoàn thành; cây chuẩn hóa được Hải Triều duyệt 14/12 23:52 |
| 14–15/12/2026 | Chuẩn hóa danh mục chà nhám — **10 gói nội dung** (01 chổi thùng, 02 choi-118 thu hẹp, 03 thùng 1300mm, 04 thùng 6 tấc, 05 thùng 9 tấc, 06 sơn lót, 07 danh mục chính trang họ, 08 băng, 09 cạnh, 10 thùng 7 tấc), gồm bổ sung phủ từ khóa ngành "chế biến gỗ" 15/12 | 10 danh mục | **Đã nghiệm thu gói** (FAQ hiển thị == schema 8==8, TOC anchor khớp H2, 0 inline style theo brief từng gói); **chờ Hải Triều thi công CMS 6 bước** (tạo 2 danh mục mới, chuyển lưới theo CSV 208 dòng, đổi tên sơn lót, 301 Woodmaster, đăng nội dung, IndexNow) **rồi nghiệm thu live** |
| Chưa làm | Viết lại nội dung **bo-60** (đích 5 SP, nhận máy bo từ tron-114) và **tron-114** (đích 11 SP) theo lưới mới | 2 danh mục | Bảng thông số/nội dung hiện tại còn phản ánh lưới cũ; đề xuất gói bổ sung sau khi chuyển lưới; kèm đề xuất 1 FAQ cầm tay/rung cho bo-60, tron-114, sơn lót |
| Chưa làm | Bài định nghĩa ý định thông tin ("quy trình chà nhám gỗ" 50/tháng) | Bài tin | Đề xuất trong phân tích 14/12, chưa viết |

Ngoài cây chà nhám: 19 SP "ngoài cây" trong CSV chuyển (máy chính họ khác/dây chuyền/phụ trợ) giữ ở danh mục máy chính của chúng, không thuộc đợt chuẩn hóa này.

## 9. Điểm chờ xác nhận

**22 SP "chờ xác nhận" trong CSV chuyển — chưa chuyển cho tới khi chốt:**

- Trong/gần cây: **WM-400VRR** phôi ngắn 400mm (đề xuất thùng 6 tấc theo khổ gần nhất, chưa vào bảng chính thức gói 04); **con tiện WM-1200S** (đang ở lưới băng, đề xuất tron-114); **trang "máy chà nhám thùng tại Hà Nội"** (không model/khổ, chỉ ở danh mục chính — giữ ở trang họ hay xử lý riêng); **máy lau ván WM-1300STC** (không phải máy chà nhám, đang ở lưới Woodmaster, URL `/sam-pham/` sai chính tả slug — danh mục đích ngoài cây); **dây chuyền chân ghế WM-SANDING-LINE** (đang ở lưới cạnh, đích ngoài cây).
- Ngoài cây (chờ xác nhận danh mục đích ngoài cây chà nhám): 2 băng tải nạp phôi, dây chuyền chà nhám & phay mộng oval, hệ thống sơn sấy WM-EUV800, máy sơn sấy UV cạnh 14 công đoạn, và nhóm máy khác có đầu chà nhám (chép hình/tubi/phay biên dạng/dán cạnh/tiện CNC WM-1500ARL…).

**Dữ kiện chờ xác nhận khác:**

1. Bản chất cấu hình "mặt dưới" của WM-700RP-B — cần Hải Triều/kỹ thuật xác nhận để bổ sung mô tả chính xác (mục 3, 5).
2. Anomaly dữ kiện trang sản phẩm ở mục 5 cần sửa ở nguồn (ưu tiên các lỗi làm sai khổ/công suất: WM-1300-S6TB, WM-1300RP-B, WM-S8B4, WM-40RP) và xử lý trùng mã khi thi công chuyển lưới.
3. FAQ cầm tay/rung bổ sung cho bo-60, tron-114, sơn lót — làm khi nâng cấp nội dung bo/tròn hoặc chèn tay vào FAQ hiện tại (đồng bộ SchemaNew).
4. Sau thi công CMS: nghiệm thu live từng trang (FAQ == schema, meta, lưới SP khớp lưới đích mục 1, link chéo, TOC anchor, 301 Woodmaster) rồi cập nhật hồ sơ này theo kết quả live.
