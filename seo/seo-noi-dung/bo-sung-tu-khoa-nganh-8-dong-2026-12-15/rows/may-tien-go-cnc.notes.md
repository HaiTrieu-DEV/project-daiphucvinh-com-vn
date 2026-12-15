# Bổ sung lớp từ khóa ngành — máy tiện gỗ CNC

- File: `may-tien-go-cnc.csv` (daiphucvinh.com.vn/san-pham/may-tien-go-cnc/)
- Cụm "chế biến gỗ" trong văn bản hiển thị (bỏ thẻ HTML): **2 → 6 lần** (mục tiêu 5–6; chuẩn ngành 4–8 lần/bài, dạng biến thể tự nhiên).
- Số từ hiển thị: **2.412 → 2.443 từ** (+31); cột "Số từ biên tập hiện tại" đã cập nhật thành 2443.
- Chỉ sửa `ContentNew`, đồng bộ 1 câu trả lời trong `SchemaNew` (FAQ 1) và cột số từ. Không sửa cột/file nào khác.

## Vị trí đã sửa (4 chỗ thêm cụm ngành)

1. **Mở đầu bài** (đoạn đầu sau H2 tiêu đề): "Trước đây khi chưa có công nghệ cnc thợ thủ công muốn gia công cắt gọt 1 khối hình trụ để làm chân bàn ghế…" → "Trong **ngành chế biến gỗ**, trước đây khi chưa có công nghệ CNC, thợ thủ công muốn gia công cắt gọt 1 khối hình trụ để làm chân bàn ghế…"
2. **Mục ứng dụng** (H2 "Máy tiện gỗ cnc là gì?", đoạn thứ hai — không chạm khối trả lời đầu H2): "Thường dùng để trang trí chân bàn, chân tủ, lục bình, chân cầu thang… giúp sản phẩm bắt mắt hơn." → "Tại **xưởng chế biến gỗ**, máy thường dùng để tiện trang trí chân bàn, chân tủ, lục bình, trụ cầu thang và đồ gỗ mỹ nghệ, giúp sản phẩm bắt mắt hơn."
3. **CTA giữa bài** (hộp `fv-faq-cta` sau mục Ưu điểm): "…báo giá chi tiết theo từng model phù hợp, tránh đầu tư thừa cấu hình." → "…báo giá chi tiết theo từng model phù hợp với **dây chuyền chế biến gỗ** của xưởng, tránh đầu tư thừa cấu hình."
4. **FAQ 1** ("Máy tiện gỗ CNC gia công được những sản phẩm nào?"): "Máy tiện gỗ CNC chuyên gia công các sản phẩm có dạng khối trụ tròn như: chân bàn ghế, chân tủ, lục bình, trụ cầu thang, tay nắm gỗ và các chi tiết trang trí nội thất." → "Máy tiện gỗ CNC là dòng **máy chế biến gỗ** chuyên gia công các sản phẩm có dạng khối trụ tròn như: chân bàn ghế, chân tủ, lục bình, trụ cầu thang, tay nắm gỗ và các chi tiết trang trí nội thất." — đã đồng bộ nguyên văn sang `SchemaNew`.

Hai lần có sẵn giữ nguyên: đoạn showroom ("các loại máy chế biến gỗ nói chung…") và câu hỏi FAQ 6 ("khi mua máy chế biến gỗ tại Công ty TNHH Đại Phúc Vinh…"). Tổng 6 lần với biến thể: ngành / xưởng / dây chuyền / máy (×3). Trường ngữ nghĩa đi kèm đúng máy tiện: chân bàn ghế, trụ cầu thang, đồ gỗ mỹ nghệ, lục bình, tay nắm gỗ.

## Tự kiểm sau sửa (đếm lại bằng Python từ file trên đĩa)

- CSV: 18 cột, 1 dòng dữ liệu, UTF-8 không BOM.
- Cụm "chế biến gỗ": 6 lần trong văn bản hiển thị; số từ 2.443, khớp cột số từ.
- FAQ hiển thị 8 câu == SchemaNew 8 câu, khớp từng câu hỏi và câu trả lời.
- MetaDescription không đổi: 158 ký tự.
- TOC anchor: 6 link khớp đúng thứ tự 6 `id` H2, không gãy, không trùng; không thêm/xóa/đổi H2 hay `id`.
- Inline style: 0.
- Bảng thông số `fv-spec` không đổi (1 bảng, 6 hàng hạng mục; đối chiếu nguyên văn trước/sau trong script sửa).
- Khối trả lời đầu mỗi H2 không bị phá: chỉ đoạn mở đầu sau H2 tiêu đề dài thêm 5 từ (52 → 57 từ, vẫn trong khoảng 40–60); các đoạn đầu H2 còn lại không chạm.
