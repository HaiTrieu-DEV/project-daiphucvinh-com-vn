# Brief gói C1 Top 6 CNC nesting, bổ sung khối B — 23/12/2026

Bổ sung khối B theo chuẩn A–K cho gói C1 Top 6 CNC nesting bản 21/12/2026
(`~/workspace/project-daiphucvinh-com-vn/seo/goi-lam-moi-c1-c2-2026-12-21/`).
Bản 23/12/2026 này thay bản gói C1 ngày 21/12/2026. Cập nhật 24/12/2026 theo
chốt của Hải Triều: thay PRO-R1V9F bằng HT-R1V9M (thông số kiểm live 24/12/2026
trên trang sản phẩm HT-R1V9M), bỏ khẳng định in/dán tem nhãn của model cũ vì
trang HT-R1V9M không nêu, ghi rõ kích thước máy tổng và tổng công suất chưa
công bố. Chưa sửa live, chưa đăng bài — chờ Hải Triều duyệt và chốt các điểm
ở cuối brief.

Đọc file nào trước: brief này, rồi `c1-top-6-cnc-nesting.md` (gói dán đủ 10
cột, giữ nguyên format file gốc); `c1-gate.csv` là bản CSV 18 cột để chạy cổng
và dán, ContentNew khớp nguyên văn Content trong file bài.

## Khối B đã bổ sung (chuẩn mục 2.1 khối 5 và khối 7)

1. **Bảng 1 — ma trận best-for/không-phù-hợp/đánh đổi:** bảng so sánh nhanh cũ
   (Model, vật liệu, khổ, đầu cắt, nạp phôi) được viết lại thành ma trận 5 cột
   chuẩn: dòng máy; phù hợp nhất khi; không phù hợp khi; đánh đổi chính; model
   tiêu biểu. Sáu dòng khớp sáu model: 4 đầu cấu hình thường (MK4), 1 đầu thay
   dao tự động gọn (HT-R1M), 4 đầu full line (PRO-R4F), 1 đầu thay dao và cụm
   khoan 9 mũi full line (HT-R1V9M), AI lọng 2 bàn độc lập (WM-0820AI-RT2D),
   AI lọng 1 quét và 2 cắt độc lập (WM-0630AI-R2D). Điều kiện phù hợp/loại trừ
   đều đo được và lấy từ dữ kiện đã có trong bài: khổ bàn 1220x2440 /
   1250x2800 / 1300x2500 / 800x2000x2 / 3000x650x100 mm, số đầu cắt, thay dao
   12 mẫu, khoan 9 mũi, quét khuyết tật AI, phôi dày tối đa 30 mm, sản lượng,
   mặt bằng lắp đặt 9800 mm (PRO-R4F) và 12100 mm (WM-0630AI-R2D), hạng mục
   kích thước máy và tổng công suất chưa công bố của HT-R1V9M. Thông số
   HT-R1V9M lấy từ trang sản phẩm live 24/12/2026.
2. **Bảng 2 — chọn nhanh đa điều kiện:** bảng chọn theo tình huống xưởng của
   bản 21/12 đã có sẵn tổ hợp điều kiện nhưng thiếu cột lý do và chưa đúng tên
   cột chuẩn; bản này nâng thành 4 cột điều kiện của xưởng, lựa chọn, lý do,
   loại trừ. Mỗi dòng ghép vật liệu, khổ phôi, sản lượng, mặt bằng hoặc ngân
   sách tương đối, chốt một model kèm lý do và điều kiện đổi lựa chọn.
3. Thêm caption Bảng 1/Bảng 2 nêu phạm vi và nguồn dữ kiện, sửa đoạn dẫn hai
   H2 tương ứng. WM-0820AI-RT chỉ nhắc như biến thể một bàn trong hai bảng và
   mục model như bản gốc; WM-2060AI-R2D chỉ nhắc một lần như mã cũ đã chuyển
   sang WM-0820AI-RT2D, không link nội bộ nào trỏ vào URL mã cũ.

## Thay đổi so bản 21/12/2026

| Hạng mục | Bản 21/12/2026 | Bản 23/12/2026 |
|---|---|---|
| Bảng so sánh | 5 cột Model/vật liệu/khổ/đầu cắt/nạp phôi | Bảng 1 ma trận B 5 cột chuẩn, dữ kiện khổ/đầu/nạp phôi chuyển vào ô phù hợp/đánh đổi |
| Bảng tình huống | 3 cột tình huống/model/điều kiện đổi | Bảng 2 chọn nhanh 4 cột, thêm cột lý do, cột cuối đổi tên loại trừ |
| Độ dài bài | 3.918 từ | 4.353 từ (+435), vẫn dưới trần K 4.500 từ |
| Cổng kiểm tra | 11 PASS theo script tại thời điểm soạn; chạy lại script hiện tại cho 16 PASS, 1 WARN (thiếu khối B), 0 FAIL | 17 PASS, 0 WARN, 0 FAIL |
| Giữ nguyên | — | 6 model và mọi thông số, slug, tiêu đề, ShortContent, MetaTitle/MetaKeyword/MetaDescription, FAQ 8 câu và SchemaLD, 6 ảnh, CTA giữa bài và cuối FAQ, token `[HE_THONG_SHOWROOM]` 1 lần, phân vai từ khóa, mục model cũ bị loại và mục chờ xác nhận |

Đối chiếu máy móc bản gốc và bản mới: ngoài ContentNew, chỉ các trường số từ
(3918 thành 4353), hành động, ghi chú và việc còn lại trong CSV thay đổi;
MetaTitle, MetaKeyword, MetaDescription, ShortContentNew và SchemaNew giống hệt
bản gốc. Diff ContentNew chỉ chạm đoạn dẫn, caption và hai bảng nêu trên.

## Điểm chờ Hải Triều chốt/xác nhận

1. **Slug còn hậu tố `-2021` (chờ anh chốt):** gói giữ nguyên slug
   `top-6-may-cnc-nesting-dang-dau-tu-nhat-2021` để không mất equity URL cũ và
   không cần redirect, trong khi tiêu đề/meta đã là khung 2026. Nếu anh muốn bỏ
   năm khỏi slug thì cần chốt slug mới kèm redirect 301 từ URL cũ, việc này
   ngoài gói dán và chưa làm.
2. HT-R1V9M: trang sản phẩm đã công bố khổ làm việc 1250x2800 mm, hành trình
   Z 200 mm, tốc độ cắt tối đa 25 m/phút nhưng chưa công bố kích thước máy
   tổng và tổng công suất; bài ghi rõ chưa công bố, cần kỹ sư bổ sung số thật
   rồi cập nhật bài.
3. In/dán tem nhãn: đã bỏ khỏi bài vì trang HT-R1V9M không nêu; nếu thực tế
   có option này, cần Hải Triều xác nhận rồi mới bổ sung.
4. PRO-R4F: meta trang sản phẩm ghi hệ điều khiển Delta, đặc điểm nổi bật ghi
   Syntec Đài Loan; bài tránh nêu hãng điều khiển, cần xác nhận hãng đúng.
5. HT-R1M và WM-0630AI-R2D có thuộc lưới danh mục máy CNC nesting không, để
   link nội bộ từ bài về sản phẩm khớp taxonomy.
6. Nhãn video trên hai trang WM-0820AI-RT/WM-0820AI-RT2D ghi WM-0830AI-LS
   laser, không khớp mã router; bài không nhúng video này, cần xác nhận video
   đúng máy và sửa nhãn trên trang sản phẩm.
7. Ảnh 6 model là ảnh og:image nền trắng của trang sản phẩm, nhãn model khớp
   khi nhìn kiểm tra nhưng không phải ảnh showroom/bàn giao thật; có ảnh máy
   thật tại showroom thì nên thay khi đăng.
8. Catalogue WM-2060AI-R2D làm 18/12/2026 nay là mã cũ, thông số trên trang
   WM-0820AI-RT2D khác catalogue; chỉ ghi nhận, chưa tự làm lại catalogue.
9. Sau khi anh duyệt và đăng: kiểm tra live TOC anchor, popup hotline, FAQ
   hiển thị khớp schema, token showroom render, hai bảng B trên mobile, rồi bắn
   IndexNow và cập nhật lastmod theo ngày sửa thật.

Các điểm chờ của gói C2 trong bản tóm tắt gốc 21/12/2026 không thuộc gói C1
này nên không lặp lại tại đây.

## Kiểm chứng

Script `kiem-tra-goi-danh-muc.py` trên `c1-gate.csv` chạy lại ngày 24/12/2026
sau khi đổi HT-R1V9M: **17 PASS, 0 WARN, 0 FAIL**. FAQ hiển thị 8 == schema 8
khớp từng câu, MetaDescription 156 ký tự (khoảng 150–160), TOC 13/13 anchor,
cụm ngành "chế biến gỗ" 7 lần, điểm dấu hiệu văn phong AI 0,0 (ngưỡng WARN
10), 0 inline style, token showroom đúng 1 lần, ma trận không-phù-hợp (B)
PASS, trần độ dài (K) PASS với bài 4.457 từ. Content và SchemaLD còn 0 lần
nhắc model cũ. Kết quả gate nguyên văn nằm ở mục 6
của file bài.
