# GÓI 3 — Meta + FAQ trang chủ lực (daiphucvinh.com.vn)

Kế hoạch nâng cấp SEO duyệt 14/12/2026, ưu tiên cao #3 (phần không trùng gói 1 dán cạnh và gói 4 chà nhám chổi).
Crawl live: **14/12/2026 ~08:52 (Asia/Bangkok)**, HTTP 200 cả 4 trang đích. Không sửa live, không sửa plan v5/báo cáo tuần.

## 1. Bảng meta trước/sau (đo bằng script từ bản live đã crawl)

| Trang | URL live | Meta cũ (live) | Ký tự cũ | Meta mới đề xuất | Ký tự mới |
|---|---|---|---:|---|---:|
| Trang chủ | https://daiphucvinh.com.vn/ | Cung cấp Máy chế biến gỗ CNC giá tốt nhất và giải pháp gia công ván tự động tối ưu cho nhà máy sản xuất và xưởng gia công. Liên hệ để được tư vấn báo giá Đại Phúc Vinh CNC Hotline 0918 744 343 | 192 | Đại Phúc Vinh CNC cung cấp máy chế biến gỗ CNC và giải pháp gia công ván tự động cho xưởng, nhà máy nội thất. Liên hệ 0918 744 343 để nhận tư vấn, báo giá. | **155** |
| Danh mục khoan CNC 6 mặt | https://daiphucvinh.com.vn/san-pham/may-khoan-cnc-6-mat/ | Máy khoan cnc 6 mặt tự động với hệ thống cụm khoan 6 mặt lên sản phẩm,máy có hệ thống trục router phay chi tiết gia công với tốc độ vượt trội, độ chính xác tuyệt đối, giảm nhân công. Xem ngay công nghệ mới nhất tại Đại Phúc Vinh CNC. | 233 | Máy khoan CNC 6 mặt khoan liên kết cả 6 mặt ván trong 1 lần gá, trục router 18.000 v/phút, giảm lật phôi và nhân công. Nhận tư vấn tại Đại Phúc Vinh CNC. | **153** |
| Bài cấu tạo khoan 6 mặt | https://daiphucvinh.com.vn/cau-tao-va-phan-loai-cac-loai-may-khoan-6-mat | Máy khoan 6 mặt Holztek là một trong những dòng máy khoan cao cấp trong ngành chế biến gỗ, được sử dụng rộng rãi nhờ khả năng khoan đồng thời trên cả 6 mặt của tấm gỗ. Dưới đây là phân tích về cấu tạo của máy khoan 6 mặt, giúp Anh chị hiểu rõ hơn về các bộ phận và chức năng của từng phần. | 289 | Cấu tạo máy khoan CNC 6 mặt gồm cụm khoan trên, dưới, ngang và trục router; phân loại theo chùm khoan, bàn kẹp. Tìm hiểu chi tiết tại Đại Phúc Vinh CNC. | **152** |
| Danh mục panel saw | https://daiphucvinh.com.vn/san-pham/may-cua-panel-saw-27/ | Máy cưa panel saw cnc cắt chính xác các loại ván với tốc độ cao, cắt nhiều tấm cùng lúc độ chính xác tuyệt đối | 110 | Máy cưa panel saw CNC cắt ván công nghiệp dày 55–120mm, lưỡi chính 305–450mm, cắt chồng ván chính xác, năng suất cao. Xem thông số tại Đại Phúc Vinh CNC. | **153** |

- Số đo live khớp đúng báo cáo tuần (192 / 233 / 289 / 110) — không có độ lệch.
- URL bài cấu tạo và danh mục panel saw xác định từ sitemap live (1.978 URL): bài cấu tạo là `/cau-tao-va-phan-loai-cac-loai-may-khoan-6-mat` (title live "CẤU TẠO VÀ PHÂN LOẠI CÁC LOẠI MÁY KHOAN 6 MẶT", meta 289 khớp báo cáo); danh mục panel saw là `/san-pham/may-cua-panel-saw-27/`.
- Căn cứ số liệu trong meta mới: trục router 18.000 v/phút và dải panel saw dày 55–120mm / lưỡi chính 305–450mm lấy từ bảng fv-spec trong chính dòng plan v5 của từng danh mục (fv-spec tổng hợp từ sản phẩm thật trong danh mục). Meta khoan trong plan v5 cũ ghi "chùm khoan 12 mũi trên, 9 mũi dưới" dạng số cố định trong khi fv-spec là dải 7–13 mũi trên / 6–9 mũi dưới — bản mới bỏ số mũi cố định để không sai lệch theo model. Meta panel saw cập nhật theo đúng đề xuất sẵn trong cột "Việc còn lại" của plan v5 (dải thông số mới đo).
- Hotline trang chủ 0918 744 343 giữ nguyên từ meta live hiện tại.

## 2. FAQ hiển thị == schema (đo bằng script, so từng cặp câu hỏi + câu trả lời)

| Trang | Live hiện tại | Bản giao (CSV) |
|---|---|---|
| Khoan CNC 6 mặt | Hiển thị 4 câu = schema 4 câu, khớp 4/4 (nhưng thiếu 4 câu so với chuẩn 8) | **Hiển thị 8 = schema 8, khớp tuyệt đối 8/8** |
| Panel saw | Hiển thị 5 câu = schema 5 câu, khớp 5/5 về chữ — nhưng là 5 câu hỏi chung về công ty (tham quan/giao hàng/vận chuyển/bảo hành/vận hành) và câu 4 "Các sản phẩm của công ty có được bảo hành" đang mang câu trả lời của câu vận chuyển (copy nhầm) ở cả bản hiển thị lẫn schema | **Hiển thị 8 = schema 8, khớp tuyệt đối 8/8**, toàn bộ là câu hỏi chuyên môn panel saw, lỗi câu bảo hành được loại bỏ |

8 câu FAQ khoan 6 mặt (bản giao): (1) Máy khoan CNC 6 mặt là gì và có ưu điểm gì nổi bật? (2) Máy khoan CNC 6 mặt Holztek có tốt không? (3) Máy khoan CNC 6 mặt khác gì máy PTP và máy khoan ngang? (4) Máy khoan CNC 6 mặt gia công được vật liệu và độ dày ván nào? (5) Nên chọn máy khoan CNC 6 mặt 1 chùm khoan hay 2 chùm khoan kép? (6) Giá máy khoan CNC 6 mặt khoảng bao nhiêu? (7) Quy trình sản xuất nội thất gỗ công nghiệp cần những máy CNC nào? (8) Mua máy khoan CNC 6 mặt ở đâu uy tín tại Việt Nam? — 4 câu live hiện có là câu 1, 2, 7, 8 của bộ này.

8 câu FAQ panel saw (bản giao): (1) Máy cưa panel saw là gì, khác máy cưa bàn trượt ở điểm nào? (2) Máy cưa panel saw cắt chồng được tối đa bao nhiêu mm? (3) Lưỡi mồi của máy cưa panel saw có tác dụng gì? (4) Nên chọn máy cưa panel saw khổ cắt 2900, 3200 hay 3300 mm? (5) Xưởng nên đầu tư máy cưa panel saw hay máy CNC nesting? (6) Giá máy cưa panel saw bao nhiêu tiền? (7) Mua máy cưa panel saw có được giao hàng, lắp đặt và hướng dẫn vận hành không? (8) Máy cưa panel saw mua tại Đại Phúc Vinh CNC được bảo hành bao lâu?

## 3. Việc đã làm / độ lệch live so với plan v5

- Hai CSV danh mục lấy nguyên dòng tương ứng trong plan v5 (18 cột, 1 dòng/file); kiểm chứng bằng script: **chỉ cột MetaDescription khác plan v5**, mọi cột còn lại (ShortContentNew, ContentNew, SchemaNew…) giữ nguyên. ContentNew không có inline style (đếm `style=` = 0 cả hai file).
- Live hiện tại vẫn là bản trước đợt nâng cấp plan v5: chưa có fv-toc, chưa có bảng fv-spec, FAQ mới 4 câu (khoan) / 5 câu chung (panel saw). Plan v5 ghi rõ hai dòng này "chờ đăng lại ContentNew + SchemaNew" — gói 3 đóng gói lại đúng bản đó kèm meta mới, không viết lại nội dung.
- Số từ (đo bằng script, bóc thẻ HTML): khoan live ~2.247 từ (đoạn dDescP tới footer, gồm cả khối liên quan) → ContentNew bản giao 3.405 từ; panel saw live ~2.171 từ → ContentNew bản giao 2.780 từ. Trang chủ và bài cấu tạo chỉ sửa meta, không đổi nội dung/số từ (bài cấu tạo live ~1.379 từ theo cùng cách đo).
- Không đụng danh mục dán cạnh (gói 1) và danh mục chà nhám chổi (gói 4).

## 4. File bàn giao (thư mục này)

- `brief.md` — file này (gồm meta trang chủ + bài cấu tạo đề xuất).
- `dm-may-khoan-cnc-6-mat.csv` (18 cột, 1 dòng) + `dm-may-khoan-cnc-6-mat-preview.html`.
- `dm-panel-saw.csv` (18 cột, 1 dòng) + `dm-panel-saw-preview.html`.

## 5. Checklist thao tác CMS cho Hải Triều

1. **Trang chủ:** sửa trường Meta Description của trang chủ trong CMS (mục cấu hình SEO/trang chủ — vị trí trường chính xác anh xác nhận theo giao diện CMS hiện tại) thành meta mới 155 ký tự ở bảng mục 1. Không sửa title/nội dung trang chủ.
2. **Bài cấu tạo khoan 6 mặt** (`/cau-tao-va-phan-loai-cac-loai-may-khoan-6-mat`): sửa trường Meta Description của bài viết thành meta mới 152 ký tự. Chỉ sửa meta, không sửa thân bài.
3. **Danh mục khoan CNC 6 mặt + panel saw** — chọn 1 trong 2 cách:
   - **Cách A (khuyến nghị, đúng "Việc còn lại" của plan v5):** đăng lại toàn bộ từ CSV: MetaTitle/MetaKeyword/MetaDescription + ShortContentNew + ContentNew + SchemaNew. Cách này đồng thời đưa fv-toc, bảng fv-spec, ảnh/video và FAQ 8 câu lên live.
   - **Cách B (tối thiểu, chỉ phạm vi gói 3):** chỉ dán MetaDescription mới + thay khối `fv-faq` trong ContentNew của CSV vào cuối nội dung hiện tại + dán SchemaNew. Lưu ý cách B để lại nội dung live cũ (chưa fv-toc/fv-spec) và khối FAQ cũ phải xóa hẳn để không trùng 2 khối FAQ.
4. Sau đăng: mở live kiểm tra meta (view-source), FAQ hiển thị đủ 8 câu, schema FAQPage đủ 8 câu khớp hiển thị; bắn IndexNow theo quy trình plan v5.

## 6. Chờ xác nhận

- Vị trí/trường meta trang chủ chính xác trong CMS (gói này chỉ giao văn bản meta, không có quyền truy cập CMS để xác minh đường dẫn menu).
- Chọn cách A hay B ở mục 5.3 cho hai danh mục.
- Đề xuất sẵn trong plan v5 về cập nhật danh sách model trong ShortContentNew của panel saw theo listing hiện tại — ngoài phạm vi gói 3, chưa làm.
- Bài cấu tạo khoan 6 mặt: gói này chỉ sửa meta theo yêu cầu; bài hiện chưa có FAQ schema (kiểm tra live: không có FAQPage) — bổ sung FAQ cho bài này cần chỉ đạo riêng nếu anh muốn.


> Cập nhật 15/12/2026: đã bổ sung lớp từ khóa ngành "chế biến gỗ" theo chuẩn viết mới (chi tiết vị trí sửa trong brief đợt bổ sung 8 dòng). CSV + preview trong gói này là bản mới nhất để đăng CMS.
