# Brief gói 03 — Máy chà nhám thùng 1300mm (may-cha-nham-thung-1300mm-59)

Ngày lập: 14/12/2026 (chuẩn hóa cây danh mục chà nhám đã duyệt); **cập nhật 15/12/2026 theo chốt khổ của Hải Triều** (700→7 tấc, 1000→9 tấc; WM-1000-S4R/WM-1300-S4R vào chổi thùng; giữ slug may-cha-nham-choi-thung; giữ TOC anchor). **Không sửa live, không sửa plan v5, không push GitHub** — gói chờ Hải Triều duyệt và thi công CMS.

## Phạm vi và nền đã dùng (live thắng)
- Nền nội dung: dòng `may-cha-nham-thung-1300mm-59` trong plan v5 (live khớp bản chuẩn 04/12/2026, 3.971 từ) — giữ và bổ sung, không viết lại từ số 0. Hai H2 legacy "II. Cấu tạo…" và "Lưu ý an toàn…" của bài gốc được giữ nguyên (bảng phân loại khổ 700/1000/1300mm trong mục legacy là phân loại chung của họ máy, không phải khối giải thích quy ước cũ).
- Lưới đích: crawl live 14/12/2026 23:53 + `danh-sach-chuyen-danh-muc-cha-nham.csv`, tính lại sau chốt 15/12/2026 — **32 SP** (lưới đích cũ trừ 5 máy thùng thường khổ 1000 chuyển sang danh mục 9 tấc: WM-1000RP, WM-40RP-TB, WM-40RP, WM-1000RK, WM-1000RP-B). Veneer/trục bào khổ 700mm (WM-700RRV, WM-700NRP) và 1000mm (WM-1000RRV, WM-1000NRP) vẫn ở danh mục này theo lưới hiện tại vì là nhóm chuyên dụng.
- Thông số: bảng fv-spec tính lại trên **32 SP đích** (đối chiếu trang sản phẩm thật 15/12/2026; chỉ hạng mục phủ ≥50% SP — giữ 8 hạng mục). Mọi cực trị của bảng cũ đều thuộc model còn ở lại nên dải không đổi, trừ ghi chú khổ và băng nhám: khổ 700/1.000 chỉ còn ở veneer/trục bào chuyên dụng; băng nhám bổ sung khổ 1.930 × 2.200mm của WM-1900RP (bảng cũ ghi thiếu) và băng dài nhất 1.330 × 2.620mm của WM-1300RR-H. Cực trị truy vết: tổng công suất 15,24kW (WM-700RRV) – 141,5kW, motor trục 75kW, motor đưa phôi 11kW, phôi ngắn nhất tối đa 750mm (đều WM-1300RR-H); phôi ngắn nhất tối thiểu 310mm (WM-1000RRV); tốc độ 0–36m/phút (WM-52NRP 0–18, WM-1900RP 5–36); chiều dày 3–160mm (WM-700NRP/WM-1000NRP/WM-1300NRP). Không bịa thông số/giá/volume.
- Chuẩn: CHUAN-TRINH-BAY.md + skill ckeditor_safe_category_publishing; **có TOC anchor fv-toc** (15 anchor khớp 15 H2 mục chính, trừ H2 tiêu đề đầu; id slug bỏ dấu), 0 inline style, HTML ngữ nghĩa trong `<div class="dDescP">`, H2 đầu là tiêu đề bài, token `[HE_THONG_SHOWROOM]` giữ nguyên dạng token, CTA Fancybox hotline giữa bài + cuối FAQ.
- Khối trả lời trực tiếp 40–60 từ chèn đầu mỗi H2 nội dung (trừ H2 tiêu đề, showroom, FAQ).
- FAQ hiển thị **8** == SchemaNew **8** (khớp nguyên văn, schema sinh từ FAQ hiển thị); MetaDescription **155 ký tự** (32 model); ContentNew **5267 từ** (gồm text TOC). CSV 18 cột, 1 dòng, UTF-8 không BOM; preview đồng bộ CSV.
- Ảnh mới (veneer WM-1300RRV, piano WM-1300P4, trục bào WM-52NRP, hai mặt WM-52RP-TB): URL nét cao đổi `-` cuối trước id thành `_`, HTTP 200, đã nhìn duyệt là ảnh máy thật, bọc link SP + chú thích. Video nền plan v5 giữ nguyên (iframe cổ điển 560×315).

## Thay đổi chính
1. Từ khóa chính chuẩn hóa: **"máy chà nhám thùng 1300mm"** (thay dạng "thông tin tổng hợp về… | mới" của plan v5).
2. Thêm H2 riêng **"Veneer, Piano, Trục Bào Và Chà Hai Mặt Trong Danh Mục 1300mm"** (4 H3 + ảnh + model thật).
3. Bảng thông số tính lại trên lưới đích 32 SP sau chốt 15/12/2026 (nền cũ: 11 SP; bản 14/12 tính trên lưới đích cũ) — ghi rõ trong bảng/intro.
4. Link nội bộ tới danh mục Woodmaster trong bài được thay bằng câu dẫn về model Woodmaster ngay trong danh mục này (danh mục thương hiệu sẽ gộp); thêm link chéo tới danh mục 9 tấc cho máy thùng thường khổ 1.000mm. Khổ 700mm chỉ nhắc thuộc nhóm 7 tấc, **không link** tới URL 7 tấc vì danh mục chưa chốt tạo.
5. FAQ 5 → 8 câu (thêm veneer, trục bào, và câu khổ thực tế viết lại theo chốt mới: vì sao veneer/trục bào 700/1.000mm vẫn ở 1300mm trong khi máy thùng thường phân loại theo khổ).
6. Bổ sung fv-toc anchor khớp từng H2 mục chính (15 anchor) theo chốt giữ TOC 15/12/2026.

## Quy ước khổ đã chốt 15/12/2026 (Hải Triều)
- Máy chà nhám thùng thường: khổ **700 → 7 tấc**, khổ **1000 → 9 tấc**. Năm máy thường khổ 1000 (WM-1000RP, WM-40RP-TB, WM-40RP, WM-1000RK, WM-1000RP-B) chuyển sang 9 tấc, không còn trong gói này (kể cả WM-40RP-TB hai mặt đã gỡ khỏi nhóm hai mặt trong nội dung).
- **Veneer/piano/trục bào chuyên dụng vẫn tập trung tại thung-1300mm-59 theo lưới hiện tại**, kể cả veneer/trục bào khổ 700mm và 1.000mm — nội dung diễn đạt rõ đây là nhóm chuyên dụng, không mâu thuẫn quy ước khổ của máy thường.
- Danh mục 7 tấc: nếu số lượng máy khổ 700 đủ dày thì tạo mới — **đang chờ chốt danh mục** (coordinator kiểm chứng số lượng riêng); gói này không link tới URL 7 tấc chưa tồn tại.

## Đề xuất 301 danh mục Woodmaster (dùng chung cụm thùng — Hải Triều thực hiện trong CMS)
- **301:** `https://daiphucvinh.com.vn/san-pham/may-cha-nham-thung-woodmaster/` → `https://daiphucvinh.com.vn/san-pham/may-cha-nham-thung-1300mm-59/`
- Lý do chọn đích 1300mm: phần lớn SP Woodmaster chuyển về nằm ở danh mục này (khổ 1.300 + veneer/trục bào/2 mặt), ý định tìm kiếm của URL cũ là máy thùng Woodmaster khổ lớn/gỗ tự nhiên; chuyển về danh mục chính generic sẽ loãng ý định, chuyển về 6/9 tấc chỉ đúng thiểu số SP. 3 máy sơn Woodmaster đã về danh mục sơn lót, 2 máy 630mm về 6 tấc, 5 máy thường khổ 1.000mm về 9 tấc theo chốt 15/12/2026 — người dùng theo 301 vẫn thấy phần lớn dòng máy tại đích, và nội dung đích có khối veneer/trục bào/2 mặt.
- Điều kiện: chỉ bật 301 **sau khi** đã chuyển xong SP trong CMS và đăng nội dung mới các danh mục đích; kiểm tra URL cũ trả 301 một bước, không chuỗi redirect.
- **Link nội bộ trỏ về Woodmaster:** rà soát toàn site (nội dung danh mục, bài viết, trang SP, menu/footer nếu có) thay link `/san-pham/may-cha-nham-thung-woodmaster/` bằng link danh mục đích theo khổ của ngữ cảnh (1300mm/9 tấc cho khổ 1.000mm thường/6 tấc/sơn lót), không để link nội bộ phụ thuộc 301. Trong các gói thùng: gói 03 đã gỡ link đó; gói 04/05/06 nền plan v5 không có link danh mục Woodmaster.

## Điểm chờ xác nhận / bất thường dữ kiện
- Danh mục 7 tấc chờ chốt tạo mới (số lượng máy khổ 700 do coordinator kiểm chứng riêng) — chưa có URL để link.
- Độ phủ hạng mục "chiều dài phôi ngắn nhất" là biên nhất của bảng: 15/32 SP xác minh trực tiếp + WM-1300RP công bố "Chiều dài làm việc ngắn nhất 530mm" trên trang SP (coordinator kiểm chứng lại 15/12/2026) = **16/32 = 50%**, đạt ngưỡng giữ hạng mục; giá trị 530mm nằm trong dải 310–750mm đã in.
- WM-1300RP-B: trang SP ghi chiều rộng làm việc 1000mm và băng nhám 1030×2000 (giống hệt bản 1000RP-B) trong khi tên/model là 1300mm — giá trị này không dùng để kết luận dải bảng (dải vẫn đúng nhờ các model khác); cần sửa dữ kiện trang SP.
- Trang "máy chà nhám thùng tại Hà Nội" (không model/khổ, chờ xác nhận trong CSV chuyển) **không** đưa vào bảng/nội dung gói này.
- SP-2130 trùng model ở danh mục sơn lót và SY-1300RP trùng 2 trang trong danh mục này: giữ nguyên theo lưới live, ghi nhận để xử lý dữ liệu sau.

## File gói
- `dm-may-cha-nham-thung-1300mm-59.csv` (1 dòng, 18 cột đúng format plan v5, UTF-8 không BOM)
- `dm-may-cha-nham-thung-1300mm-59-preview.html`
- `brief.md` (file này)

- Cập nhật 15/12/2026 (gói 10): bổ sung link chéo danh mục máy chà nhám thùng 7 tấc mới (`/san-pham/may-cha-nham-thung-7-tac/`) vào chỗ liệt kê/phân loại khổ liên quan; CSV + preview đã đồng bộ, FAQ/meta/TOC giữ nguyên chuẩn.

## Đợt bổ sung phủ từ khóa ngành "chế biến gỗ" — 15/12/2026 (nhận xét Hải Triều)
- Đếm trên text hiển thị ContentNew (gồm TOC): **trước 3 lần / 5.281 từ → sau 8 lần / 5.374 từ** (mục tiêu 7–8). Chỉ sửa câu trong gói 03 (CSV + preview + brief này); không sửa live/plan/GitHub/gói khác, không thêm anchor `#` mới.
- 5 vị trí bổ sung, mỗi vị trí một biến thể khác nhau, theo góc riêng thùng 1300mm (bề mặt rộng, ván công nghiệp/MDF, veneer/piano/trục bào, nhà máy/xưởng nội thất quy mô lớn):
  1. Mục "Là Gì Và Khi Nào Cần Đến Khổ Lớn?" (đoạn thân): "Với **nhà máy chế biến gỗ** làm hàng tấm lớn, điểm giá trị nhất của khổ này là chà trọn chiều rộng tấm…" + "đồ gỗ nội thất cao cấp", "sẵn sàng cho cắt chia hoặc sơn phủ".
  2. Mục "Veneer, Piano, Trục Bào Và Chà Hai Mặt" (đoạn dẫn): "Đây là nhóm **máy chế biến gỗ** chuyên dụng cho bề mặt rộng và yêu cầu hoàn thiện cao, từ lớp veneer mỏng, mặt piano đến phôi gỗ tự nhiên còn lệch dày."
  3. Mục "Ứng Dụng Thực Tế": "**Xưởng chế biến gỗ** dùng ván công nghiệp quy mô lớn dùng máy để chà tấm MDF, plywood nguyên khổ trước khi cắt nesting, giúp bề mặt hoàn thiện trước sơn đồng nhất…"
  4. FAQ câu 1 (khi nào đầu tư 1300mm thay vì 900mm): "…trong đơn hàng của **xưởng chế biến gỗ** - điển hình là sản xuất ván ghép nguyên tấm hoặc đồ gỗ nội thất khổ lớn…" — đã đồng bộ nguyên văn sang SchemaNew.
  5. Kết/CTA cuối FAQ: "…tư vấn cấu hình phù hợp với **dây chuyền chế biến gỗ** của anh/chị, từ ván ghép, ván công nghiệp đến veneer và piano."
- Chạm ngữ nghĩa không thêm cụm: mục "Vị Trí … Trong Dây Chuyền Sản Xuất" bổ sung "để bề mặt phôi gỗ phẳng đều trước sơn".
- 3 lần sẵn có giữ nguyên: mở đầu "hệ thống máy chế biến gỗ" (link duy nhất, xem dưới), mục legacy "Hệ thống máy chế biến gỗ Đại Phúc Vinh…", mục Vì Sao Mua "ngành máy chế biến gỗ từ năm 2008".
- Link: đã có sẵn đúng 1 link anchor "máy chế biến gỗ" → `/san-pham/` ở đoạn mở đầu theo mẫu sẵn có; đợt này **không thêm link thứ hai**, 5 lần bổ sung đều là text thường.
- Kiểm chứng script sau sửa: FAQ hiển thị 8 == SchemaNew 8 (câu hỏi + câu trả lời khớp nguyên văn), MetaDescription 155 ký tự (không đổi), TOC 15 anchor khớp đúng thứ tự 15 H2 có id (H2 tiêu đề đầu không id), không trùng/gãy anchor, 0 inline style, khối trả lời đầu mỗi H2 nội dung 50–59 từ (không đổi), 4 bảng (gồm bảng thông số SP) nguyên vẹn theo hash so với trước sửa, CSV 18 cột/1 dòng UTF-8 không BOM (round-trip ghi lại giống hệt định dạng cũ), preview chứa nguyên văn ContentNew mới đúng 1 lần, token `[HE_THONG_SHOWROOM]` giữ nguyên.
