# Bổ sung lớp từ khóa ngành — Máy chế biến gỗ CNC (may-che-bien-go-cnc.csv)

Ngày sửa: 15/12/2026. File: `may-che-bien-go-cnc.csv` (18 cột plan v5, 1 dòng dữ liệu). Chỉ sửa `ContentNew`, `SchemaNew` (đồng bộ FAQ) và cột `Số từ biên tập hiện tại`; ghi bằng Python csv, UTF-8 không BOM. Cách đếm cụm ngành: văn bản hiển thị trong `ContentNew` (bóc thẻ HTML, không tính `title`/`alt`/URL).

## Số đếm trước / sau

| Chỉ số | Trước | Sau |
|---|---|---|
| Cụm "chế biến gỗ" (hiển thị) | 3 | **7** |
| — máy chế biến gỗ | 3 | 3 |
| — ngành chế biến gỗ | 0 | 1 |
| — xưởng chế biến gỗ | 0 | 2 |
| — dây chuyền chế biến gỗ | 0 | 1 |
| — nhà máy chế biến gỗ | 0 | 0 |
| Số từ `ContentNew` (= cột "Số từ biên tập hiện tại") | 3.209 | **3.225** (+16) |
| FAQ hiển thị / SchemaNew | 8 / 8, khớp 1:1 | 8 / 8, khớp 1:1 |
| MetaDescription | 157 ký tự | 157 ký tự (không đổi) |

Ba lần có sẵn (giữ nguyên): anchor "máy chế biến gỗ" ở đoạn mở đầu; "ngành máy chế biến gỗ từ năm 2008" ở mục "Vì sao mua…"; cùng câu đó trong FAQ 7.

## Vị trí đã sửa (4 chỗ, viết lại câu cho mượt)

1. **Mở đầu** (đoạn 2, sau khối trả lời đầu bài): "Mua nhầm dòng CNC là sai lầm đầu tư tốn kém nhất của xưởng vừa và nhỏ" → "…của **các xưởng chế biến gỗ** vừa và nhỏ".
2. **Mục ứng dụng — H3 "Máy CNC nesting — chuyên cắt ván nội thất"**: "đây là thiết bị trung tâm của dây chuyền, thay thế đồng thời cưa cắt ván…" → "đây là thiết bị trung tâm của **dây chuyền chế biến gỗ**, thay thế…". Ngữ cảnh đi kèm đúng sự thật: xưởng nội thất ván MDF, HDF, melamine ngay trước đó.
3. **CTA giữa bài** (hộp `fv-faq-cta` sau mục "Nên bắt đầu từ dòng máy CNC gỗ nào?"): "Chưa rõ xưởng mình nên bắt đầu từ dòng CNC nào?" → "Chưa rõ **xưởng chế biến gỗ của mình** nên bắt đầu từ dòng CNC nào?".
4. **FAQ 6 "Máy CNC gỗ là gì?"**: câu kết đáp án "…năng suất vượt trội so với máy truyền thống." → "…so với máy truyền thống **trong ngành chế biến gỗ**." Đã đồng bộ nguyên văn sang `SchemaNew` (cùng câu hỏi/câu trả lời).

Không thêm link mới; không chèn cụm trơ trọi — cả 4 chỗ đều là viết lại câu sẵn có trong ngữ cảnh thật của bài CNC gỗ.

## Cổng giữ nguyên (đã tự đếm/kiểm lại sau khi ghi file)

- FAQ hiển thị == SchemaNew: 8 câu, khớp từng câu hỏi/câu trả lời (parse JSON schema đối chiếu với HTML FAQ).
- MetaDescription không đổi: 157 ký tự.
- TOC anchor: 9 link `.fv-toc` khớp 9/9 `id` H2 mục (10 H2 gồm tiêu đề bài), không gãy, không trùng `id`; không thêm/xóa H2, không đổi `id`/tiêu đề heading nào.
- 0 inline style (`style=` = 0).
- Bảng không đổi: 2 bảng (bảng đối chiếu + bảng `fv-spec`) giữ nguyên nguyên văn trước/sau.
- Khối trả lời đầu mỗi H2 không bị chạm: cả 4 chỗ sửa nằm ngoài đoạn đầu của các mục H2 (đoạn mở đầu thứ hai, đoạn H3 nesting, CTA, đáp án FAQ).
- Các cột còn lại của CSV không đổi; file vẫn 18 cột, 1 dòng, UTF-8 không BOM.

## Ghi chú ngoài phạm vi (không tự sửa)

Bài vốn đã có 2 anchor link "máy chế biến gỗ" → `/san-pham/` (mở đầu + mục "Vì sao mua…"), trong khi chuẩn lớp từ khóa ngành (mục 8) ghi anchor đầu ngành tối đa 1 link/bài. Giữ nguyên theo phạm vi đợt này (chỉ bổ sung ngữ cảnh ngành, không gỡ link sẵn có); cần quyết định riêng nếu muốn đưa về 1 anchor.
