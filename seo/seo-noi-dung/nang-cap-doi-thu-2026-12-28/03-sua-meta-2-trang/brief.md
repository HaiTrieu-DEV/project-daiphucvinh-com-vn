# Brief sửa meta 2 trang sản phẩm — 28/12/2026

Căn cứ: ưu tiên cao 3 trong `bao-cao-tuan-2026-12-28.md` (audit đối thủ 28/12, Hải Triều đã duyệt).
Phạm vi: chỉ soạn meta mới 150–160 ký tự, **không sửa live, không viết lại trang**. Dữ kiện lấy từ
trang live crawl 28/12/2026 (title/meta/schema + nội dung mô tả/thông số kỹ thuật), không bịa thông số.
Chi tiết áp dụng: `meta-2-trang.csv` cùng thư mục.

## 1. Máy cưa xẻ gỗ tấm nhiều lưỡi WM-500ES

- URL: https://daiphucvinh.com.vn/san-pham/may-cua-xe-go-tam-nhieu-luoi-11661.html
- Title hiện tại (69 ký tự): "Máy Cưa Rong Bìa Nhiều Lưỡi 500mm: Xẻ Gỗ Tấm Chính Xác, Năng Suất Cao"
- H1: "MÁY CƯA RONG BÌA NHIỀU LƯỠI 500MM" — Thương hiệu Woodmaster - Trung Quốc, mã **WM-500ES**, bảo hành 12 Tháng.
- Meta cũ (56 ký tự): "Máy cưa xẻ gỗ tấm nhiều lưỡi ra nhiều quy cách khác nhau"
- Thông số thật trên trang: chiều dày làm việc 12~40mm, chiều rộng 500mm, chiều dài >500mm,
  motor trục chính 5.5kW, tốc độ trục 4.000v/ph, đưa phôi tối đa 25m/ph; mô tả: xẻ ra nhiều quy
  cách, hệ thống đèn định vị laser định vị đường cưa. Lưu ý trên trang: máy không bao gồm lưỡi cưa.
- **Meta mới (157 ký tự):** "Máy cưa xẻ gỗ tấm nhiều lưỡi WM-500ES khổ rộng 500mm, xẻ dày 12–40mm,
  định vị laser, xẻ nhiều quy cách cùng lúc, đưa phôi tối đa 25m/phút. Bảo hành 12 tháng."
- Meta title đề xuất (**tùy chọn**, title hiện tại không yếu nhưng chưa có mã máy; bản đề xuất
  57 ký tự): "Máy Cưa Xẻ Gỗ Tấm Nhiều Lưỡi WM-500ES 500mm Định Vị Laser"

## 2. Máy ghép ván cao tần FUVICO FC-1030H

- URL: https://daiphucvinh.com.vn/san-pham/may-ghep-van-cao-tan-fuvico-2500mm-ghep-day-80mm.html
- Title hiện tại (76 ký tự, hơi dài): "Máy Ghép Ván Cao Tần FUVICO FC-1030H 2500mm: Ghép Ván Dày 80mm Hiệu Suất Cao"
- H1: "Máy Ghép Ván Cao Tần FUVICO 2500mm FC-1030H Ghép Ván Dày 80mm" — Thương hiệu Fuvico - Việt Nam,
  mã **FC-1030H**, bảo hành 12 tháng.
- Meta cũ (91 ký tự): "Máy Ghép Ván Cao Tần FUVICO 2500mm Ghép Dày 80mm làm việc hiệu quả được bảo hành chính hãng"
- Thông số thật trên trang: kích thước làm việc 2500x1300x8-70mm, điện áp công suất 30kW, 380V-50Hz,
  xi lanh 3+12, motor thủy lực 5HP; mô tả: chỉnh dòng bằng tụ điện đệm khí → phóng điện nhanh,
  ghép mau khô hơn 30-40%; linh kiện cao cấp nhập khẩu Đài Loan, Nhật Bản.
- **Meta mới (159 ký tự):** "Máy ghép ván cao tần FUVICO FC-1030H khổ 2500×1300mm, chỉnh dòng tụ điện
  đệm khí giúp ghép mau khô hơn 30–40%, linh kiện Đài Loan, Nhật Bản. Bảo hành 12 tháng."
  (Cố ý không đưa claim "dày 80mm" — xem điểm cần xác nhận 2.)
- Meta title đề xuất (**tùy chọn**, 59 ký tự): "Máy Ghép Ván Cao Tần FUVICO FC-1030H 2500mm | Đại Phúc Vinh"

## Kiểm tra FAQ schema vs hiển thị (28/12/2026)

- Cả 2 trang đều có FAQPage schema 3 câu; **3/3 câu trả lời trong schema khớp nguyên văn** với
  phần FAQ hiển thị trên trang. Câu hỏi không xuất hiện trong bản trích text (có thể nằm trong
  accordion) nên chưa xác nhận được hiển thị của riêng câu hỏi — anh kiểm nhanh trên trình duyệt
  khi áp meta.
- Nội dung FAQ có điểm lệch thông số (dưới đây) — khớp hiển thị nhưng chưa chắc đúng dữ kiện máy.

## Điểm cần anh xác nhận trước khi áp

1. **Trang cưa WM-500ES:** FAQ (cả hiển thị + schema) nói độ dày xẻ tối đa "100mm đến 150mm tùy mẫu",
   trong khi bảng thông số ghi chiều dày làm việc **12~40mm**. Meta mới dùng 12–40mm theo bảng thông
   số. Anh xác nhận số đúng; nếu 12–40mm đúng thì FAQ cần sửa đồng bộ (ngoài phạm vi gói này).
2. **Trang ghép FC-1030H:** title/H1/FAQ đều nói ghép dày **80mm**, bảng thông số ghi kích thước làm
   việc **2500x1300x8-70mm**. Meta mới tránh claim độ dày. Anh xác nhận 70 hay 80mm; nếu 80mm đúng
   và muốn đưa vào meta, em soạn lại bản có "ghép dày 80mm" vẫn trong 150–160 ký tự; nếu 70mm đúng
   thì title/H1/FAQ cũng cần sửa đồng bộ.
3. Claim "ghép mau khô hơn 30–40%" lấy nguyên văn mô tả trên trang — anh xác nhận còn đúng để giữ
   trong meta.
4. Có áp meta title tùy chọn ở cả 2 trang hay chỉ sửa meta description như kế hoạch gốc?
