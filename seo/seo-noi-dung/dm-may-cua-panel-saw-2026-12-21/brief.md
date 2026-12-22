# Brief gói nâng cấp danh mục Máy cưa panel saw — 21/12/2026

Hải Triều yêu cầu 21/12/2026. Gói B trong cặp hai gói cắt ván, đề xuất ưu tiên cao #1 của audit đối thủ 21/12 (cụm Quốc Duy refresh trang panel saw 18/12). Chưa sửa live, chưa push GitHub.

## Phân tuyến đã chốt

- URL giữ nguyên `/san-pham/may-cua-panel-saw-27/`, danh mục con của ô máy cắt ván công nghiệp. Không tạo danh mục mới.
- Từ khóa chính: **máy cưa panel saw**. Phụ: **máy cắt ván tự động**, **máy cưa panel saw CNC**, **máy cắt ván panel saw** — cả bốn cụm có ở H2 định nghĩa, FAQ 1, MetaTitle/MetaKeyword/MetaDescription.
- Hiện trạng live 21/12: 2.075 từ, 4 H2, FAQ 5, meta 110 ký tự, 43 inline style, cụm ngành 9 lần. Gói mới: 3.662 từ, 11 H2 mục + H2 tiêu đề, FAQ 8 == schema, meta 159, cụm ngành 5 lần, 0 inline style, thêm TOC, fv-spec, bảng so sánh panel vs nesting vs bàn trượt, checklist kỹ sư, lỗi thường gặp, mục yếu tố báo giá.
- Đối thủ panel (cụm Quốc Duy, một thực thể): phân loại 5 dòng best-for, có mục yếu tố báo giá, FAQ 3 không schema, meta 143, không TOC/bảng so sánh/fv-spec. Gói này vượt bằng chuẩn (FAQ 8 có schema, TOC anchor, fv-spec truy vết, bảng so sánh ba dòng), không chép nội dung hay cấu trúc nguyên văn của đối thủ.
- SERP mẫu một lần 21/12: truy vấn "máy cưa panel saw" trang -27 của mình có mặt trong mẫu; "máy cắt ván tự động" cho kết quả panel tự động, khớp cách bài dùng từ khóa phụ. Volume: unknown, CHƯA ĐO.

## Fan-out đã phủ trong cùng bài

| Truy vấn con | Phủ ở |
|---|---|
| máy cưa panel saw / máy cắt ván tự động / panel saw CNC có phải một dòng | H2 định nghĩa + FAQ 1 |
| cắt ván dày tối đa bao nhiêu, lưỡi kèm máy | fv-spec + H3 lỗi độ dày + FAQ 2 |
| khổ 2.800 hay 3.200mm cho tấm 1.220 x 2.440mm | H3 phân loại khổ + FAQ 3 |
| phần mềm cắt tối ưu để làm gì | H2 nguyên lý + FAQ 4 |
| panel saw khác CNC nesting, bàn trượt | Bảng so sánh ba dòng + FAQ 5 |
| sản lượng bao nhiêu nên đầu tư panel saw | H2 cách chọn + FAQ 6 |
| giá máy cưa panel saw phụ thuộc yếu tố nào | H2 yếu tố báo giá + FAQ 7 (không nêu giá số, toàn bộ SP giá Liên hệ) |
| giao hàng, lắp đặt, bảo hành, xem máy ở đâu | H2 vì sao mua + showroom token + FAQ 8 |
| Câu hỏi đa điều kiện: sản lượng vừa + mặt bằng hẹp + ván mỏng dưới 55mm; sản lượng thấp + kích thước thay đổi liên tục | Đoạn tổng hợp cuối H2 cách chọn |

## Dữ kiện riêng của bài

- Kiểm kê 34 model panel saw từ pane thật ngày 21/12/2026: khổ cắt 2.550 đến 3.800mm nhóm cắt tấm khổ lớn, độ dày 55 đến 120mm, lưỡi chính 300 đến 450mm, lưỡi mồi 80 đến 200mm, motor chính 5,5 đến 18,5kW (một số model ghi 13 đến 20HP).
- Đếm điều khiển: CNC 23/34, servo 25/34, PLC 10/34, phần mềm cắt tối ưu 15/34, màn hình cảm ứng 5/34 — đưa vào fv-spec kèm câu dẫn nguồn 34 model, tháng 12/2026.
- Ghi trung thực mâu thuẫn độ dày: nhóm KINGSAW công bố 120mm theo lưỡi D450, lưỡi kèm máy D400 cắt dày tối đa 95mm (nêu ở phân loại, checklist, lỗi thường gặp và FAQ 2).
- Phân loại theo khổ/cấu hình thật trong lưới: 2.550–2.900mm, 3.150–3.300mm, tải nặng 18,5kW, đứng HT-2500VP, cắt ngang HT-700CRS, cắt hai chiều DoubleSAW-3216.
- Ảnh máy thật đã nhìn duyệt, URL độ nét cao HTTP 200: TECTRA 328F, KINGSAW-330H, HT-2500VP, DoubleSAW-3216. Link nội bộ (ô cắt ván, nesting, bàn trượt, trang đầu ngành) và link sản phẩm kiểm HTTP 200 toàn bộ.

## Điểm chờ Hải Triều xác nhận

1. **Trùng model trong lưới panel**: TECTRA 280 x2 URL thông số giống hệt, PRO-10CA x2 (mã ghi PRO-10-CA và PRO-10CA). Bài trình bày theo nhóm khổ, không bịa khác biệt; anh xác nhận gộp/301 hay giữ.
2. **Trùng model phía bàn trượt** (ảnh hưởng lưới ô): ST-320A x3, T-320 x3, P-3200EU x3 — xử lý cùng đợt với gói A.
3. **HT-280AF trống thông số** (bàn trượt, lưới ô): bài panel không nhắc model này; cần bổ sung thông số hoặc gỡ khỏi lưới ô.
4. **4 SP lệch chủ đề trong lưới ô**: 2 trang SEO Fuvico, HT-3000DRC, WM-24EC; HT-3000DRC còn lặp 2 lần trong lưới trang 1. Không thuộc lưới panel nhưng cần dọn để ô và danh mục con khớp nhau.
5. **Content-home Holztek**: holztek.com.vn chưa cập nhật; .com.vn là nhà nội dung chính cho "máy cưa panel saw". Trang panel của Holztek sau này phải viết khác nguyên văn gói này.
6. Áp lực khí nén HT-700CRS ghi 6-8Mpa trong pane, nghi sai đơn vị; bài không dùng thông số này, anh xác nhận để sửa trang sản phẩm.

## Bổ sung 22/12/2026 (chốt Hải Triều, theo nhận xét so sánh bản A/B)

1. **Video**: nhúng lại YouTube `ZcYBXP2gt3w` (video đang có trên trang live và bản plan 07/12) vào cuối mục "Nguyên Lý Hoạt Động Của Máy Cắt Ván Panel Saw", iframe cổ điển 560×315, 0 inline style, chỉ 1 video trong bài. Kiểm chứng tiêu đề video qua oEmbed ngày 22/12/2026 không trả tiêu đề nên caption trung tính: "Video máy cưa panel saw vận hành cắt ván theo chương trình." Không khẳng định model trong video.
2. **FAQ giao hàng/lắp đặt**: thay FAQ 8 cũ "Mua máy cưa panel saw tại Đại Phúc Vinh CNC được bảo hành bao lâu?" (câu ít giá trị nhất vì bảo hành đã nêu ở H2 vì sao mua) bằng "Mua máy cưa panel saw có được giao hàng, lắp đặt và hướng dẫn vận hành không?" Trả lời chỉ dùng dữ kiện đã xác nhận: hỗ trợ giao/lắp/hướng dẫn theo thỏa thuận báo giá, thời gian giao và chi phí vận chuyển xác nhận khi tư vấn theo model/địa điểm (không bịa thời gian giao, không lấy claim miễn phí vận chuyển/giao trong ngày của bản A), bảo hành 12 tháng giữ trong câu trả lời, xem máy tại showroom, hotline 0918 744 343. FAQ hiển thị và SchemaNew cập nhật đồng bộ khớp 1:1; token [HE_THONG_SHOWROOM] vẫn đúng 1 lần. Dòng giới thiệu FAQ (fv-faq-sub) cập nhật chủ đề tương ứng.
3. Preview cập nhật nguyên văn ContentNew + SchemaNew mới. Số từ bài: 3.662 → 3.713 từ.

## Kiểm chứng

Script `kiem-tra-goi-danh-muc.py` trên thư mục gói (chạy lại 22/12/2026 sau bổ sung): 11 PASS, 0 WARN, 0 FAIL. FAQ hiển thị 8 == SchemaNew 8 khớp từng câu, meta 159 ký tự, TOC 11/11, cụm ngành "chế biến gỗ" 5 lần, điểm dấu hiệu AI 0,0, 0 inline style, token showroom 1 lần, CTA giữa bài + cuối FAQ nguyên mẫu Fancybox, bài 3.713 từ. Thông số đối chiếu kiểm kê 63 SP; link và ảnh HTTP 200 (kiểm 21/12, bổ sung 22/12 không thêm link/ảnh).
