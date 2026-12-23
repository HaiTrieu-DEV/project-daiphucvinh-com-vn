# Brief gói Máy cắt ván công nghiệp (ô) bản v2 — 23/12/2026

Hải Triều duyệt 23/12/2026: nâng cấp nhẹ gói danh mục ô "Máy cắt ván công
nghiệp" theo chuẩn cấu trúc A–K (chốt 22/12/2026, mẫu panel saw v2 cùng ngày).
Bản v2 thay gói 21/12/2026 (`dm-may-cat-van-cong-nghiep-2026-12-21/`, 3.708 từ).
Chưa sửa live, chưa push GitHub. Dữ kiện/model giữ nguyên bản 21/12, truy vết
kiểm kê 63 SP ngày 21/12/2026; không thêm thông số/model mới.

## Thay đổi so bản 21/12/2026

1. **Khối B — ma trận không-phù-hợp:** bảng so sánh 3 dòng (panel saw / bàn
   trượt / CNC nesting) thêm 2 hàng "Không phù hợp khi" và "Đánh đổi chính",
   điều kiện đo được (biên dạng cong, khoan, cắt nghiêng, lô lặp lại, thiếu thợ).
2. **Khối B — bảng chọn nhanh đa điều kiện:** thay đoạn tổng hợp cuối H2 chọn
   theo sản lượng bằng Bảng 2 (điều kiện → lựa chọn → lý do → loại trừ), 4 tình
   huống gồm 2 câu đa điều kiện của brief gốc (sản lượng lớn + ván dày trên
   90mm + ít nhân công → panel saw tải nặng; sản lượng vừa + biên dạng cong +
   khoan → CNC nesting).
3. **Khối E — câu dẫn bảng:** thêm caption Bảng 1/Bảng 2 nêu phạm vi + nguồn
   (59 SP panel + bàn trượt, kiểm chứng tháng 12/2026); bảng không gộp ô.
4. **Khối 11b — ảnh bàn giao thật:** thêm H2 "Hình Ảnh Bàn Giao Máy Cắt Ván Tại
   Xưởng Khách" (kèm mục TOC) với 3 ảnh thật đã nhìn duyệt, HTTP 200, caption
   model + địa phương, không nêu tên khách (tên doanh nghiệp trong tiêu đề
   album gốc không đưa vào bài):
   - Panel saw TECTRA 328F tại Biên Hòa, Đồng Nai (`3_1964.jpg`; model theo
     hồ sơ album, thân máy trong ảnh không đọc rõ mã).
   - Cưa bàn trượt T-320 tại Tây Ninh (`3_1682.jpg`).
   - Cưa bàn trượt 2 lưỡi tại Hải Phòng (`3_1123.jpg`; album không ghi mã model
     nên caption chỉ ghi dòng máy + địa phương).
   Ba ảnh khác bộ 3 ảnh của gói panel saw v2 (Bình Dương/Long An/Biên Hòa
   `3_2763/3_1927/3_1457`) để trang ô và trang con không trùng ảnh bàn giao;
   thiếu trường quy mô/kết quả nên trình bày đúng mức ảnh bàn giao, không gọi
   case study.
5. **Khối D — nguồn dữ kiện:** thêm khối nguồn dữ kiện cuối phần nội dung
   (sau token showroom, trước FAQ, theo mẫu panel saw v2): số model/thông số
   từ trang sản phẩm thật (34 panel + 25 bàn trượt), kiểm chứng 21/12/2026,
   ảnh bàn giao từ thư viện bàn giao, bài cập nhật cấu trúc 23/12/2026. Tác
   giả/người duyệt chưa ghi vì khả năng CMS hiển thị chưa kiểm chứng (chuẩn
   mục 11).
6. **Giữ nguyên:** meta (156 ký tự), ShortContent, FAQ 8 + SchemaNew khớp từng
   câu, fv-spec, 2 ảnh sản phẩm (TECTRA 328F, NOVA-32), CTA giữa bài + cuối
   FAQ, token showroom, link nội bộ, phân tuyến 3 dòng và vai trang ô như
   brief 21/12. Khối A giữ H2 định nghĩa + phân định hiện có (không thêm khối
   1b trước TOC để tránh trùng ý trong đợt nâng cấp nhẹ); khối C giữ H2 yếu tố
   báo giá hiện có.

Bài v2: 4.380 từ (tăng 672 từ do Bảng 2, 2 hàng loại trừ/đánh đổi, mục ảnh
bàn giao và khối nguồn dữ kiện; dưới trần WARN 4.500 từ của cổng K).

## Điểm chờ Hải Triều xác nhận

Giữ nguyên các điểm chờ của bản 21/12, chưa có xác nhận mới:

1. **Trùng model nhiều URL**: ST-320A x3, T-320 x3, P-3200EU x3 (bàn trượt),
   TECTRA 280 x2, PRO-10CA x2 (panel). Bài trình bày theo dòng máy, không bịa
   khác biệt giữa các URL trùng; anh xác nhận gộp/301 hay giữ trang SEO riêng.
2. **HT-280AF trống thông số**: pane thông số trống hoàn toàn, bài không khẳng
   định thông số model này. Cần bổ sung bảng thông số hoặc gỡ khỏi lưới.
3. **4 SP lệch chủ đề trong lưới ô**: 2 trang SEO mã Fuvico, HT-3000DRC (cắt +
   phay mộng khung bao) và WM-24EC. Bài chỉ ghi "một số máy cắt chuyên dụng
   đang được rà soát phân loại"; cần quyết chuyển về danh mục đúng chủ đề.
4. **HT-3000DRC lặp lưới**: hiện 2 lần trong lưới trang 1 của danh mục ô;
   kiểm tra cấu hình hiển thị trong CMS.
5. **Ảnh bàn giao**: anh xác nhận được nêu địa phương Biên Hòa–Đồng Nai / Tây
   Ninh / Hải Phòng như caption hiện tại; muốn nêu tên doanh nghiệp khách cần
   đồng ý của khách.
6. **Content-home Holztek**: holztek.com.vn chưa cập nhật nội dung cắt ván;
   .com.vn là nhà nội dung chính cho cụm từ khóa này; trang cắt ván Holztek
   sau này viết khác nguyên văn, tránh trùng gói này và gói panel.
7. Số SP danh mục con bàn trượt: lưới ô kiểm kê được 25 SP bàn trượt, trong
   khi tên danh mục con là may-cua-ban-truot-28; bài không khẳng định số 28,
   anh đối chiếu lại lưới danh mục con khi dán.

## Kiểm chứng

Script `kiem-tra-goi-danh-muc.py` trên thư mục v2 ngày 23/12/2026: **18 PASS,
0 WARN, 0 FAIL** (bản 21/12 chạy lại cùng script: 15 PASS, 2 WARN B/D, 0 FAIL —
2 WARN đã về 0). FAQ hiển thị 8 == SchemaNew 8 khớp từng câu, meta 156 ký tự,
TOC 12/12, cụm ngành "chế biến gỗ" 6 lần (dải 4–8), điểm dấu hiệu AI 0,0
(ngưỡng WARN 10), 0 inline style, token showroom 1 lần, bài 4.380 từ. Toàn bộ
link nội bộ và 5 ảnh (2 ảnh sản phẩm + 3 ảnh bàn giao) HTTP 200 kiểm ngày
23/12/2026; 3 ảnh bàn giao đã tải về nhìn duyệt đúng dòng máy tại xưởng khách.
Preview chứa nguyên văn ShortContentNew + ContentNew + SchemaNew của CSV.
