# Nghiệm thu panel saw v2 live + kiểm 4 trang chà nhám còn lại — 23/12/2026

- Thời điểm crawl: 23/12/2026 ~16:56 giờ Việt Nam. Chỉ đọc/crawl HTML live, không sửa live, không push GitHub.
- Phương pháp: tải HTML thô từng URL (curl, HTTP 200), bóc vùng nội dung `dDescP`, đối chiếu từng mục với CSV gói (ContentNew/SchemaNew/MetaTitle/MetaDescription/ShortContentNew); FAQ hiển thị so với JSON-LD FAQPage theo từng cặp câu hỏi–trả lời; TOC anchor so với id H2; HEAD kiểm link nội bộ + ảnh trong nội dung; đếm grid sản phẩm đủ phân trang.
- Gói đối chiếu: `dm-may-cua-panel-saw-2026-12-22-v2/` (panel v2) và `chuan-hoa-cha-nham-2026-12-14/` gói 04/05/08/09; URL xác định từ plan v5 + cột "Link danh mục" của từng gói (khớp nhau).

## Kết luận nhanh

1. **Panel saw v2: ĐẠT, đã đăng đúng gói** — chỉ có 3 sai lệch nhỏ, đều là sửa tay/chèn của CMS khi dán (mở rộng danh sách vật liệu trong khối định nghĩa, thêm từ khóa "máy cưa cnc", inline style do CKEditor), không coi là lỗi. Chi tiết mục 1.
2. **Cả 4 trang chà nhám (thùng 6 tấc, thùng 9 tấc, băng, cạnh): CHƯA đăng gói chuẩn hóa 14/12** — live vẫn là bản chuẩn cũ trước đó (FAQ 5 câu, số từ trùng đúng cột trạng thái plan v5). Chi tiết mục 2.
3. **Số gói chà nhám còn tồn thật: 6 gói** (02 chổi-118, 03 thùng 1300mm, 04 thùng 6 tấc, 05 thùng 9 tấc, 08 băng, 09 cạnh) trên tổng 10 gói. Chi tiết mục 3.

---

## 1. Panel saw v2 — https://daiphucvinh.com.vn/san-pham/may-cua-panel-saw-27/

### Bảng đối chiếu gói v2 vs live

| Mục kiểm | Gói v2 | Live 23/12 | Kết quả |
|---|---|---|---|
| HTTP / canonical / robots | URL gói | 200, canonical đúng URL, `index,follow` | Đạt |
| Title (MetaTitle) | "Máy Cưa Panel Saw, Máy Cắt Ván Tự Động CNC 2.550-3.800mm \| Đại Phúc Vinh CNC" | Trùng nguyên văn | Đạt |
| Meta description | 159 ký tự, "…Xem 34 model, bảng so sánh và yếu tố báo giá…" | Trùng nguyên văn, 159 ký tự | Đạt |
| Meta keywords | 4 từ khóa | 5 từ khóa — thêm "máy cưa cnc" ở vị trí 2 | Sai lệch nhỏ (sửa tay) |
| ShortContent | Khối tóm tắt 34 model/23 CNC/15 tối ưu | Có trên live, trùng gói | Đạt |
| H2 | 13 H2 (mở đầu → định nghĩa → nguyên lý → phân loại → so sánh → cách chọn → thông số → báo giá → lỗi → vì sao mua → **ảnh bàn giao** → showroom → FAQ) | 13/13 trùng nguyên văn, đúng thứ tự, id trùng | Đạt |
| H3 | 13 H3 (4 phân loại, 3 tình huống chọn, Bảng 2 chọn nhanh, checklist, hao mòn/bàn giao, 3 lỗi) | 13/13 trùng gói + 5 H3 showroom do token render | Đạt |
| TOC anchor | 12 anchor | 12/12 khớp id H2, 0 anchor gãy | Đạt |
| Khối định nghĩa + phân định (trước TOC) | "…đẩy tấm ván nhân tạo theo chương trình… khác CNC nesting… khác cưa bàn trượt…" | Có đủ, nhưng cụm "tấm ván nhân tạo" được sửa tay thành danh sách vật liệu: "tấm ván MDF, ván dăm (PB/MFC), HDF, Plywood (ván dán), ván ghép thanh, OSB, CDF và tấm Compact/nhựa,… một số dòng máy còn cắt được tấm ván nhôm tổ ong" | Đạt có sửa tay (xem lưu ý dưới) |
| Ma trận so sánh (Bảng 1) | Panel saw / CNC nesting / bàn trượt, gồm hàng "Không phù hợp khi" + "Đánh đổi chính" | Bảng 10 hàng, đủ các hàng loại trừ/đánh đổi | Đạt |
| Bảng 2 chọn nhanh đa điều kiện | Điều kiện → lựa chọn → lý do → loại trừ (4 tình huống) | Có, 5 hàng kể cả tiêu đề, nội dung trùng gói | Đạt |
| Bảng thông số fv-spec | Khổ 2.550–3.800mm, dày 55–120mm… | Có, 7 hàng, trùng gói | Đạt |
| Yếu tố báo giá | Khổ/motor/điều khiển/bàn nâng + H3 "Linh kiện hao mòn và điều kiện bàn giao cần chốt trong báo giá" (lưỡi chính/mồi, mài lưỡi, không bịa chu kỳ; giao–lắp–nghiệm thu) | Đủ nguyên văn, gồm lưu ý lưỡi D450/D400–95mm | Đạt |
| H2 ảnh bàn giao | 3 ảnh thật: CNC Optimize Bình Dương–TP.HCM (`3_2763.jpg`), TECTRA 328F Long An (`3_1927.jpg`), Biên Hòa–Đồng Nai (`3_1457.jpg`); caption model + địa phương, không tên khách | Đủ 3/3 ảnh, caption trùng nguyên văn gói, alt khớp model + địa phương, cả 3 ảnh HTTP 200 | Đạt |
| Ảnh sản phẩm trong bài | 4 ảnh (TECTRA 328F, KINGSAW-330H, HT-2500VP, DoubleSAW-3216) + caption | Đủ 4/4 + 1 ảnh banner đầu bài và 1 ảnh showroom do token render (ngoài gói, CMS chèn) | Đạt |
| Video | YouTube `ZcYBXP2gt3w`, caption trung tính | Đúng 1 iframe, đúng ID, caption trùng gói | Đạt |
| FAQ hiển thị | 8 câu | 8/8 trùng nguyên văn gói (câu hỏi + trả lời) | Đạt |
| FAQ schema | FAQPage 8 câu | JSON-LD FAQPage 8 câu; **hiển thị == schema từng cặp Q/A** và == gói | Đạt |
| CTA sau FAQ | "Chưa rõ xưởng cần panel saw khổ cắt bao nhiêu?… Gọi ngay Hotline" (modal) | Có, trùng nguyên văn gói, nút Hotline mở modal | Đạt |
| Token showroom | `[HE_THONG_SHOWROOM]` 1 lần | Đã render: 5 điểm chính (Hà Nội, TP.HCM, Bình Dương, Đồng Nai, Quy Nhơn) kèm địa chỉ/hotline + 4 link Google Maps + ảnh showroom; không còn token thô | Đạt (đúng thiết kế 5 điểm chính đã xác nhận 15/12) |
| Khối nguồn dữ kiện | "…kiểm chứng ngày 21/12/2026… Bài cập nhật cấu trúc ngày 22/12/2026" | Có, nằm sau khối showroom, trước FAQ — đúng vị trí gói | Đạt |
| Link nội bộ + ảnh trong nội dung | Link đã kiểm 200 khi đóng gói | 13 link (không kể anchor) + 9 ảnh, **22/22 HTTP 200**, gồm 4 link Maps của khối showroom | Đạt |
| Grid sản phẩm | 34 model | **34 SP** (trang 1: 18, trang 2: 16), gồm cả 2 cặp trùng model TECTRA 280 ×2 và PRO-10CA/PRO-10-CA ×2 như brief ghi chờ xác nhận | Đạt (trùng model vẫn chờ anh chốt gộp/301) |
| Inline style trong nội dung | 0 | **25 chỗ**: `p text-align:center` quanh ảnh/caption + `img width/height` px cố định — dấu vết CKEditor khi dán/thêm ảnh, cùng mẫu đã ghi nhận ở nghiệm thu 15/12 | Sai lệch nhỏ (CMS chèn) |
| Cụm ngành "chế biến gỗ" | 5 lần | 5 lần trong nội dung (2 lần dạng "máy chế biến gỗ") | Đạt |
| Số từ nội dung | 4.365 từ (gói, chưa tính token render) | ~4.374 từ phần bài + khối showroom render; chênh do sửa tay danh sách vật liệu | Đạt |

### Sai lệch ghi nhận (không coi lỗi)

1. **Sửa tay khối định nghĩa**: danh sách vật liệu mở rộng thêm MDF/PB-MFC/HDF/Plywood/ván ghép thanh/OSB/CDF/Compact-nhựa/nhôm tổ ong. Nội dung vẫn đúng hướng định nghĩa + phân định. Một lưu ý nhỏ: câu live hơi gãy nhịp ("…tấm Compact/nhựa,… một số dòng máy còn cắt được tấm ván nhôm tổ ong theo chương trình") — nếu anh muốn, sửa dấu câu cho mượt; không ảnh hưởng cấu trúc.
2. **Meta keywords** thêm "máy cưa cnc".
3. **Inline style 25 chỗ** do CKEditor (căn giữa caption + kích thước ảnh px). Ảnh bàn giao bị đặt width 1000–1040px cố định trong HTML — hiển thị thực tế còn phụ thuộc CSS responsive của site; nên xem nhanh trên mobile khi tiện, chưa kết luận lỗi từ HTML thô.

Ngoài 3 điểm trên, toàn văn live khớp gói v2 (diff theo từ chỉ ra đúng đoạn vật liệu sửa tay; phần còn lại là khối showroom render + footer site).

**Kết luận panel v2: ĐẠT.** Gói v2 đã đăng trọn vẹn: cấu trúc A–K đã áp (định nghĩa/phân định, ma trận + Bảng 2, báo giá + hao mòn/bàn giao, ảnh bàn giao 3 vùng, nguồn dữ kiện) đều có mặt đúng gói; FAQ hiển thị == schema 8/8; grid 34 khớp meta/bài. Điểm chờ cũ trong brief vẫn mở: trùng model TECTRA 280 ×2, PRO-10CA ×2.

---

## 2. Bốn trang chà nhám — trạng thái live so gói chuẩn hóa 14/12

Cả 4 trang đều HTTP 200, canonical đúng, FAQ hiển thị == schema của chính bản live (5/5) — tức bản cũ tự nhất quán, chỉ là **chưa phải gói 14/12** (gói đều FAQ 8). Số từ live trùng đúng cột "Trạng thái live" trong plan v5 (bản chuẩn cũ), là bằng chứng chưa dán gói mới.

### Bảng đối chiếu tổng

| Mục | 04 Thùng 6 tấc | 05 Thùng 9 tấc | 08 Băng | 09 Cạnh |
|---|---|---|---|---|
| URL | `/san-pham/may-cha-nham-thung-6-tac-57/` | `/san-pham/may-cha-nham-thung-9-tac-58/` | `/san-pham/may-cha-nham-bang/` | `/san-pham/may-cha-nham-canh-62/` |
| Title live vs gói | Trùng gói | Khác: live "(900mm)" vs gói "(910–1.000mm)" | Khác: live "…Chà Mịn Bề Mặt Dài, Khung Cửa & Mặt Bàn" vs gói "…Băng Nằm, Băng Đứng, Piano, 2 Mặt" | Khác: live "…Chà Mịn Cạnh Thẳng & Cạnh Cong Ván, Cánh Cửa" vs gói "…Cạnh Cong, Hộc Kéo, Profile CNC" |
| Meta description | Khác: live "khổ làm việc 610mm, 2 trục" (155 ký tự) vs gói "610–630mm, 2–3 trục và bản hai mặt" (151) | Khác: live "khổ 910 mm, 2 trục" (156) vs gói "910–1.000mm… bảng thông số 10 model" (157) | Khác: live "bàn dài 2500mm…" (154) vs gói "…Xem 13 model" (153) | Khác: live "…băng đứng, băng nằm, tự động cấp phôi" (154) vs gói "…Xem 25 model" (151) |
| H2 live vs gói | 13 vs 13, trùng nguyên văn (chỉ id 2 anchor bị cắt ngắn ở live, TOC vẫn khớp id live, 0 gãy) | 13 vs 13, khác H2 mở đầu (900mm vs 910–1.000mm), còn lại trùng | 13 vs 11, khác gần toàn bộ (live outline cũ: nguyên lý/phân loại/ứng dụng/so sánh thùng/vị trí…; gói: phân nhóm + bảng 13 model + so sánh cầm tay) | 13 vs 12, khác gần toàn bộ (gói có bảng 25 model, khối cạnh cong, mục cầm tay/rung) |
| H3 đặc trưng gói | Thiếu "Máy chà nhám thùng 6 tấc hai mặt và dòng Woodmaster 630mm" | Thiếu "Mười model chính thức trong danh mục theo nhóm khổ" | Thiếu 9 H3 phân nhóm/checklist/lỗi của gói | Thiếu 8 H3 phân nhóm/checklist/lỗi của gói |
| FAQ hiển thị / schema | 5/5, == nhau, ≠ gói 8 (thiếu 3 câu: hai mặt, kích thước băng, bảo hành) | 5/5, == nhau, ≠ gói 8 | 5/5, == nhau, ≠ gói 8 (thiếu cầm tay, 2 mặt trên dưới…) | 5/5, == nhau, ≠ gói 8 (thiếu cầm tay/rung…) |
| Video | Có, đúng ID gói `E2EYH6QO-U0` | Có, đúng ID gói `PDfDRy4sr7E` | **Không có video** (gói có `NuVwE5mRPgE`) | Có nhưng khác ID: live `tJCPZvfKbtw` vs gói `wl8A3Hl_VnA` |
| Cụm "chế biến gỗ" | Live 2 vs gói 6 | Live 2 vs gói 6 | Live 2 vs gói 5 | Live 2 vs gói 5 |
| Số từ nội dung live | 3.232 (gói ~3.969) | 3.247 (gói ~4.603) | 3.156 (gói ~2.672 — gói ngắn hơn nhưng đúng lưới đích) | 3.125 (gói ~3.016) |
| Grid live vs lưới đích gói | **10/10 đủ** (gồm WM-400VRR chờ xác nhận vẫn trên lưới) | **8/10** — thiếu WM-1000RP và WM-1000RP-B (2 máy 1000mm hiện đang nằm ở grid sơn lót) | **11/13** — thiếu 2 máy 2 mặt trên dưới (11719/11720) chưa đưa vào lưới; grid còn 1 máy tên "chà nhám cạnh đứng 2 bàn" mã WM-48H trùng mã băng đứng | **25/25 đủ** (18 + 7 trang 2) |
| Link/ảnh nội dung | 10 link + 3 ảnh, 13/13 HTTP 200 | 11 link + 4 ảnh, 15/15 HTTP 200 | 10 link + 4 ảnh, 14/14 HTTP 200 | 10 link + 4 ảnh, 14/14 HTTP 200 |
| Token showroom | Đã render 5 điểm, không còn token thô | Như thùng 6 tấc | Như thùng 6 tấc | Như thùng 6 tấc |
| Inline style nội dung | 1 | 1 | 1 | 1 |
| **Kết luận** | **Chưa đăng gói 04** (bản cũ gần gói nhất: H2/title đã trùng, nhưng meta/FAQ/H3/cụm ngành chưa) | **Chưa đăng gói 05** + lưới thiếu 2 SP | **Chưa đăng gói 08** + lưới thiếu 2 SP + chưa có video gói | **Chưa đăng gói 09** (lưới đã đủ 25, chỉ thiếu dán nội dung) |

### Nhận xét từng trang

- **Thùng 6 tấc (gói 04):** live là bản chuẩn cũ nhưng đã trùng title + 13 H2 với gói, grid đủ 10/10 đích. Việc còn lại khi đăng gói: dán ContentNew/SchemaNew/meta mới (FAQ 5→8, thêm H3 hai mặt/Woodmaster 630mm, cụm ngành 2→6) và chốt WM-400VRR (vẫn trên lưới, gói không đưa vào bảng). Lưu ý 2 anchor id live bị cắt cụt ("…may-cha-nham-thung", "…day-chuyen-san-xua") so id gói — TOC live khớp id live nên không gãy, nhưng khi dán gói mới cần giữ id đầy đủ của gói.
- **Thùng 9 tấc (gói 05):** live còn khung khổ 900/910mm cũ, chưa phản ánh chốt quy ước 1000 → 9 tấc trong title/meta/bảng 10 model. Grid 8/10: 4 Sherng Yuan 910mm + WM-40RP/WM-40RP-TB/WM-1000RK/WM-1000RRK đã có; WM-1000RP + WM-1000RP-B chưa chuyển về (đang ở grid sơn lót). Đăng gói cần đi kèm chuyển 2 SP này, nếu không bài nói 10 model mà lưới hiện 8.
- **Băng (gói 08):** live outline cũ hoàn toàn, chưa có bảng 13 model lưới đích, chưa có video của gói, FAQ chưa có câu cầm tay/2 mặt. Grid 11/13: thiếu 2 máy 2 mặt trên dưới cơ cấu băng (11719/11720 — mục "đưa lại vào lưới" trong CSV chuyển). Đây là trang lệch gói nhiều nhất trong 4 trang.
- **Cạnh (gói 09):** grid đã đủ 25/25 đích, nhưng nội dung live vẫn outline cũ, chưa có bảng 25 model/khối cạnh cong/mục cầm tay-rung, video khác gói. Chỉ cần dán gói là khớp lưới, không phải chuyển SP.

---

## 3. Số gói chà nhám còn tồn thật: 6/10

Đối chiếu đủ 10 gói chuẩn hóa 14/12 (01–10). Ngoài 4 trang trên, em crawl kiểm chứng thêm 3 trang bối cảnh trong cùng lượt (chỉ đọc) để chốt số, cộng hồ sơ nghiệm thu 15/12 cho 01/07/10:

| Gói | Trang | Trạng thái 23/12 | Bằng chứng |
|---|---|---|---|
| 01 Chổi thùng | `may-cha-nham-choi-thung` | Đã đăng | Nghiệm thu live 15/12 đạt có lưu ý |
| 02 Chổi-118 | `may-cha-nham-choi-118` | **Tồn** | Crawl 23/12: FAQ 5/5 bản khác, H2 13 vs gói 11, title ≠ gói |
| 03 Thùng 1300mm | `may-cha-nham-thung-1300mm-59` | **Tồn** | Crawl 23/12: FAQ 5/5 bản khác, H2 15 vs gói 16, title ≠ gói |
| 04 Thùng 6 tấc | `may-cha-nham-thung-6-tac-57` | **Tồn** | Mục 2 |
| 05 Thùng 9 tấc | `may-cha-nham-thung-9-tac-58` | **Tồn** | Mục 2 (lưới 8/10) |
| 06 Sơn lót | `may-cha-nham-son-trung-quoc-va-dai-loan` | Đã đăng | Crawl 23/12: FAQ 8/8 == gói, H2 13/13 trùng gói (title sửa tay) |
| 07 Hệ thống/danh mục chính | `he-thong-may-cha-nham-11` | Đã đăng | Nghiệm thu live 15/12 đạt có lưu ý |
| 08 Băng | `may-cha-nham-bang` | **Tồn** | Mục 2 (lưới 11/13) |
| 09 Cạnh | `may-cha-nham-canh-62` | **Tồn** | Mục 2 (lưới đủ 25) |
| 10 Thùng 7 tấc | `may-cha-nham-thung-7-tac` | Đã đăng | Nghiệm thu live 15/12 đạt có lưu ý |

**Chốt: còn tồn 6 gói — 02, 03, 04, 05, 08, 09.** Đã đăng 4 gói: 01, 06, 07, 10. (Con số "7 gói còn lại" trong ghi chép trước ứng với thời điểm sơn lót chưa đăng; sơn lót đã đăng nên nay là 6.)

Thứ tự đăng gợi ý theo mức sẵn sàng của lưới (không phải quyết định thay anh): cạnh 09 và thùng 6 tấc 04 dán nội dung là khớp ngay (lưới đủ); thùng 9 tấc 05 cần chuyển thêm WM-1000RP/WM-1000RP-B; băng 08 cần đưa 2 máy 2 mặt trên dưới vào lưới; 02/03 đi kèm chuyển lưới thu hẹp/gộp Woodmaster theo CSV chuyển như brief tổng đã ghi.

## Giới hạn kiểm chứng

- Crawl HTML thô phía máy chủ: chưa kiểm hiển thị trực quan (responsive ảnh width px cố định, accordion FAQ bấm mở, modal hotline) bằng trình duyệt thật.
- Grid đếm theo thẻ sản phẩm trong HTML đủ phân trang tại thời điểm crawl; không đối chiếu trạng thái gán danh mục trong CMS.
- 01/07/10 lấy theo nghiệm thu 15/12, không crawl lại trong lượt này; 02/03/06 chỉ kiểm nhanh FAQ/H2/title để chốt số tồn, không nghiệm thu sâu.
