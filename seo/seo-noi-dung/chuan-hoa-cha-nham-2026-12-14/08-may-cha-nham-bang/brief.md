# Brief gói 08 — Danh mục `may-cha-nham-bang` (củng cố lấy lại từ khóa "máy chà nhám băng")

Ngày: 14/12/2026. Không sửa live, không sửa plan v5, không push GitHub.

## Nền đã dùng (live thắng)

- Cây đã duyệt 14/12/2026; lưới đích **13 SP** theo `danh-sach-chuyen-danh-muc-cha-nham.csv` (crawl live 14/12 23:53).
- **Chênh lệch so với brief giao việc, đã theo live/CSV:** brief nói "3 máy băng chuyển từ canh-62", CSV chuyển cho thấy **4 máy** chuyển từ `may-cha-nham-canh-62` (băng nằm 2400, băng nằm 2500, **băng tam giác 2400 FC-240**, băng đứng 1200). Cộng 2 máy 2 mặt trên dưới 11719/11720 đưa lại vào lưới + băng piano 1300 đưa lại từ danh mục chính + 6 SP giữ nguyên = 13. Bài viết theo đúng 13 SP này.
- Hai máy 2 mặt trên dưới 11719/11720: cơ cấu **băng nhám** → họ băng, ghi rõ trong mục phân nhóm, bảng 13 model (nhóm "2 mặt trên dưới (cơ cấu băng)") và 1 FAQ riêng.
- Spec: fetch trực tiếp 13/13 trang sản phẩm thật (HTTP 200) lấy bảng thông số + ảnh. Chuẩn trình bày + skill CKEditor-safe như gói 07; **cập nhật 15/12/2026:** khôi phục TOC `fv-toc` anchor link theo chốt giữ TOC cả 9 gói (10 anchor khớp id slug bỏ dấu trên từng H2 mục chính, trừ H2 tiêu đề đầu; text TOC khớp H2).

## Nội dung đã làm

- Phân nhóm: băng nằm / băng đứng / băng piano + CNC 2 băng / 2 mặt trên dưới cơ cấu băng.
- **Bảng đủ 13 SP đích**: tên (link SP), model, nhóm, thông số công bố trích từ trang SP (tối đa 2 hạng mục đầu). Ghi rõ model nào công bố ít hạng mục.
- Bảng fv-spec: chỉ hạng mục phủ ≥50% — **kích thước máy 7/13** (dài 1100–3450 × rộng 720–3900 × cao 1000–1950mm theo thứ tự công bố). Các hạng mục khác (motor chà 5/13, trọng lượng 5/13, kích thước bàn/băng 3/13…) không đạt ngưỡng nên không đưa vào fv-spec, chỉ nằm ở bảng từng model.
- **1/8 FAQ cầm tay**: "Đại Phúc Vinh có máy chà nhám băng cầm tay không?" — trả lời không có hàng cầm tay/rung, phân biệt việc nhỏ tại chỗ vs băng công nghiệp; thêm bảng so sánh băng/thùng/cầm tay.
- Ảnh: băng nằm WM-250S, 2 mặt trên dưới, băng piano WM-1300PS (HTTP 200, nhìn duyệt máy thật, link SP + chú thích). Video `NuVwE5mRPgE` (kênh MÁY CHẾ BIẾN GỖ - ĐẠI PHÚC VINH CNC HỒ CHÍ MINH, kiểm oEmbed; tiêu đề thật ghi trong chú thích).

## Kiểm chứng

- Số từ ContentNew: **2.597 từ** (gồm TOC fv-toc bổ sung 15/12). FAQ hiển thị **8** == SchemaNew **8** khớp nguyên văn (kiểm tự động).
- MetaDescription **153 ký tự**. Khối trả lời trực tiếp 8 H2: 40–60 từ. 0 inline style; TOC fv-toc 10 anchor, không gãy/trùng (kiểm tự động). CSV 18 cột, 1 dòng dữ liệu, UTF-8 không BOM; preview khớp ContentNew nguyên văn.
- Không bịa thông số/giá/volume; thông số bảng trích nguyên văn trang SP.

- **Rà quy ước khổ 15/12/2026:** bảng so sánh băng/thùng/cầm tay ghi máy thùng "theo khổ 6/9 tấc, 1300mm" — đã sửa thành "theo khổ 6/7/9 tấc, 1300mm" khớp chốt 700→7 tấc, 1000→9 tấc (CSV + preview). Ngoài vị trí này (và ghi chú rà này) không còn nhắc quy ước khổ cũ, không link slug chổi thùng, không nhắc WM-1000-S4R/WM-1300-S4R; lưới đích giữ 13 SP.

## Điểm chờ xác nhận

1. Trùng mã model trên lưới live: WM-250S ×2 (2400/2500), WM-48H trùng với máy cạnh đứng — giữ nguyên theo CSV, chờ CMS xác nhận mã đúng khi thi công chuyển lưới.
2. FC-240 chỉ công bố "Xuất xứ" trong bảng thông số; WM-1300H2-CNC/WM-2500S2-CNC/WM-250TS chỉ công bố 1 hạng mục — bảng bài viết ghi đúng như vậy, nên bổ sung spec trang SP khi có dữ liệu.
3. Thi công chuyển 4 máy từ canh-62 + đưa 11719/11720, piano 1300 vào lưới trước/song song đăng bài; sau đăng kiểm chứng live FAQ/schema, ảnh/video, popup hotline.

## File

- `dm-may-cha-nham-bang.csv` (1 dòng, 18 cột)
- `dm-may-cha-nham-bang-preview.html`
- `brief.md` (file này)

- Cập nhật 15/12/2026 (gói 10): bổ sung link chéo danh mục máy chà nhám thùng 7 tấc mới (`/san-pham/may-cha-nham-thung-7-tac/`) vào chỗ liệt kê/phân loại khổ liên quan; CSV + preview đã đồng bộ, FAQ/meta/TOC giữ nguyên chuẩn.

## Bổ sung phủ từ khóa ngành "chế biến gỗ" 15/12/2026 (nhận xét Hải Triều)

- Đếm trên text hiển thị của ContentNew (bỏ thẻ HTML, không tính thuộc tính `title` của link): **trước 0 lần / 2.602 từ → sau 5 lần / 2.625 từ**. Đúng mục tiêu 4–5 lần, 5 biến thể khác nhau, mỗi vị trí sửa câu có sẵn chứ không chèn câu rời:
  1. **Mở đầu** (đoạn dưới H2 tiêu đề): "là dòng **máy chế biến gỗ** dùng vòng băng nhám dài…" — đây là link duy nhất theo mẫu sẵn có `<a href="/san-pham/" title="Máy chế biến gỗ">máy chế biến gỗ</a>`, không thêm anchor `#` mới.
  2. **Ứng dụng** (H2 "…vai trò trong sản xuất?", đoạn 2): "Trong **xưởng chế biến gỗ** làm cửa, bàn ghế và đồ gỗ nội thất, máy băng đứng ở khâu hoàn thiện bề mặt phẳng trước sơn…".
  3. **Lợi ích** (H2 "Vì sao mua…?", đoạn 2): "…để máy ghép vào **dây chuyền chế biến gỗ** và vận hành ổn định ngay từ ca đầu tiên."
  4. **FAQ** (câu 3, máy 2 mặt trên dưới cơ cấu băng): "Trong **ngành chế biến gỗ**, hai model chà nhám 2 mặt trên dưới… chà đồng thời mặt trên và mặt dưới của phôi phẳng…" — đã sửa đồng bộ SchemaNew, FAQ hiển thị 8 == schema 8 khớp nguyên văn. FAQ cầm tay/rung giữ nguyên trung thực (không có hàng).
  5. **Kết/CTA** (H2 showroom): "mang theo chi tiết mẫu của **nhà máy chế biến gỗ** để chà thử…".
- Giữ nguyên: meta description 153 ký tự, TOC fv-toc 10 anchor khớp H2, 0 inline style, khối trả lời đầu các H2 chính 40–60 từ, bảng 13 model + fv-spec/thông số không đổi, CSV 18 cột UTF-8 không BOM, preview khớp ContentNew nguyên văn (kiểm script 15/12/2026).

## Bổ sung CTA cuối FAQ (15/12/2026)

- Đã chèn 1 khối CTA `fv-faq-cta` sau FAQ item cuối (câu 8), trước thẻ đóng khối FAQ, theo mẫu gói 03; chữ riêng cho danh mục máy chà nhám băng. Không đổi FAQ/schema/meta/bảng thông số/TOC. Đã đồng bộ CSV, preview HTML và file gộp `5-dong-bo-sung-cta.csv`.
