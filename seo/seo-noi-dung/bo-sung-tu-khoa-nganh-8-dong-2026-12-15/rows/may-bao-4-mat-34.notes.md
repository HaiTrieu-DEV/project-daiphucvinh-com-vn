# Bổ sung lớp từ khóa ngành — máy bào 4 mặt (may-bao-4-mat-34)

Ngày: 15/12/2026. File sửa: `may-bao-4-mat-34.csv` (chỉ sửa `ContentNew`, `SchemaNew` để đồng bộ FAQ, và cột `Số từ biên tập hiện tại`; UTF-8 không BOM).

## Vị trí đã sửa (3 câu viết lại, không chèn cụm trơ)

1. **Mục ứng dụng — H2 "Cách chọn máy bào 4 mặt theo sản phẩm và quy mô xưởng" > H3 "Xưởng ván sàn":**
   "Cần máy có trục xẻ rãnh âm dương chính xác…" → "Với **nhà máy chế biến gỗ** sản xuất ván sàn, máy cần có trục xẻ rãnh âm dương chính xác…"
2. **H2 "Máy bào 4 mặt trong dây chuyền gỗ tự nhiên" (đoạn 2, sau khối trả lời đầu H2):**
   "…xưởng có dây chuyền ván ghép thanh và sản phẩm gỗ tự nhiên khép kín" → "…xưởng có **dây chuyền chế biến gỗ** khép kín cho ván ghép thanh và sản phẩm gỗ tự nhiên".
3. **FAQ câu 3 "Phôi đầu vào cho máy bào 4 mặt cần chuẩn bị thế nào?" (đáp án):**
   "Xưởng nên bố trí máy cưa rong ripsaw ngay trước máy bào 4 mặt trong dây chuyền." → "**Xưởng chế biến gỗ** nên bố trí máy cưa rong ripsaw ngay trước máy bào 4 mặt trong dây chuyền." — đã đồng bộ nguyên văn câu này sang `SchemaNew`.

Ba lần có sẵn giữ nguyên: mở đầu "hệ thống máy chế biến gỗ cho gỗ tự nhiên"; H2 "Vì sao mua…" có 2 lần "ngành máy chế biến gỗ" (khối trả lời đầu H2 + đoạn chi tiết).

## Số đếm trước → sau (đếm lại bằng Python trên văn bản hiển thị của ContentNew)

| Chỉ số | Trước | Sau |
|---|---|---|
| Cụm "chế biến gỗ" (văn bản hiển thị) | 3 | **6** |
| Số từ bài | 3.638 | **3.655** (+17) |
| Cột "Số từ biên tập hiện tại" | 3638 | 3655 |
| FAQ hiển thị / SchemaNew | 8 / 8, khớp 1:1 | 8 / 8, khớp 1:1 từng câu hỏi + đáp án |
| MetaDescription | 154 ký tự | 154 ký tự, không đổi |
| Inline style (`style=`) | 0 | 0 |
| TOC anchor / H2 có id | 12 / 13 (H2 tiêu đề bài không nằm trong TOC) | 12 / 13, 0 gãy, 0 trùng |

## Cổng giữ nguyên (kiểm bằng script trước/sau)

- Không thêm/xóa/đổi H2–H3 hay `id`; TOC anchor khớp, không gãy/trùng.
- 4 bảng (thông số/sản phẩm/so sánh) nguyên văn, không đổi.
- Khối trả lời đầu mỗi H2 không bị sửa (cả 3 vị trí sửa đều nằm ngoài khối đầu H2).
- MetaDescription không đổi; các cột còn lại ngoài 3 cột nêu trên không đổi.
