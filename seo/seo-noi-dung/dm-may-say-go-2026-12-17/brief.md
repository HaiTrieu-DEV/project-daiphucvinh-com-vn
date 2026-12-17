# Brief gói danh mục Máy sấy gỗ — 17/12/2026

Hải Triều chốt tạo danh mục máy sấy gỗ, tách nhóm sấy khỏi hấp làm mềm gỗ và ép cong cao tần. Gói này là nội dung cho danh mục mới, chưa sửa live.

## Danh mục đề xuất

- Slug: `/san-pham/may-say-go/` (chưa live tại thời điểm viết gói).
- Danh mục cha: Máy chế biến gỗ, ngang cấp máy ép cong cao tần, máy hấp làm mềm gỗ và cảo lắp ráp khung cao tần. Không đặt làm con của hấp làm mềm gỗ vì sấy tách ẩm và hấp cấp hơi là hai công đoạn ngược nhau.
- Từ khóa chính: **máy sấy gỗ**. Phụ: **lò sấy gỗ**, **lò sấy gỗ cao tần**, **máy sấy gỗ cao tần** — cả bốn cụm có ở H2 định nghĩa, FAQ 1, MetaTitle/MetaKeyword/MetaDescription.

## Lưới 6 sản phẩm và cách chuyển trong CMS

| Model | Đang ở đâu | Chuyển về |
|---|---|---|
| WM-DR3J, WM-DR3-20K, WM-DR6-30K, WM-DR10J, WM-DR10-50K | Máy hấp làm mềm gỗ | Máy sấy gỗ |
| WM-DR10 (sấy gió nóng chân không) | Máy ép cong cao tần | Máy sấy gỗ |

Sau khi chuyển: hấp còn 8 SP trên lưới hiện tại (6 đúng gói + 2 uốn solid rời chờ về ép cong), ép cong còn 10 SP trước khi nhận lại 2 uốn solid. Thứ tự gợi ý: tạo danh mục sấy, chuyển 6 SP, dán nội dung gói này, rồi nghiệm thu live cả ba trang sấy/hấp/ép cong.

## Nội dung gói

- `dm-may-say-go.csv`: 18 cột format plan v5, 1 dòng, UTF-8 không BOM. Dán MetaTitle, MetaKeyword, MetaDescription, ShortContentNew, ContentNew, SchemaNew vào đúng trường CMS như các gói trước.
- `dm-may-say-go-preview.html`: preview chứa nguyên văn ContentNew.
- Bài 4.245 từ: định nghĩa bốn cách gọi, vì sao phải sấy, nguyên lý cao tần chân không và gió nóng, 6 model theo thể tích khoang 3/6/10m³, ứng dụng, quy trình xếp lò, cách chọn máy, bảng fv-spec, phân định sấy tách ẩm với hấp làm mềm cấp hơi (link `/san-pham/may-hap-lam-mem-go/`), ép cong (link `/san-pham/may-ep-cong-cao-tan/`) và sấy UV sơn (site chưa có danh mục sấy UV nên chỉ phân định bằng chữ, không link), lỗi thường gặp, FAQ 8 == schema, CTA giữa bài và cuối FAQ, token showroom 1 lần.
- Ảnh: 4 ảnh sản phẩm thật lấy từ trang chi tiết. Ảnh WM-DR3-20K và WM-DR6-30K trên trang sản phẩm trùng nhau byte-identical nên gói chỉ giữ ảnh WM-DR6-30K, tránh hai caption khác nhau trên cùng một ảnh; anh có ảnh riêng từng model thì bổ sung sau. WM-DR10 không chèn ảnh vì ảnh trên trang chi tiết hiện tại là ảnh máy ép cong, không phải máy sấy.

## Điểm chờ Hải Triều xác nhận

1. **Hai cặp trùng thông số**: WM-DR3J ≡ WM-DR3-20K (3m³, 20kW, mọi thông số giống nhau) và WM-DR10J ≡ WM-DR10-50K (10m³, bảng cùng ghi 30kW dù tên 50K). Bài trình bày trung thực theo model, không bịa khác biệt. Anh xác nhận đây là hai model khác nhau thật hay trùng trang sản phẩm để xử lý gộp/301 sau.
2. **Title tag WM-DR10** đang là của WM-BL3800 ("MÁY HẤP LÀM MỀM GỖ 3800MM..."), ảnh đại diện cũng là ảnh ép cong — sửa cả title và ảnh khi chuyển danh mục.
3. **WM-DR10 thiếu thông số**: trang sản phẩm chưa công bố thời gian sấy, điện năng, công suất gia nhiệt gió nóng. Bài ghi rõ chưa công bố, không suy đoán. Bổ sung được số thật thì em cập nhật bài và bảng fv-spec.
4. Slug cuối `/san-pham/may-say-go/` và vị trí menu cạnh ép cong/hấp mềm.

## Kiểm chứng

Script cổng `kiem-tra-goi-danh-muc.py`: 10 PASS, 0 WARN, 0 FAIL. FAQ hiển thị 8 == SchemaNew 8, meta description 159 ký tự, TOC 13/13, cụm ngành "chế biến gỗ" 6 lần, điểm dấu hiệu AI 0,0, 0 inline style. Thông số trong bài đối chiếu kiểm kê 24 SP và bảng thông số trang chi tiết; link sản phẩm và ảnh kiểm HTTP 200 (slug danh mục sấy chưa live là đúng dự kiến).
