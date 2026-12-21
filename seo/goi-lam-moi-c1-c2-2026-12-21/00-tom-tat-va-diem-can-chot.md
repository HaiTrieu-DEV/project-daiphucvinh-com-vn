# Gói làm mới C1 + C2 — tóm tắt và điểm cần chốt (21/12/2026)

Hải Triều duyệt làm mới hai mục đầu hàng đợi freshness
(`seo/phan-tich-seo/hang-doi-freshness-2026-12-21.md`) ngày 21/12/2026.
Hai gói soạn sẵn sàng dán, **chưa sửa live, chưa đăng** — chờ anh duyệt
nội dung và chốt các điểm dưới đây.

| Gói | File | Gate (chạy lại độc lập 21/12) |
|---|---|---|
| C1 Top 6 CNC nesting | `c1-top-6-cnc-nesting.md` + `c1-gate.csv` | 11 PASS, 0 WARN, 0 FAIL |
| C2 Top 10 máy chế biến gỗ | `c2-top-10-may-che-bien-go.md` + `c2-gate.csv` | 10 PASS, 1 WARN, 0 FAIL |

WARN duy nhất của C2: đoạn giới thiệu H2 FAQ 17 từ (ngoài khoảng 25–90) —
mức WARN đã chốt chấp nhận cho H2 FAQ từ 15/12/2026, ghi rõ trong gói.

## C1 — Top 6 CNC nesting (bỏ khung 2021)

- Bài cũ `top-6-may-cnc-nesting-dang-dau-tu-nhat-2021.html` còn live (200),
  title/H1/meta nguyên "2021". Gói giữ nguyên slug, title/meta 2026 vì nội
  dung sửa thực chất (đủ điều kiện kỷ luật freshness).
- 6 model mới, thông số truy vết raw HTML `#tabs-desc1`/`#tabs-tskt` trang
  sản phẩm live 21/12/2026, ảnh og:image kiểm 200 và nhìn nhãn model khớp:
  MK4, HT-R1M, PRO-R4F, PRO-R1V9F, WM-2060AI-R2D, WM-0630AI-R2D.
- Loại khỏi danh sách cũ: HT-R4F (trang sản phẩm ghi bảo hành "Ngừng KD"),
  HT-R4 (trùng vai 4 đầu thường với MK4), PRO-1A (đã đổi mã PRO-R1AF, trùng
  vai 1 đầu ATC full line với PRO-R1V9F). Cả 6 URL cũ đều còn 200.
- Phân vai: từ khóa chính "top máy cnc nesting đáng đầu tư" (góc chọn mua),
  không giành "máy cnc nesting" của danh mục `/san-pham/may-cnc-nesting/`.
- Bài 3.752 từ, FAQ 8 == schema, MetaDescription 157 ký tự, "chế biến gỗ" 7 lần.

## C2 — Tiền đề trùng lặp sai: cả hai URL đã 301 về danh mục gốc

Crawl raw HTML 21/12/2026, kiểm chứng lại độc lập bằng `curl -I`:

- `tin-tuc-su-kien/top-10-loai-may-che-bien-go-pho-bien-nhat-hien-nay.html`
  → **301 → `/san-pham/`**
- `san-pham/top-10-loai-may-che-bien-go-duoc-ua-chuong-nhat-hien-nay.html`
  → **301 → `/san-pham/`**

Title/H1/meta "Máy Chế Biến Gỗ : Giải Pháp Toàn Diện Nâng Tầm Sản Xuất Nội
Thất 2026" và ~5.070 từ là của trang đích `/san-pham/` (không canonical,
0 FAQ/schema), không phải hai bài top-10 — hai bài gốc không còn tồn tại để
so trùng. Vấn đề thật còn lại: **sitemap vẫn khai hai URL đã 301** với
lastmod 2020. Không thấy link nội bộ trỏ vào hai URL trên trang chủ,
`/san-pham/` và 10 danh mục đã crawl; traffic/GSC/backlink `unknown`.

Gói C2 vẫn soạn trọn cho **phương án A (đề xuất)**: khôi phục URL tin tức
làm bài top-10, URL sản phẩm giữ 301 đổi đích về bài tin tức, bỏ URL sản
phẩm khỏi sitemap. Phân vai: danh mục `/san-pham/` giữ từ khóa đầu "máy chế
biến gỗ", bài giữ "top 10 máy chế biến gỗ" góc chọn theo tình huống xưởng,
xếp theo công đoạn, không tuyên bố thứ hạng bán chạy. Top-10: CNC nesting
PRO-R1V9F, panel saw HT-320E, dán cạnh PRO-720M, khoan CNC 6 mặt HT-6SD-1H,
chà nhám thùng WM-1300RRP, bào 4 mặt WM-516GH, ép cong cao tần
WM-30HG2+WM-100TX2, sơn sấy UV WM-313D, ghép dọc FC-2500AT, hút bụi
MF-9040. Bài 3.213 từ, FAQ 8 == schema, MetaDescription 154 ký tự.

## Điểm cần Hải Triều chốt

1. **C2 chọn phương án nào**: A khôi phục URL tin tức (đề xuất, gói sẵn) /
   B giữ cả hai 301 chỉ gỡ sitemap / C khôi phục URL sản phẩm (gói dùng
   nguyên văn, đổi slug) / D khôi phục cả hai hai góc (không khuyến nghị).
   Chi tiết căn cứ + rủi ro từng phương án trong file C2.
2. Nếu A: đích 301 của URL sản phẩm về bài tin tức hay giữ `/san-pham/`;
   ai gỡ 301/sửa sitemap; lastmod = ngày đăng thật. Nên đối chiếu GSC trước
   khi gỡ 301.
3. Có mở việc riêng sửa title sáo "Giải Pháp Toàn Diện Nâng Tầm" của danh
   mục gốc `/san-pham/` không (trang giữ từ khóa đầu, không canonical,
   0 FAQ/schema).
4. **C1 slug** còn hậu tố `-2021`: giữ URL cũ (gói hiện tại) hay đổi slug
   kèm 301.
5. Dữ kiện chờ xác nhận trong từng gói (ngoài nội dung dán): PRO-R1V9F và
   WM-0630AI-R2D thiếu giá trị bảng thông số trên trang sản phẩm; in/dán tem
   PRO-R1V9F gồm sẵn hay option; PRO-R4F meta ghi Delta nhưng đặc điểm nổi
   bật ghi Syntec; HT-R1M/WM-0630AI-R2D thuộc lưới danh mục nesting không;
   lực ép/khổ bàn bộ ép cong WM-30HG2+WM-100TX2 (bảng trống, bài dùng dải
   danh mục và nói rõ); FAQ trang SP HT-320E mâu thuẫn bảng thông số
   (5,5 kW vs 11 kW, bài dùng bảng); ảnh og:image nền trắng, không phải ảnh
   showroom thật.
