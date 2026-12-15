# Brief gói 09 — Danh mục `may-cha-nham-canh-62` (lưới đích 25 SP + FAQ cầm tay/rung)

Ngày: 14/12/2026. Không sửa live, không sửa plan v5, không push GitHub.

## Nền đã dùng (live thắng)

- Cây đã duyệt 14/12/2026; lưới đích **25 SP** theo `danh-sach-chuyen-danh-muc-cha-nham.csv` (crawl live 14/12 23:53; lưới live hiện tại 29 SP).
- **Chênh lệch so với brief giao việc, đã theo live/CSV:** brief nói "gỡ 3 máy băng", thực tế **4 máy băng** rời danh mục cạnh sang họ băng (băng nằm 2400/2500, băng tam giác 2400, băng đứng 1200), cộng máy cạnh 4 trục 2 băng 2 chổi WM-S2B2 chuyển sang chổi và dây chuyền chân ghế chờ xác nhận ngoài cây; đồng thời nhận cạnh cong WM-260AS (từ tròn) + WM-400ASH (đưa lại từ danh mục chính) → đích 25 SP. Bài/bảng không còn máy băng nào (kiểm tự động: không còn URL 11693/11694/băng đứng 97/băng tam giác).
- Spec: fetch trực tiếp 25/25 trang sản phẩm thật (HTTP 200). Chuẩn trình bày + skill CKEditor-safe như gói 07; **cập nhật 15/12/2026:** khôi phục TOC `fv-toc` anchor link theo chốt giữ TOC cả 9 gói (11 anchor khớp id slug bỏ dấu trên từng H2 mục chính, trừ H2 tiêu đề đầu; text TOC khớp H2).

## Nội dung đã làm

- Phân nhóm: cạnh cong 2 mặt / 2 cạnh hộc kéo / profile CNC + phay-chà + cạnh 4 mặt; **khối cạnh cong riêng** (chọn theo bán kính cong, độ dày, 1 mặt/2 mặt; gồm 260AS/400ASH mới vào lưới).
- **Bảng đủ 25 SP đích**: tên (link SP), model, nhóm, thông số công bố trích trang SP (tối đa 2 hạng mục đầu).
- Bảng fv-spec chỉ hạng mục phủ ≥50%: **kích thước máy 15/25** (1100–5900 × 930–2200 × 1100–1700mm), **trọng lượng máy 16/25** (260–3500kg). Khổ làm việc chênh theo nhóm nên đối chiếu từng model.
- **Mục riêng + 2/8 FAQ cầm tay/rung** phủ "máy chà nhám gỗ cầm tay" (từ khóa đang trỏ về danh mục này), "máy chà nhám rung", rung đế vuông: khẳng định **không có hàng cầm tay/rung**, bảng so sánh (sửa chữa tại chỗ vs hàng loạt, giữ biên dạng/lẹm góc, năng suất, bụi), dẫn về máy chà cạnh công nghiệp.
- Ảnh: cạnh cong GF-506NE, hộc kéo WM-EG1600, profile CNC WM-K2S2W2-CNC (HTTP 200, nhìn duyệt máy thật, link SP + chú thích). Video `wl8A3Hl_VnA` (kênh THỨC MÁY GỖ ĐẠI PHÚC VINH HÀ NỘI, kiểm oEmbed, tiêu đề thật trong chú thích).

## Kiểm chứng

- Số từ ContentNew: **2.952 từ** (gồm TOC fv-toc bổ sung 15/12). FAQ hiển thị **8** == SchemaNew **8** khớp nguyên văn (kiểm tự động).
- MetaDescription **151 ký tự**. Khối trả lời trực tiếp 9 H2: 40–60 từ. 0 inline style; TOC fv-toc 11 anchor, không gãy/trùng (kiểm tự động). CSV 18 cột, 1 dòng dữ liệu, UTF-8 không BOM; preview khớp ContentNew nguyên văn.
- Không bịa thông số/giá/volume.

- **Rà quy ước khổ 15/12/2026:** CSV/preview không có nhắc quy ước khổ cũ nào phải sửa (ngoài ghi chú rà này) — nội dung khổ giữ nguyên; không link slug chổi thùng, không nhắc WM-1000-S4R/WM-1300-S4R; lưới đích giữ 25 SP.

## Điểm chờ xác nhận

1. Dữ kiện spec bất thường trên trang SP (ghi nhận, không tự sửa): WM-EG1600 bản URL cũ ghi trọng lượng "1700mm"; GF-506NE ghi trọng lượng "550/630 kgs" — fv-spec đã loại giá trị "1700mm" khỏi dải trọng lượng.
2. Trùng mã: WM-EG1600 ×2 (URL mới/cũ cùng model), WM-48H trùng mã với băng đứng — giữ nguyên theo CSV, chờ CMS xử lý khi chuyển lưới.
3. Thi công chuyển lưới (4 máy băng ra, S2B2 sang chổi, 260AS/400ASH vào) trước/song song đăng bài; dây chuyền chân ghế chờ xác nhận đích ngoài cây. Sau đăng kiểm chứng live FAQ/schema, ảnh/video, popup hotline.

## File

- `dm-may-cha-nham-canh-62.csv` (1 dòng, 18 cột)
- `dm-may-cha-nham-canh-62-preview.html`
- `brief.md` (file này)
