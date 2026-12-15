# Bổ sung lớp từ khóa ngành — máy bào 2 mặt (may-bao-2-mat-33)

Ngày sửa: 15/12/2026. File: `may-bao-2-mat-33.csv` (18 cột, 1 dòng dữ liệu, UTF-8 không BOM).
Chỉ sửa `ContentNew`, `SchemaNew` (đồng bộ FAQ) và cột "Số từ biên tập hiện tại".

## Số đếm trước → sau

| Chỉ số | Trước | Sau |
|---|---|---|
| Cụm "chế biến gỗ" trong văn bản hiển thị | 2 lần | 6 lần |
| Số từ (văn bản hiển thị, bóc thẻ HTML) | 3.337 | 3.354 |
| FAQ hiển thị / SchemaNew | 8 / 8, khớp 1:1 | 8 / 8, khớp 1:1 |
| MetaDescription | 152 ký tự | 152 ký tự (không đổi) |

## Vị trí đã sửa (4 chỗ thêm biến thể tự nhiên)

1. **Mở đầu** (đoạn đầu bài): "Trong quy trình sơ chế gỗ tự nhiên, sau khi gỗ xẻ được cưa rong thành thanh…" → "Trong khâu sơ chế của **dây chuyền chế biến gỗ**, sau khi gỗ xẻ tự nhiên được cưa rong thành thanh…"
2. **Mục "Ứng dụng thực tế của máy bào 2 mặt theo loại xưởng"** (cuối đoạn triển khai, không chạm khối trả lời đầu H2): "Trong mọi trường hợp, máy phát huy hiệu quả cao nhất khi phôi đầu vào…" → "Với mọi mô hình **xưởng chế biến gỗ** trên, máy phát huy hiệu quả cao nhất khi phôi đầu vào…"
3. **Mục "Vị trí của máy bào 2 mặt trong dây chuyền sản xuất"** (câu bố trí mặt bằng): "Khi bố trí mặt bằng, nên đặt máy bào 2 mặt trên cùng trục luồng phôi…" → "Khi bố trí mặt bằng **nhà máy chế biến gỗ**, nên đặt máy bào 2 mặt trên cùng trục luồng phôi…"
4. **FAQ câu 3** ("Nên chọn máy bào 2 mặt trục dao thẳng hay dao xoắn?"): "…phù hợp đa số xưởng." → "…phù hợp đa số **xưởng chế biến gỗ**." — đã đồng bộ nguyên văn sang SchemaNew.

Hai lần có sẵn giữ nguyên: "máy chế biến gỗ" (anchor link `/san-pham/` ở mở đầu — vẫn là link đầu ngành duy nhất) và "ngành máy chế biến gỗ" (mục "Vì sao mua máy bào 2 mặt tại Đại Phúc Vinh CNC?").

## Cổng giữ nguyên (đếm lại bằng Python sau khi ghi file)

- FAQ hiển thị == SchemaNew: 8 == 8, khớp từng câu hỏi/câu trả lời.
- MetaDescription không đổi: 152 ký tự.
- TOC anchor: 12 link khớp đúng 12 `id` H2, không gãy, không trùng; không thêm/xóa/đổi H2 hay `id` (13 H2 gồm tiêu đề bài).
- Inline style: 0.
- Bảng thông số `fv-spec` không đổi (đối chiếu nguyên văn trước/sau khi sửa).
- Khối trả lời đầu mỗi H2 không bị phá: các sửa đổi nằm ở mở đầu bài, cuối đoạn triển khai ứng dụng, câu bố trí mặt bằng và FAQ.
- CSV: 18 cột, 1 dòng dữ liệu, UTF-8 không BOM; cột "Số từ biên tập hiện tại" cập nhật 3354.
