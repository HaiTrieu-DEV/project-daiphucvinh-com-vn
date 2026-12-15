# Bổ sung lớp từ khóa ngành — máy cưa panel saw (may-cua-panel-saw-27)

Ngày: 2026-12-15. File sửa: `may-cua-panel-saw-27.csv` (chỉ ContentNew, SchemaNew đồng bộ FAQ, cột "Số từ biên tập hiện tại").

## Số đếm trước / sau

| Chỉ số | Trước | Sau |
|---|---|---|
| Cụm "chế biến gỗ" trong văn bản hiển thị (ContentNew) | 2 | 6 |
| Số từ biên tập (văn bản hiển thị ContentNew) | 2.803 | 2.815 |
| FAQ hiển thị / SchemaNew | 8 / 8 | 8 / 8, khớp từng câu hỏi/câu trả lời |
| MetaDescription | 153 ký tự | 153 ký tự, không đổi |

## Vị trí đã sửa (4 chỗ thêm cụm ngành, dạng biến thể tự nhiên)

1. **Mở đầu / khối trả lời H2 "Máy cưa panel saw là gì?"** — "khâu cắt phôi chủ lực của xưởng nội thất ván công nghiệp sản lượng lớn" → "khâu cắt phôi chủ lực của **xưởng chế biến gỗ** sản xuất nội thất ván công nghiệp sản lượng lớn".
2. **Mục ứng dụng (đoạn giới thiệu dưới H2 đầu)** — "ngày càng trở nên phổ biến được sử dụng rộng rãi trong sản xuất nội thất dùng để cắt ván công nghiệp, MFC, MDF…" → "ngày càng phổ biến trong **ngành chế biến gỗ** ở khâu sản xuất nội thất ván, dùng để cắt ván công nghiệp, MFC, MDF…".
3. **CTA giữa bài** — "Muốn tính đúng cấu hình theo sản lượng thật của nhà máy mình?" → "…của **nhà máy chế biến gỗ** của mình?".
4. **FAQ "Xưởng nên đầu tư máy cưa panel saw hay máy CNC nesting?"** — "Hai dòng máy bổ trợ nhau trong dây chuyền hơn là thay thế nhau" → "…trong **dây chuyền chế biến gỗ** hơn là thay thế nhau"; đã đồng bộ nguyên văn sang SchemaNew.

2 lần có sẵn được giữ nguyên: "Máy chế biến gỗ đa năng" (mục báo giá) và "máy chế biến gỗ do Đại Phúc Vinh CNC phân phối được bảo hành 12 tháng" (FAQ bảo hành).

## Cổng giữ nguyên (tự đếm/kiểm bằng Python sau khi ghi)

- FAQ hiển thị == SchemaNew: 8/8 câu hỏi và 8/8 câu trả lời khớp nguyên văn.
- MetaDescription không đổi (153 ký tự); mọi cột khác ngoài ContentNew/SchemaNew/số từ không đổi.
- TOC anchor: 5 link `.fv-toc` khớp 5 id H2 tương ứng, không gãy/trùng; không thêm/xóa H2, không đổi id (6 H2 như cũ).
- 0 inline style (`style=` = 0).
- Bảng thông số (1 bảng) không đổi nguyên văn; không sửa bảng sản phẩm.
- Khối trả lời đầu H2 không bị phá: chỉ viết lại cụm cuối câu mở đầu, ý trả lời trực tiếp giữ nguyên.
- CSV UTF-8 không BOM, 18 cột, 1 dòng dữ liệu.
