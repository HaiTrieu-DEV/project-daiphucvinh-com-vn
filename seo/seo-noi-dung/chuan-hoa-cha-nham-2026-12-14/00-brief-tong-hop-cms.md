# Brief tổng hợp CMS — Chuẩn hóa danh mục MÁY CHÀ NHÁM (cây duyệt 14/12 + 4 điểm chốt 15/12/2026)

Ngày lập: 15/12/2026. Nền: cây danh mục mục 4 báo cáo phân tích 14/12 đã được Hải Triều duyệt 14/12 23:52, kèm 6 dữ kiện xác nhận (tạo danh mục chổi thùng; gộp Woodmaster; đổi tên sơn lót; 2 máy 2 mặt trên dưới là băng; bắn cát WM-16PC2 + cạo cước 5 trục vào họ chổi; không có hàng cầm tay/rung; chổi 4 mặt không bo góc, có máy 4 trục vát cạnh).

**4 điểm Hải Triều chốt 15/12/2026 (đã thi công lại vào 9 gói + CSV chuyển):** (1) quy ước khổ **700 → 7 tấc, 1000 → 9 tấc** — nếu chưa có danh mục 7 tấc mà số SP khổ 700 đủ dày thì bổ sung danh mục 7 tấc mới; (2) WM-1000-S4R/WM-1300-S4R vào danh mục chổi thùng mới (19 → 21 SP); (3) giữ slug `may-cha-nham-choi-thung`; (4) **giữ TOC anchor link** — cả 9 gói đã bổ sung lại fv-toc anchor khớp H2.

**Kết quả kiểm chứng khổ 700 toàn cây (15/12, trang SP thật):** 9 SP khổ làm việc 700mm thật — thùng thường 3 (WM-700RP, WM-700RRP, WM-700RP-B), veneer/trục bào 2 (ở thung-1300mm-59), sơn lót 3, chổi thùng 1. Chưa có danh mục thùng 7 tấc trên live (sitemap + probe URL) lẫn plan v5. Chỉ 3 SP thùng thường sẽ vào danh mục 7 tấc nếu tạo — mỏng nhất cây (so 6 tấc 10, 9 tấc 9 chính thức, bo 5) — nên **chưa tạo gói/danh mục 7 tấc trong đợt này**, trình Hải Triều quyết ngưỡng "đủ dày" (điểm chờ 1). Tạm thời 3 máy 700 chuyển vào lưới danh mục chính, đánh dấu chờ chốt 7 tấc trong CSV chuyển.

Lưới sản phẩm chốt từ crawl live 14/12/2026 23:53–23:58 (12/12 danh mục, đủ phân trang) — chi tiết `ghi-chu-crawl-live.md` (ghi chú lịch sử; quy ước khổ trong file đó đã bị thay bởi chốt 15/12 ở trên). Danh sách thao tác từng sản phẩm: `danh-sach-chuyen-danh-muc-cha-nham.csv` (208 dòng: giữ 118, chuyển 34, thêm vào danh mục mới 21, đưa lại vào lưới 12, chờ xác nhận 23).

## Checklist thực hiện trong CMS (theo thứ tự)

### Bước 1 — Tạo danh mục mới
- [ ] Tạo danh mục **Máy chà nhám chổi thùng**, slug `may-cha-nham-choi-thung`, thuộc nhóm cha Máy chà nhám (cùng cấp may-cha-nham-choi-118).
- [ ] Gán 21 sản phẩm "thêm vào danh mục mới" trong CSV chuyển vào danh mục này (gỡ khỏi danh mục con cũ nếu CMS chỉ cho 1 danh mục con/SP; danh mục chính tự gộp lưới con).
- [ ] Đăng nội dung gói `01-may-cha-nham-choi-thung/` (ContentNew + SchemaNew + meta theo CSV gói).

### Bước 2 — Chuyển sản phẩm theo CSV
- [ ] Lọc CSV chuyển theo Hành động = "chuyển" (34 SP): chuyển từng SP sang Danh mục đích. Các luồng lớn: Woodmaster → thùng theo khổ (5 máy 1000mm → 9 tấc; 3 máy 700mm tạm → danh mục chính chờ chốt 7 tấc)/sơn lót; chổi thùng/drum ra khỏi choi-118; 4 máy băng ra khỏi canh-62 về may-cha-nham-bang; máy bo ra khỏi tron-114 về bo-60.
- [ ] Hành động = "đưa lại vào lưới" (12 SP): gán vào Danh mục đích (gồm 2 máy 2 mặt trên dưới 11719/11720 → may-cha-nham-bang; cạo cước 5 trục → choi-118).
- [ ] Hành động = "chờ xác nhận" (23 SP): **chưa chuyển** cho tới khi chốt mục "Điểm chờ xác nhận" dưới đây.
- [ ] Kiểm tra lưới đích sau chuyển khớp số đích: thung-1300mm-59: 32 · canh-62: 25 · choi-118: 23 · choi-thung: 21 · sơn lót: 19 · bang: 13 · tron-114: 11 · thung-6-tac-57: 10 (gồm 1 chờ WM-400VRR) · thung-9-tac-58: 9 chính thức (+1 chờ WM-1000RRK đang nằm sẵn ở lưới) · bo-60: 5 · he-thong-may-cha-nham-11: 3 máy 700 tạm (+1 chờ trang Hà Nội) · chuot-go-83: 16 (giữ nguyên).

### Bước 3 — Đổi tên hiển thị sơn lót
- [ ] Đổi tên hiển thị `may-cha-nham-son-trung-quoc-va-dai-loan` thành **"Máy chà nhám sơn lót"** (giữ nguyên URL/slug).
- [ ] Đăng nội dung gói `06-may-cha-nham-son-lot/` (đã đồng bộ H2/MetaTitle/MetaDescription/ShortContent/FAQ theo tên mới).

### Bước 4 — Gộp Woodmaster + 301
- [ ] Sau khi chuyển hết SP khỏi `may-cha-nham-thung-woodmaster` và đăng nội dung các gói thùng: đặt **301** `/san-pham/may-cha-nham-thung-woodmaster/` → `/san-pham/may-cha-nham-thung-1300mm-59/` (đề xuất + lý do: brief gói 03).
- [ ] Rà soát link nội bộ toàn site trỏ về URL Woodmaster, thay bằng link danh mục đích theo ngữ cảnh khổ máy — không phụ thuộc 301.
- [ ] Ẩn/xóa danh mục Woodmaster khỏi menu sau khi 301 hoạt động.

### Bước 5 — Đăng nội dung các gói còn lại
Thứ tự gợi ý (trang đích trước, trang họ sau để link chéo không 404):
- [ ] `02-may-cha-nham-choi-118/` — bản thu hẹp (gỡ chổi thùng/drum, đúng dữ kiện 4 mặt không bo góc).
- [ ] `03-may-cha-nham-thung-1300mm-59/` · `04-may-cha-nham-thung-6-tac-57/` · `05-may-cha-nham-thung-9-tac-58/`
- [ ] `08-may-cha-nham-bang/` (gồm 2 máy 2 mặt trên dưới cơ cấu băng) · `09-may-cha-nham-canh-62/`
- [ ] `07-he-thong-may-cha-nham-11/` — trang họ generic "máy chà nhám" đăng cuối, sau khi danh mục chổi thùng + tên sơn lót đã live (bài link xuống cây mới).
- Mỗi gói: dán ContentNew + SchemaNew + MetaTitle/MetaKeyword/MetaDescription/ShortContentNew từ CSV gói; kiểm tra token `[HE_THONG_SHOWROOM]` được CMS thay đúng và **TOC fv-toc anchor nhảy đúng từng H2** (chốt 15/12: giữ anchor); xem preview HTML kèm gói để đối chiếu bố cục.

### Bước 6 — Sau đăng
- [ ] Báo HAKU nghiệm thu live từng trang (FAQ hiển thị == schema, meta, lưới SP, link chéo, TOC anchor khớp H2, 301 Woodmaster).
- [ ] Gửi IndexNow/sitemap cập nhật theo quy trình thường lệ.

## Nội dung cầm tay/rung (dữ kiện 5 — không có hàng)
Đã phủ trung thực (giải thích khác biệt + dẫn về máy công nghiệp, không bịa sản phẩm): danh mục chính (mục riêng + bảng so sánh + 2 FAQ), canh-62 (mục riêng + 2 FAQ), bang (1 FAQ + bảng so sánh), choi-118 (1 FAQ).
Đề xuất bổ sung 1 FAQ cầm tay/rung cho **bo-60, tron-114, sơn lót** (câu hỏi nguyên văn trong brief gói 07) — ba danh mục này chưa có gói nội dung đợt này; làm khi nâng cấp nội dung bo/tròn hoặc chèn tay vào FAQ hiện tại (nhớ đồng bộ SchemaNew). Thùng theo khổ/chổi thùng/chuốt gỗ: không cần.

## Việc còn lại ngoài 9 gói
- Nội dung bo-60 (nhận máy bo từ tron-114, đích 5 SP) và tron-114 (đích 11 SP) chưa viết lại đợt này — bảng thông số/nội dung hiện tại còn phản ánh lưới cũ; đề xuất gói bổ sung sau khi chuyển lưới.
- 19 SP "ngoài cây chà nhám" trong CSV chuyển (máy chính họ khác/dây chuyền/phụ trợ): giữ ở danh mục máy chính của chúng, không thuộc đợt chuẩn hóa này.

## Điểm chờ Hải Triều xác nhận
1. **Tạo danh mục thùng 7 tấc hay không** — điểm chờ chính của đợt này. Bằng chứng: toàn cây có 9 SP khổ 700 thật nhưng chỉ **3 SP thùng thường** (WM-700RP 2 trục tải nặng, WM-700RRP 3 trục, WM-700RP-B mặt dưới) sẽ vào `may-cha-nham-thung-7-tac` nếu tạo; veneer/trục bào 700 (2) ở 1300mm, sơn lót 700 (3) ở họ sơn, chổi thùng 700 (1) ở chổi thùng. Chưa có danh mục 7 tấc live/plan. 3 SP là mỏng nhất cây (6 tấc 10, 9 tấc 9 chính thức, bo 5) nên chưa tạo gói 7 tấc; 3 máy tạm ở lưới danh mục chính. Nếu anh chốt tạo: thêm bước tạo danh mục slug `may-cha-nham-thung-7-tac` + chuyển 3 SP + viết gói nội dung cùng chuẩn 9 gói + sửa link nhóm 7 tấc trong gói 03/04/05/07. Nếu không tạo: giữ 3 máy ở danh mục chính như CSV hiện tại.
2. **WM-1000RRK**: tên 9 tấc, trang SP công bố khổ tối đa 1000mm — theo quy ước mới 1000→9 tấc thì đích đã rõ và máy đang nằm sẵn ở lưới 9 tấc, nhưng gói 05 chưa đưa vào bảng chính thức 9 SP; chốt có bổ sung thành SP thứ 10 (tính lại bảng gói 05) hay giữ chờ.
3. SP chờ xác nhận khác: WM-400VRR phôi ngắn, con tiện WM-1200S, trang thùng tại Hà Nội, máy lau ván WM-1300STC, dây chuyền chân ghế (ngoài cây).
4. Bất thường dữ kiện trang SP cần sửa nguồn (đã loại khỏi kết luận, chi tiết từng brief): WM-1300-S6TB lẫn khổ 1000/1300, S8D tốc độ "120m/giờ", WM-WB9 kích thước "…1500m", WM-S8B4 FAQ lệch công suất 15/18 kW, WM-1300RP-B rộng 1000mm, WM-1300RRS tốc độ "5-26kw", WM-25RP motor "7.5w", WM-700-S6TB slug ghi 600mm nhưng trang SP ghi khổ 700mm, trùng mã WM-250S/WM-48H/EG1600/WM-C2/WM-1300-P2C2/SP-2130/SY-1300RP.
