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
