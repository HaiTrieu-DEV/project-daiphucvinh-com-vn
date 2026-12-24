# Hướng dẫn thực hiện C2 phương án A — Top 10 máy chế biến gỗ (24/12/2026)

Hải Triều chốt **phương án A** ngày 24/12/2026: khôi phục URL tin tức làm
bài top-10 như gói đã soạn, URL sản phẩm giữ 301 nhưng đổi đích về bài tin
tức, gỡ URL sản phẩm khỏi sitemap. File này là hướng dẫn thực hiện trên
CMS — **đọc file này trước**, nội dung dán nằm ở mục 4 của
`c2-top-10-may-che-bien-go.md` trong cùng zip.

Zip này (`goi-c2-top-10-phuong-an-a-2026-12-24.zip`) thay phần C2 trong zip
gói C1/C2 đã gửi trước đó; nội dung bài C2 không đổi so với bản soạn
21/12/2026 (gate 10 PASS, 1 WARN, 0 FAIL), chỉ bổ sung hướng dẫn thực hiện
theo phương án đã chốt. Gói C1 không nằm trong zip này và không thay đổi.

## Trạng thái live kiểm chứng 24/12/2026

- `https://daiphucvinh.com.vn/tin-tuc-su-kien/top-10-loai-may-che-bien-go-pho-bien-nhat-hien-nay.html`
  → **301 → `https://daiphucvinh.com.vn/san-pham/`**
- `https://daiphucvinh.com.vn/san-pham/top-10-loai-may-che-bien-go-duoc-ua-chuong-nhat-hien-nay.html`
  → **301 → `https://daiphucvinh.com.vn/san-pham/`**
- Sitemap (1.988 URL) vẫn khai cả hai URL đã 301: URL tin tức
  `lastmod` 2020-08-20, URL sản phẩm `lastmod` 2020-11-24.

## Các bước thực hiện theo thứ tự an toàn

### Bước 1 — Đối chiếu GSC trước khi gỡ 301

Trong Google Search Console, kiểm tra hai URL trên (báo cáo Hiệu suất, lọc
theo trang, khoảng 16 tháng): click, impression, truy vấn đang đổ về.
Kiểm tra thêm báo cáo Liên kết xem có backlink ngoài trỏ vào hai URL không.

- Nếu cả hai URL không có click/impression đáng kể và không có backlink:
  đi tiếp bước 2.
- Nếu có dữ kiện bất thường (URL đang nhận click, có backlink chất lượng,
  hoặc truy vấn lạ): **dừng lại, chụp số liệu báo HAKU** trước khi gỡ 301,
  để đối chiếu lại phương án.

### Bước 2 — Khôi phục URL tin tức và đăng bài

1. Gỡ 301 của URL tin tức
   `/tin-tuc-su-kien/top-10-loai-may-che-bien-go-pho-bien-nhat-hien-nay.html`.
2. Tạo/khôi phục bài tin tức đúng slug cũ:
   `top-10-loai-may-che-bien-go-pho-bien-nhat-hien-nay`.
3. Dán đủ 10 cột từ mục 4 của `c2-top-10-may-che-bien-go.md`: Slug, Từ
   khóa chính, Từ khóa phụ, Tiêu đề, ShortContent, Content, MetaTitle,
   MetaKeyword, MetaDescription, SchemaLD. Dán Content ở chế độ mã nguồn
   để giữ nguyên HTML `dDescP`, anchor mục lục và FAQ; không để CKEditor
   tự thêm inline style.
4. `lastmod` của bài = **ngày đăng thật** (ngày anh bấm đăng), đúng kỷ
   luật freshness — không ghi ngày cũ, không đổi ngày khi chưa sửa thực
   chất.
5. Đăng bài, mở URL kiểm tra nhanh: trang trả 200, hiển thị đúng tiêu đề,
   mục lục bấm nhảy đúng mục, FAQ hiển thị đủ 8 câu.

### Bước 3 — Đổi đích 301 của URL sản phẩm

Sửa 301 của
`/san-pham/top-10-loai-may-che-bien-go-duoc-ua-chuong-nhat-hien-nay.html`
từ đích `/san-pham/` sang đích bài tin tức vừa khôi phục:
`/tin-tuc-su-kien/top-10-loai-may-che-bien-go-pho-bien-nhat-hien-nay.html`.
Giữ nguyên loại 301, không tạo chuỗi redirect trung gian.

### Bước 4 — Cập nhật sitemap

1. Gỡ URL sản phẩm
   (`/san-pham/top-10-loai-may-che-bien-go-duoc-ua-chuong-nhat-hien-nay.html`)
   khỏi sitemap.
2. Giữ URL tin tức trong sitemap với `lastmod` = ngày đăng thật ở bước 2.
3. Nếu sitemap tự sinh từ CMS: kiểm tra sau khi đăng bài và sửa 301 xem
   hai thay đổi trên đã phản ánh chưa; chưa thì sinh lại sitemap.

### Bước 5 — Sau khi đăng

1. Bắn IndexNow cho URL bài tin tức.
2. Request index URL bài tin tức trong GSC (Kiểm tra URL → Yêu cầu lập
   chỉ mục).
3. Báo HAKU để nghiệm thu live: mã 200, canonical tự trỏ, FAQ hiển thị
   khớp FAQPage schema 8/8, đích 301 của URL sản phẩm, sitemap còn đúng
   một URL top-10.

## Phân vai từ khóa (giữ nguyên khi đăng)

- Danh mục `/san-pham/` giữ từ khóa đầu **"máy chế biến gỗ"** — không sửa
  title/meta danh mục trong đợt này.
- Bài top-10 giữ từ khóa chính **"top 10 máy chế biến gỗ"**, góc chọn máy
  theo tình huống xưởng và công đoạn, không tuyên bố thứ hạng bán chạy.

## Điểm còn chờ xác nhận (ngoài nội dung dán)

Chi tiết ở mục 7 của `c2-top-10-may-che-bien-go.md`, gồm: lực ép/khổ bàn
bộ ép cong WM-30HG2+WM-100TX2 (bảng trang sản phẩm trống, bài dùng dải
danh mục và nói rõ), FAQ trang sản phẩm HT-320E mâu thuẫn bảng thông số
(5,5 kW vs 11 kW, bài dùng bảng), ảnh og:image nền trắng không phải ảnh
showroom thật. Các điểm này không chặn đăng bài; anh xác nhận được điểm
nào thì HAKU cập nhật gói/bài tương ứng.

## Zip gồm gì

| File | Vai trò |
|---|---|
| `00-huong-dan-thuc-hien-c2-phuong-an-a-2026-12-24.md` | File này — đọc trước |
| `c2-top-10-may-che-bien-go.md` | Gói C2 đầy đủ: bằng chứng, phân vai, gói dán 10 cột (mục 4), truy vết dữ kiện, gate, chờ xác nhận |
| `c2-gate.csv` | Dữ liệu gate/ContentNew/SchemaNew của gói C2 |
