# Brief gói 08 — Danh mục `may-cha-nham-bang` (củng cố lấy lại từ khóa "máy chà nhám băng")

Ngày: 14/12/2026. Không sửa live, không sửa plan v5, không push GitHub.

## Nền đã dùng (live thắng)

- Cây đã duyệt 14/12/2026; lưới đích **13 SP** theo `danh-sach-chuyen-danh-muc-cha-nham.csv` (crawl live 14/12 23:53).
- **Chênh lệch so với brief giao việc, đã theo live/CSV:** brief nói "3 máy băng chuyển từ canh-62", CSV chuyển cho thấy **4 máy** chuyển từ `may-cha-nham-canh-62` (băng nằm 2400, băng nằm 2500, **băng tam giác 2400 FC-240**, băng đứng 1200). Cộng 2 máy 2 mặt trên dưới 11719/11720 đưa lại vào lưới + băng piano 1300 đưa lại từ danh mục chính + 6 SP giữ nguyên = 13. Bài viết theo đúng 13 SP này.
- Hai máy 2 mặt trên dưới 11719/11720: cơ cấu **băng nhám** → họ băng, ghi rõ trong mục phân nhóm, bảng 13 model (nhóm "2 mặt trên dưới (cơ cấu băng)") và 1 FAQ riêng.
- Spec: fetch trực tiếp 13/13 trang sản phẩm thật (HTTP 200) lấy bảng thông số + ảnh. Chuẩn trình bày + skill CKEditor-safe như gói 07; không anchor link theo brief gói.

## Nội dung đã làm

- Phân nhóm: băng nằm / băng đứng / băng piano + CNC 2 băng / 2 mặt trên dưới cơ cấu băng.
- **Bảng đủ 13 SP đích**: tên (link SP), model, nhóm, thông số công bố trích từ trang SP (tối đa 2 hạng mục đầu). Ghi rõ model nào công bố ít hạng mục.
- Bảng fv-spec: chỉ hạng mục phủ ≥50% — **kích thước máy 7/13** (dài 1100–3450 × rộng 720–3900 × cao 1000–1950mm theo thứ tự công bố). Các hạng mục khác (motor chà 5/13, trọng lượng 5/13, kích thước bàn/băng 3/13…) không đạt ngưỡng nên không đưa vào fv-spec, chỉ nằm ở bảng từng model.
- **1/8 FAQ cầm tay**: "Đại Phúc Vinh có máy chà nhám băng cầm tay không?" — trả lời không có hàng cầm tay/rung, phân biệt việc nhỏ tại chỗ vs băng công nghiệp; thêm bảng so sánh băng/thùng/cầm tay.
- Ảnh: băng nằm WM-250S, 2 mặt trên dưới, băng piano WM-1300PS (HTTP 200, nhìn duyệt máy thật, link SP + chú thích). Video `NuVwE5mRPgE` (kênh MÁY CHẾ BIẾN GỖ - ĐẠI PHÚC VINH CNC HỒ CHÍ MINH, kiểm oEmbed; tiêu đề thật ghi trong chú thích).

## Kiểm chứng

- Số từ ContentNew: **2.494 từ**. FAQ hiển thị **8** == SchemaNew **8** khớp nguyên văn (kiểm tự động).
- MetaDescription **153 ký tự**. Khối trả lời trực tiếp 8 H2: 40–60 từ. 0 inline style, 0 anchor link.
- Không bịa thông số/giá/volume; thông số bảng trích nguyên văn trang SP.

## Điểm chờ xác nhận

1. Trùng mã model trên lưới live: WM-250S ×2 (2400/2500), WM-48H trùng với máy cạnh đứng — giữ nguyên theo CSV, chờ CMS xác nhận mã đúng khi thi công chuyển lưới.
2. FC-240 chỉ công bố "Xuất xứ" trong bảng thông số; WM-1300H2-CNC/WM-2500S2-CNC/WM-250TS chỉ công bố 1 hạng mục — bảng bài viết ghi đúng như vậy, nên bổ sung spec trang SP khi có dữ liệu.
3. Thi công chuyển 4 máy từ canh-62 + đưa 11719/11720, piano 1300 vào lưới trước/song song đăng bài; sau đăng kiểm chứng live FAQ/schema, ảnh/video, popup hotline.

## File

- `dm-may-cha-nham-bang.csv` (1 dòng, 18 cột)
- `dm-may-cha-nham-bang-preview.html`
- `brief.md` (file này)
