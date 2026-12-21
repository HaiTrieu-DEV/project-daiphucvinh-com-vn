# Brief gói nâng cấp danh mục Máy cắt ván công nghiệp (ô) — 21/12/2026

Hải Triều yêu cầu 21/12/2026. Gói A trong cặp hai gói cắt ván; gói B là danh mục con máy cưa panel saw. Chưa sửa live, chưa push GitHub.

## Phân tuyến đã chốt

- Không tạo danh mục mới. Cây hiện hữu: Máy chế biến gỗ > Máy cắt ván công nghiệp (ô, lưới 63 SP) > Máy cưa panel saw (34 SP) + Máy cưa bàn trượt; CNC nesting ngang cấp ngoài ô.
- Từ khóa chính: **máy cắt ván công nghiệp**. Vai trang ô là phân loại ba dòng (panel saw / bàn trượt / CNC nesting link ra danh mục riêng) và chọn dòng theo sản lượng. Trang ô không nhận lead của từ khóa con panel saw, bàn trượt, nesting; nội dung không khẳng định lưới ô có máy CNC nesting (lưới thật 0 SP nesting, chỉ panel CNC và bàn trượt CNC).
- Hiện trạng live 21/12: 2.584 từ, 12 H2, FAQ 5 == 5, meta 156 ký tự, cụm ngành 15 lần (quá dải), 4 inline style, TOC lệch thứ tự. Gói mới: 3.708 từ, 11 H2 mục + H2 tiêu đề, FAQ 8 == schema, meta 156, cụm ngành 6 lần, 0 inline style, TOC khớp thứ tự.
- SERP mẫu một lần 21/12: truy vấn "máy cắt ván công nghiệp" cụm Quốc Duy giữ trang ô cabinetmaster; "máy cắt ván CNC" lệch intent router/nesting nên bài phân định rõ nesting dùng dao phay, panel/bàn trượt dùng lưỡi cưa. Volume: unknown, CHƯA ĐO.

## Fan-out đã phủ trong cùng bài

| Truy vấn con | Phủ ở |
|---|---|
| máy cắt ván công nghiệp là gì, gồm dòng nào | H2 định nghĩa + FAQ 1 |
| panel saw hay bàn trượt cho xưởng mới | H2 chọn theo sản lượng + FAQ 2 |
| máy cắt ván CNC có phải nesting | H3 nesting + FAQ 3 |
| cắt ván dày tối đa bao nhiêu | fv-spec + FAQ 4 |
| khổ 3.200mm cắt tấm 1.220 x 2.440mm | FAQ 5 + checklist |
| lưỡi cưa mồi để làm gì | H2 nguyên lý + FAQ 6 |
| giá máy cắt ván phụ thuộc yếu tố nào | H2 yếu tố báo giá + FAQ 7 (không nêu giá số, 63/63 SP giá Liên hệ) |
| bảo hành, xem máy ở đâu | H2 vì sao mua + showroom token + FAQ 8 |
| Câu hỏi đa điều kiện: sản lượng lớn + ván dày trên 90mm + ít nhân công; sản lượng vừa + biên dạng cong + khoan | Đoạn tổng hợp cuối H2 chọn theo sản lượng |

## Dữ kiện riêng của bài

- Kiểm kê 63 SP ngày 21/12/2026 (`kiem-ke-sp-may-cat-van-cong-nghiep-2026-12-21.csv`): 34 panel saw, 25 cưa bàn trượt, 4 SP khác/lệch chủ đề. Bài ghi trung thực "phần còn lại là một số máy cắt chuyên dụng đang được rà soát phân loại", không bịa phân loại cho 4 SP lệch.
- Đếm điều khiển từ pane thật: panel CNC 23/34, servo 25/34, phần mềm cắt tối ưu 15/34; bàn trượt hiển thị góc nghiêng điện tử 11/25, độ dày cắt chỉ 6/25 model công bố (ghi rõ trong fv-spec và FAQ).
- fv-spec chỉ hạng mục phủ từ 50% SP trở lên, kèm câu dẫn nguồn 59 SP panel + bàn trượt, tháng 12/2026.
- Ảnh máy thật đã nhìn duyệt, URL độ nét cao HTTP 200: TECTRA 328F, NOVA-32. Link nội bộ và link sản phẩm kiểm HTTP 200 toàn bộ.
- Bỏ claim cũ không nguồn ("giá tốt nhất 2025", "tối đa 200 triệu"); không nhắc model không tồn tại.

## Điểm chờ Hải Triều xác nhận

1. **Trùng model nhiều URL**: ST-320A x3, T-320 x3, P-3200EU x3 (bàn trượt), TECTRA 280 x2, PRO-10CA x2 (panel). Bài trình bày theo dòng máy, không bịa khác biệt giữa các URL trùng; anh xác nhận gộp/301 hay giữ trang SEO riêng.
2. **HT-280AF trống thông số**: pane thông số trống hoàn toàn, bài không khẳng định thông số model này. Cần bổ sung bảng thông số hoặc gỡ khỏi lưới.
3. **4 SP lệch chủ đề trong lưới ô**: 2 trang SEO mã Fuvico, HT-3000DRC (cắt + phay mộng khung bao) và WM-24EC. Cần quyết chuyển về danh mục đúng chủ đề.
4. **HT-3000DRC lặp lưới**: hiện 2 lần trong lưới trang 1 của danh mục ô; kiểm tra cấu hình hiển thị trong CMS.
5. **Content-home Holztek**: holztek.com.vn chưa cập nhật nội dung cắt ván; .com.vn là nhà nội dung chính cho cụm từ khóa này. Khi Holztek làm trang cắt ván sau này cần viết khác nguyên văn, tránh trùng nội dung với gói này và gói panel.
6. Số SP danh mục con bàn trượt: lưới ô kiểm kê được 25 SP bàn trượt, trong khi tên danh mục con là may-cua-ban-truot-28; bài không khẳng định số 28, anh đối chiếu lại lưới danh mục con khi dán.

## Kiểm chứng

Script `kiem-tra-goi-danh-muc.py` trên thư mục gói: 11 PASS, 0 WARN, 0 FAIL. FAQ hiển thị 8 == SchemaNew 8 khớp từng câu, meta 156 ký tự, TOC 11/11, cụm ngành "chế biến gỗ" 6 lần, điểm dấu hiệu AI 0,0, 0 inline style, token showroom 1 lần, CTA giữa bài + cuối FAQ nguyên mẫu Fancybox. Thông số đối chiếu kiểm kê 63 SP; link và ảnh HTTP 200.
