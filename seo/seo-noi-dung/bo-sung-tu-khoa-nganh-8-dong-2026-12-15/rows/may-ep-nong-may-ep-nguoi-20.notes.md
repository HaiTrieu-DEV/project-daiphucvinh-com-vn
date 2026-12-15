# Bổ sung lớp từ khóa ngành — may-ep-nong-may-ep-nguoi-20

File: `may-ep-nong-may-ep-nguoi-20.csv` (18 cột, 1 dòng dữ liệu, UTF-8 không BOM)

## Số đếm trước / sau (văn bản hiển thị trong ContentNew)

| Chỉ số | Trước | Sau |
|---|---|---|
| Cụm "chế biến gỗ" | 3 lần | 6 lần |
| Số từ | 2.458 | 2.469 |
| FAQ hiển thị / SchemaNew | 8 / 8, khớp 1:1 | 8 / 8, khớp 1:1 |
| MetaDescription | 155 ký tự | 155 ký tự (không đổi) |
| Inline style (`style=`) | 0 | 0 |
| TOC anchor / H2 có id | 6 / 7, khớp, không trùng | 6 / 7, khớp, không trùng (không đổi) |

Cột "Số từ biên tập hiện tại" đã cập nhật: 2458 → 2469.

## Vị trí đã sửa (3 chỗ, đều viết lại câu cho mượt)

1. **Mở đầu (Giới thiệu chung):** "…cùng cách chọn theo vật liệu và sản lượng của xưởng." → "…cùng cách chọn theo vật liệu và sản lượng của **xưởng chế biến gỗ**."
2. **Khối trả lời đầu H2 "Ứng dụng của máy ép nguội thủy lực":** "ép veneer, laminate lên MDF, HDF, plywood trong ngành nội thất…" → "ép veneer, laminate lên MDF, HDF, plywood trong **dây chuyền chế biến gỗ** làm nội thất…", đồng thời rút gọn vế sau ("trước khi chuyển sang ép nóng nhằm" → "trước khi ép nóng để") để khối trả lời giữ 59 từ (trong ngưỡng 40–60; bản gốc 56 từ).
3. **FAQ "Máy ép nhiệt và máy ép nguội khác nhau thế nào, xưởng nên chọn loại nào?":** "Nhiều xưởng kết hợp cả hai trong cùng dây chuyền." → "Nhiều **xưởng chế biến gỗ** kết hợp cả hai trong cùng dây chuyền dán veneer." — đã đồng bộ nguyên văn sang SchemaNew.

Ba lần cụm ngành có sẵn giữ nguyên: "ngành máy chế biến gỗ" (mở đầu), "lĩnh vực máy chế biến gỗ" (mục Đại Phúc Vinh CNC), "Máy chế biến gỗ Đại Phúc Vinh cung cấp…" (trước token [THAM_KHAO_PRODUCT]).

## Cổng giữ nguyên

- FAQ hiển thị == SchemaNew: 8/8, khớp từng câu hỏi/câu trả lời (kiểm bằng script trích xuất sau khi ghi).
- MetaDescription không đổi (155 ký tự).
- TOC anchor khớp H2, không gãy/trùng; không thêm/xóa H2, không đổi id.
- 0 inline style; bảng thông số không đổi (hash bảng trước/sau trùng nhau); các cột khác ngoài ContentNew, SchemaNew và "Số từ biên tập hiện tại" không đổi.

## Rà soát dấu hiệu văn phong AI (15/12/2026)

- Điểm AI: **15,1 → 4,0** (ngưỡng WARN 10; mục tiêu <7 đạt). Thành phần còn lại toàn bộ từ gạch dài (12 lần, giữ nguyên — không cần viết lại vì điểm đã dưới mục tiêu); từ sáo 0, đối lập phủ định 0, gán nguồn mơ hồ 0.
- In đậm: **52 → 22 thẻ** (21,1 → 9,0/1.000 từ, dưới ngưỡng mềm 10/1.000 từ). Gỡ 30 thẻ cơ học: in đậm lồng trong heading H2/H3 (4), cụm từ khóa/thương hiệu trong văn xuôi mở đầu và mục Đại Phúc Vinh CNC, nhãn "Trong bài viết này:", thẻ thứ hai trong cùng một mục danh sách (pittông đặc, máy ép thủy lực cao tần, nhiệt độ ép), toàn bộ in đậm cụm lợi ích/ứng dụng (ép sơ bộ, tăng độ kết dính, vận hành dễ, bảo trì thấp…), danh sách 4 dòng máy và cụm CTA ở mục cuối.
- Giữ 22 thẻ thật sự giúp quét bài: từ khóa chính trong link mở đầu; hai dòng máy ép nóng/ép nguội thủy lực; nhãn đầu mục cấu tạo (khung thép, dầm, xi lanh, bàn ép, PLC), hai dòng máy phổ biến; 6 nhãn checklist chọn máy (nhóm máy, khổ bàn ép, kiểm soát nhiệt, giữ áp, chuẩn bị bề mặt cốt, hậu mãi); 5 nhãn lưu ý vận hành; mốc năng suất 20–30%.
- Giữ nguyên chữ 100% (chỉ gỡ thẻ `<strong>`, văn bản hiển thị trước/sau trùng khớp từng ký tự), số từ theo checker 2.469 → 2.454 (chữ hiển thị không đổi; chênh lệch do gỡ thẻ `<strong>` khiến dấu câu đứng riêng không còn bị đếm thành từ khi trích text), cột "Số từ biên tập hiện tại" cập nhật 2469 → 2454; không đổi thông số, meta, TOC anchor, bảng, CTA; FAQ/SchemaNew không chạm tới (8/8 khớp). Đã đồng bộ: CSV rows này, dòng tương ứng trong `8-dong-da-bo-sung.csv`, và zip `dm-may-ep-nong-may-ep-nguoi-20-lam-moi-2026-12-07.zip` (CSV + preview chứa ContentNew mới đúng 1 lần + brief ghi chú rà soát).
