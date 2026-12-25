# Brief C1 v2 — Top 6 CNC nesting, thay 2 model (25/12/2026)

Bản v2 thay gói 23/12/2026 và nội dung live hiện tại tại
https://daiphucvinh.com.vn/top-6-may-phay-cnc-nesting-dang-dau-tu-2027.html
Thay MK4 → HT-1830x2R4ATC, PRO-R4F → HT-MASTER-T4M theo yêu cầu Hải Triều
25/12/2026. Chưa sửa live, chưa push GitHub — parent đóng zip + đẩy.
Đọc brief này trước, rồi `c1-top-6-cnc-nesting.md`; `c1-gate.csv` là bản
18 cột để dán/chạy cổng, ContentNew khớp nguyên văn Content trong file bài.

## 1. Đánh giá bài live 25/12/2026 (crawl HTML gốc)

Đạt:
- Bài đã đăng đúng khung gói 23/12: TOC 13 anchor khớp id, 3 bảng (ma trận B,
  chọn nhanh, fv-spec), FAQ hiển thị 8 câu khớp FAQPage schema 8 câu từng câu
  hỏi và câu trả lời, 6 ảnh model, CTA giữa bài + cuối FAQ, token showroom
  đã render thành danh sách 5 showroom.
- Sửa tay khi đăng: PRO-R1V9F đã đổi thành HT-R1V9M (link, ảnh, meta) — khớp
  trang sản phẩm thật 1250x2800 mm, router 9 kW, khoan 9 mũi, LNC; bản v2 giữ
  nguyên thay đổi này và cập nhật thông số HT-R1V9M theo trang sản phẩm,
  bỏ khẳng định bàn nâng/băng tải/tem nhãn không thấy trong thông số trang.
- Sitemap đã có URL 2027 với lastmod 2026-12-25.

Chưa đạt / sai lệch:
- **Khung năm không nhất quán:** slug + title + H1 là 2027, nhưng meta
  description vẫn "đáng đầu tư 2026" và thân bài còn nhiều mốc 2026 (19 lần
  2026 / 19 lần 2027 trên trang). Bản v2 đồng bộ toàn bộ sang 2027 theo slug
  live; nếu anh muốn giữ khung 2026 thì đổi ngược title/meta, không đổi slug.
- **URL cũ 2021 vẫn sống song song:** 
  https://daiphucvinh.com.vn/tin-tuc-su-kien/top-6-may-cnc-nesting-dang-dau-tu-nhat-2021.html
  trả 200, title 2021, vẫn nằm trong sitemap (lastmod 2021-04-01), không
  canonical về bài mới (cả hai trang đều không có thẻ canonical trong HTML
  gốc) — hai bài cùng intent tự tranh chấp. Cần 301 URL 2021 → URL 2027 và
  gỡ khỏi sitemap; việc này ngoài gói dán, chưa làm.
- Inline style do CKEditor/CMS thêm khi đăng: 28 lần trong vùng nội dung
  (ảnh bị gắn width/height px), gói gốc 0 — không chặn đăng nhưng lệch chuẩn.
- og:image là ảnh placeholder `lg_null.gif`, chưa có ảnh bìa bài thật.
- Hotline dạng số không xuất hiện trong HTML (CTA qua popup Fancybox) — đúng
  nguyên mẫu gói, ghi nhận để biết.

## 2. Thay đổi model trong bản v2

### MK4 → HT-1830x2R4ATC (hợp vai, vượt trội đo được)
Trang: https://daiphucvinh.com.vn/may-phay-cnc-router-4-au-thay-dao-2-ban-kep-ht-1830x2r4atc
(breadcrumb thuộc danh mục Máy CNC Nesting, cùng nhà với MK4).
Thông số truy vết `#tabs-desc1`/`#tabs-tskt` 25/12/2026: 2 bàn 1850x3000 mm,
Z 250 mm, di chuyển 60 m/phút, cắt tối đa 25 m/phút, router 9 kW x 4,
trục chính 0–24.000 vòng/phút, thay dao tự động 4x5 tổng 20 dao, hút chân
không 7,5 kW x 2 bơm khô biến tần, điều khiển LNC, ray HIWIN, vít TBI,
Schneider, Airtac, khí nén 0,6 Mpa, bảo hành 12 tháng, giá liên hệ.
So MK4 (1220x2440 mm, 6 kW x 4 không ATC, cắt 20, dịch chuyển 40): vượt ở
khổ bàn, ATC 20 dao, công suất, tốc độ, hai bàn luân phiên. Vai trong bài
đổi từ "xưởng mới ngân sách thấp" sang "nesting sản lượng cao"; mục FAQ
xưởng nhỏ chuyển sang HT-R1M. Ảnh og:image đã kiểm HTTP 200.

### PRO-R4F → HT-MASTER-T4M (đổi vai — ghi rõ trong bài)
Trang: https://daiphucvinh.com.vn/may-cnc-3d-5-truc-4-dao-lam-viec-ht-master-t4m
(breadcrumb danh mục Máy phay CNC 3D 5 trục, không thuộc danh mục nesting).
Thông số truy vết: khổ 1300x2800 mm, Z 600 mm, 5 axis, đầu T4 gồm 2 motor
7,5 kW xoay đổi 4 dao, di chuyển 60, cắt tối đa 25 m/phút, trục chính
0–24.000, hút EUROVAC 7,5 kW, tổng công suất khoảng 25 kW, máy khoảng
4500x2500x3100 mm, khoảng 3800 kg, so dao tự động, option kê phôi cao 4 bộ,
bảo hành 12 tháng, giá liên hệ. Ảnh og:image HTTP 200.
**Cảnh báo vai trò:** đây là máy 3D 5 trục bàn đơn, không có bàn nâng, băng
tải lùa phôi hay phần mềm nesting công bố trên trang — thay PRO-R4F làm top 6
mất vai dây chuyền full line nạp/lùa tự động. Bản v2 đặt HT-MASTER-T4M ở vai
"lựa chọn mở rộng cho phôi cao/chi tiết 3D", phân định thẳng trong mục model,
ma trận B, bảng chọn nhanh, mục lỗi thường gặp và FAQ; không gán claim full
line của PRO-R4F cho model này, không viết "4 đầu độc lập" (trang ghi 4 dao,
2 motor). Nếu anh muốn top 6 thuần nesting ván, cần cân nhắc model nesting
khác thay PRO-R4F và đưa HT-MASTER-T4M sang bài 3D 5 trục.

### "Được nhiều khách hàng lựa chọn"
Nhận định theo Hải Triều xác nhận 25/12/2026, ghi nguồn tại đây. Trong bài chỉ
diễn đạt "được nhiều khách hàng lựa chọn" ở hai mục model mới, không bịa số
lượng khách, doanh số hay tỷ lệ thị phần.

### Trùng vai và thứ tự top 6
1. HT-1830x2R4ATC — nesting ván sản lượng, 4 đầu ATC, 2 bàn kép.
2. HT-R1M — 1 đầu ATC gọn, ván dài 2800 mm.
3. HT-MASTER-T4M — 5 trục phôi cao/3D (mở rộng).
4. HT-R1V9M — 1 đầu ATC + khoan 9 mũi cho tủ kệ.
5. WM-0820AI-RT2D — AI lọng 2 bàn độc lập.
6. WM-0630AI-R2D — AI lọng 1 quét 2 cắt, phôi dài.
Không trùng vai trực tiếp; cặp dễ nhầm nhất là HT-1830x2R4ATC với
HT-MASTER-T4M (cùng 4 dao/đầu, bàn lớn, LNC) đã phân định nesting ván hai bàn
so với 5 trục Z 600 bàn đơn, và HT-1830x2R4ATC với WM-0820AI-RT2D (cùng 2 bàn)
đã phân định ván công nghiệp so với lọng AI gỗ tự nhiên.

Mọi vị trí đã cập nhật: mở đầu, TOC, ma trận B, mục model, bảng chọn nhanh,
fv-spec, checklist, lỗi thường gặp, FAQ hiển thị + schema, meta, ShortContent,
link nội bộ, ảnh/caption/alt. Không còn MK4/PRO-R4F/PRO-R1V9F trong ContentNew.

## 3. Kiểm chứng

Script `kiem-tra-goi-danh-muc.py` 25/12/2026: **17 PASS, 0 WARN, 0 FAIL**.
Bài 4.477 từ (dưới trần K 4.500), FAQ 8 == schema 8, MetaDescription 152 ký
tự, TOC 13/13, cụm ngành "chế biến gỗ" 5 lần, điểm AI 0,0, 0 inline style,
token showroom 1 lần. Toàn bộ 15 link/ảnh https trong ContentNew kiểm
HTTP 200 ngày 25/12/2026.

## 4. Điểm chờ Hải Triều chốt/xác nhận

1. Khung năm: bản v2 đồng bộ 2027 theo slug/title live; giữ 2027 hay quay
   title/meta về 2026 như tin nhắn của anh.
2. 301 URL cũ 2021 → URL 2027 và gỡ URL cũ khỏi sitemap (hai bài đang sống
   song song cùng intent).
3. Vai HT-MASTER-T4M: chấp nhận vai mở rộng 5 trục trong top 6 như bản v2,
   hay thay bằng model nesting full line đúng nghĩa.
4. HT-1830x2R4ATC: trang sản phẩm không công bố bàn nâng/băng tải/phần mềm
   nesting/kích thước máy/tổng công suất; FAQ trang ghi khổ hiệu quả
   1800x3000 mm lệch bảng 1850x3000 mm — bài dùng số bảng, cần xác nhận.
5. HT-MASTER-T4M: xác nhận cấu trúc T4 (2 motor xoay đổi 4 dao) và kiểm tra
   bằng mắt ảnh og:image đúng model trước khi đăng (ảnh grid model này từng
   ghi nhận chụp nhầm HT-MASTER-A5S ngày 21/11/2026).
6. HT-R1V9M: tên trang có "Full Line" nhưng thông số không liệt kê bàn
   nâng/băng tải/tem nhãn; bản v2 không khẳng định các hạng mục này, cần
   xác nhận cấu hình thật.
7. Ảnh bìa bài (og:image đang placeholder) và ảnh showroom/bàn giao thật thay
   ảnh og:image nền trắng nếu có.
8. Sau khi dán v2: nghiệm thu live TOC/FAQ/schema/meta, bắn IndexNow, cập
   nhật lastmod theo ngày sửa thật.
