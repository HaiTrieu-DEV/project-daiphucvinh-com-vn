# Hồ sơ kiến thức dòng máy — daiphucvinh.com.vn

Thư mục này chứa **hồ sơ kiến thức theo dòng máy** của site daiphucvinh.com.vn: dữ kiện thật đã tích lũy về từng dòng máy (cây danh mục, phân loại, thuật ngữ, dữ kiện đã xác nhận, lỗi dữ liệu trang sản phẩm đã biết, bản đồ từ khóa, liên kết nội bộ chuẩn, lịch sử đợt nội dung, điểm chờ xác nhận).

## Khi nào đọc

- **Trước khi viết bất kỳ nội dung nào về một dòng máy** (danh mục, sản phẩm, bài tin, bài video, FAQ, meta): đọc hồ sơ của dòng máy đó trước, rồi mới viết. Hồ sơ là nơi tra nhanh để không viết sai bản chất máy, không lặp lại lỗi dữ liệu đã biết, không khẳng định điều chưa được xác nhận.
- Khi phân tích danh mục, gán từ khóa, đề xuất cây danh mục hoặc kiểm kê sản phẩm của dòng máy.
- Khi nghiệm thu nội dung live của dòng máy, để đối chiếu dữ kiện trong bài với dữ kiện đã xác nhận.

## Khi nào cập nhật

Cập nhật hồ sơ ngay sau mỗi sự kiện sau, không để dồn:

1. **Sau mỗi đợt nội dung** về dòng máy (viết mới, viết lại, bổ sung FAQ/bảng thông số): ghi vào mục "Lịch sử đợt nội dung" — ngày, phạm vi, trạng thái (đã nghiệm thu gói / đã đăng live / chờ thi công).
2. **Sau mỗi lần nghiệm thu live**: ghi kết quả nghiệm thu (lưới sản phẩm thực tế, link chéo, 301 nếu có) và mọi chênh lệch so với hồ sơ.
3. **Khi có dữ kiện mới được xác nhận** (Hải Triều chốt, kỹ thuật xác nhận, kiểm chứng trực tiếp trên trang sản phẩm/live): ghi vào bảng "Dữ kiện đã xác nhận" kèm ngày + người xác nhận + nguồn; đồng thời gỡ điểm tương ứng khỏi mục "Điểm chờ xác nhận".
4. **Khi phát hiện lỗi dữ liệu trang sản phẩm** (thông số mâu thuẫn, trùng mã, sai đơn vị): ghi vào mục "Lỗi dữ liệu trang sản phẩm đã biết" để nội dung sau không trích lại số sai; khi lỗi đã được sửa ở nguồn, ghi ngày sửa thay vì xóa dấu vết.

## Quy ước ghi dữ kiện đã xác nhận

- Mỗi dữ kiện đã xác nhận ghi đủ bốn cột: **dữ kiện | ngày xác nhận | người xác nhận | nguồn** (brief, báo cáo phân tích, trang sản phẩm đã kiểm chứng, chốt trong trao đổi…).
- Chỉ ghi vào bảng này dữ kiện có nguồn kiểm chứng được. Điều chưa chắc ghi ở mục "Điểm chờ xác nhận" với nhãn **"chờ xác nhận"** — không suy đoán, không bịa thông số/giá/số liệu.
- Khi một chốt mới thay thế chốt cũ, ghi chốt mới kèm ngày và ghi rõ chốt cũ đã bị thay thế (giữ lịch sử, không xóa âm thầm), để người sau không dùng lại quy ước cũ.
- Số liệu lưới sản phẩm/bảng thông số ghi kèm mốc thời gian đo (ngày crawl/kiểm kê) vì lưới thay đổi theo thời gian.

## Ranh giới với chuẩn viết ở repo trung tâm

- **Repo trung tâm `seo-knowledge-base` giữ "cách làm"**: chuẩn trình bày, chuẩn cấu trúc bài, quy tắc FAQ/schema/meta, phương pháp phân tích — áp dụng cho mọi site.
- **Hồ sơ trong thư mục này giữ "dữ kiện của site này"**: cây danh mục, sản phẩm, thông số, chốt riêng của daiphucvinh.com.vn. Không chép văn bản chuẩn từ repo trung tâm vào hồ sơ; khi cần chuẩn viết, dẫn chiếu sang repo trung tâm.
- Ngược lại, dữ kiện riêng của dòng máy trên site này không ghi vào repo trung tâm.

## Danh sách hồ sơ

| File | Nội dung |
|---|---|
| `00-mau-ho-so-dong-may.md` | Mẫu hồ sơ dùng cho mọi dòng máy (có hướng dẫn điền trong từng mục) |
| `ho-so-may-cha-nham.md` | Hồ sơ dòng máy chà nhám — lập 15/12/2026 từ đợt phân tích + chuẩn hóa danh mục 14–15/12/2026 |

Khi lập hồ sơ cho dòng máy mới: sao chép `00-mau-ho-so-dong-may.md`, đổi tên thành `ho-so-<dong-may>.md`, điền từ dữ kiện thật và bổ sung một dòng vào bảng trên.
