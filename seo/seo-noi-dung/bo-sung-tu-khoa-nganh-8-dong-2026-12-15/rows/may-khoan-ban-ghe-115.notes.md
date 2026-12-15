# Bổ sung lớp từ khóa ngành — máy khoan bàn ghế (may-khoan-ban-ghe-115)

Ngày: 15/12/2026. File sửa: `may-khoan-ban-ghe-115.csv` (chỉ `ContentNew`, `SchemaNew` đồng bộ FAQ, cột "Số từ biên tập hiện tại").

## Số đếm trước / sau (văn bản hiển thị trong ContentNew, bỏ thẻ HTML)

| Chỉ số | Trước | Sau |
|---|---|---|
| Cụm "chế biến gỗ" | 2 lần | 7 lần |
| Số từ | 4.301 | 4.326 (+25) |
| FAQ hiển thị == SchemaNew | 8 == 8 | 8 == 8 (khớp từng câu hỏi/câu trả lời) |
| MetaDescription | 155 ký tự | 155 ký tự, không đổi |
| Inline style (`style=`) | 0 | 0 |
| H2 / link TOC | 14 H2 / 13 link TOC | không đổi, mọi link TOC khớp id H2, không trùng id |
| Bảng (thông số + cấu hình) | 2 bảng | không đổi (đối chiếu nguyên văn) |
| Khối trả lời đầu mỗi H2 | — | không đổi (13 khối `<p>` đầu sau H2 đối chiếu nguyên văn) |

2 lần có sẵn đều ở mục "Vì Sao Mua Máy Khoan Bàn Ghế Tại Đại Phúc Vinh CNC?" ("ngành máy chế biến gỗ", khối trả lời + đoạn thân) — giữ nguyên.

## Vị trí đã sửa (5 chỗ, viết lại câu cho mượt)

1. **Mở đầu** (mục "Máy Khoan Bàn Ghế Là Gì…", đoạn thân sau TOC): "khâu khoan — vốn là điểm nghẽn của xưởng ghế —" → "khâu khoan — vốn là điểm nghẽn của **xưởng chế biến gỗ chuyên ghế** —".
2. **Ứng dụng** (mục "Ứng Dụng Thực Tế…", đoạn 2): "Xưởng ghế xuất khẩu là đối tượng hưởng lợi rõ nhất" → "**Nhà máy chế biến gỗ làm ghế xuất khẩu** là đối tượng hưởng lợi rõ nhất".
3. **CTA giữa bài** (mục "Cách Chọn…", hộp CTA): "sản lượng ghế mỗi ngày — Đại Phúc Vinh CNC sẽ tư vấn" → "sản lượng ghế mỗi ngày **của xưởng chế biến gỗ** — Đại Phúc Vinh CNC sẽ tư vấn".
4. **Dây chuyền** (mục "Vị Trí Của Máy Khoan Bàn Ghế Trong Dây Chuyền Sản Xuất", đoạn thân — không chạm khối trả lời đầu H2): "Trong dây chuyền bàn ghế gỗ tự nhiên, máy khoan bàn ghế đứng sau khâu định hình chi tiết (tiện, phay, chuốt)…" → "Trong **dây chuyền chế biến gỗ** làm bàn ghế gỗ tự nhiên, máy khoan bàn ghế đứng sau khâu định hình chi tiết (tiện, phay, chuốt)…".
5. **FAQ** (câu "Máy khoan bàn ghế có khoan được bàn và giường không?", câu cuối đáp án): "máy phục vụ được nhiều dòng sản phẩm trong cùng xưởng." → "máy phục vụ được nhiều dòng sản phẩm **đồ gỗ nội thất** trong cùng **xưởng chế biến gỗ**." — đồng bộ nguyên văn sang `SchemaNew`.

Biến thể dùng: xưởng chế biến gỗ (×3 mới), nhà máy chế biến gỗ, dây chuyền chế biến gỗ; cộng 2 lần "ngành máy chế biến gỗ" có sẵn. Trường ngữ nghĩa đi kèm đúng sự thật với máy khoan bàn ghế (bàn ghế gỗ tự nhiên, đồ gỗ nội thất, xưởng sản xuất bàn ghế).

## Kiểm chứng

Đếm lại bằng Python sau khi ghi (đọc lại CSV, UTF-8 không BOM): cụm ngành 7 lần, 4.326 từ khớp cột "Số từ biên tập hiện tại"; 8/8 câu hỏi + đáp án trong SchemaNew xuất hiện nguyên văn trong văn bản hiển thị; MetaDescription không đổi; 0 inline style; id H2 và href TOC không đổi, không link gãy/trùng; 2 bảng nguyên văn; các cột khác ngoài 3 cột được phép sửa không đổi.
