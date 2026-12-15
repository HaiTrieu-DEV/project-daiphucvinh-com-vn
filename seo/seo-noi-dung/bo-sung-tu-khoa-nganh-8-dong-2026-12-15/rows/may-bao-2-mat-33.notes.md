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

## Rà soát giảm dấu hiệu văn phong AI — 15/12/2026

Vấn đề: điểm AI baseline 9,1 (ngưỡng WARN 10), gạch dài — 21 lần trong ContentNew, từ sáo "vượt trội" 1 lần.

Cách sửa: viết lại 19 câu gạch dài chèn giải thích bằng tách câu, dấu phẩy, ngoặc đơn hoặc hai chấm (mở đầu, nguyên lý con lăn/dao xoắn, cấu hình WM-450ARD, câu dẫn + chú thích video, 2 chú thích ảnh bàn giao, ứng dụng theo loại xưởng, tiêu chí chọn khổ/hút bụi, so sánh bào cuốn, checklist khổ bào, lỗi sụt đầu/trượt phôi và 2 câu FAQ). "Năng suất vượt trội" đổi thành "năng suất cao hơn hẳn". Gạch dài ở ShortContentNew cũng đổi thành dấu phẩy. Giữ 2 gạch dài: tiêu đề H2 đầu (khớp MetaTitle) và CTA cuối FAQ (nguyên mẫu, không đổi CTA).

Không đổi: thông số/bảng fv-spec, MetaTitle/MetaKeyword/MetaDescription (152 ký tự), TOC anchor 12/12, CTA, cấu trúc H2. Sửa chữ 2 câu FAQ đã đồng bộ nguyên văn sang SchemaNew (8/8 khớp). Cụm "chế biến gỗ" giữ 6 lần trong văn bản hiển thị.

Kết quả kiểm chứng (`kiem-tra-goi-danh-muc.py`): 0 FAIL, 9 PASS, 1 WARN (khối trả lời đầu H2 dài sẵn theo cấu trúc bài, chấp nhận như brief giao). Điểm AI 9,1 → 0,0; gạch dài 21 → 2; từ sáo 1 → 0; in đậm 27 thẻ (8,1/1.000 từ, không đổi); số từ 3.354 → 3.350 (cột "Số từ biên tập hiện tại" cập nhật 3350). Đã đồng bộ dòng tương ứng trong `8-dong-da-bo-sung.csv` và gói zip `dm-may-bao-2-mat-33-lam-moi-2026-12-07.zip` (CSV + preview HTML chứa ContentNew mới đúng 1 lần + brief).
