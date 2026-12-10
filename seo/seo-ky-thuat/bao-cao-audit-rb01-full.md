# BÁO CÁO AUDIT RB-01 (FULL) — daiphucvinh.com.vn

- Runbook: RB-01 Audit toàn site — chế độ Full, nâng cấp từ bản Sprint cùng ngày 07/11/2026
- Phạm vi: toàn bộ 2.083 URL trong sitemap.xml (100% trả HTTP 200 sau vòng crawl kiểm chứng lại), phân tích HTML/schema/FAQ/ảnh/meta trên từng trang
- Kiểm chứng (QA & Evidence): các URL lỗi/timeout ở vòng crawl đầu được crawl lại toàn bộ; riêng finding FAQ được kiểm tra lại bằng phương pháp đối chiếu mờ (bỏ dấu câu/khoảng trắng) trên mẫu 12 trang và xác nhận không trang nào có mục FAQ hiển thị
- Phụ lục kèm theo: phu-luc-trang-loi.csv — 2.271 dòng liệt kê từng trang + vấn đề cụ thể để đội kỹ thuật xử lý
- Điểm chỉ dấu toàn site: Crawlability 90 · Indexability 85 · Sitemap 65 · Schema 35 · Phản hồi máy chủ 55 · Image SEO 80 · Meta/Nội dung 75 → tổng ≈ 68/100 (kéo xuống chủ yếu bởi finding F1)

## FINDING MỨC CAO NHẤT

### F1 (CRITICAL) — FAQ schema được chèn hàng loạt nhưng không hiển thị trên trang: 1.742 trang
- Phát hiện: 1.742/2.083 trang (84%) có FAQPage JSON-LD. Trong đó 1.692 trang có 0% câu hỏi xuất hiện trong nội dung hiển thị, 50 trang chỉ hiển thị một phần, gần như không có trang nào khớp đầy đủ.
- Phân bổ: trang chi tiết sản phẩm .html: 1.174 trang · trang landing gốc: 502 trang · danh mục: 14 trang.
- Bằng chứng: đối chiếu từng câu hỏi trong JSON-LD với text hiển thị trên toàn bộ 2.083 trang; QA kiểm tra lại bằng đối chiếu mờ trên mẫu 12 trang — 47/48 câu hỏi không hiển thị và cả 12 trang đều không có mục "Câu hỏi thường gặp" nào trong nội dung. Kết luận: template/module của site tự sinh FAQ schema theo sản phẩm nhưng không render mục FAQ cho người dùng đọc.
- Tác động: vi phạm nguyên tắc dữ liệu có cấu trúc của Google (nội dung schema bắt buộc hiển thị cho người dùng). Rủi ro thực tế: mất điều kiện hiển thị FAQ rich results trên toàn site; nếu Google đánh giá ở mức spam structured data, rủi ro lan sang các loại schema khác. Đây cũng là mẫu lỗi cho thấy khâu sinh schema đang chạy không có cổng kiểm chứng.
- Khuyến nghị (chọn 1 trong 2, làm ở tầng template/module — không sửa tay từng trang):
  1. Render mục FAQ dạng accordion trên trang, nội dung khớp nguyên văn với JSON-LD (ưu tiên nếu muốn giữ FAQ rich results).
  2. Tắt sinh FAQPage JSON-LD ở những trang không hiển thị FAQ.
  Sau khi sửa: crawl lại toàn site, tỉ lệ trang FAQ-không-hiển-thị phải về 0.
- Agent sở hữu: Schema (chính), Content (soạn FAQ hiển thị nếu chọn phương án 1), QA (crawl kiểm chứng lại)

## FINDING MỨC HIGH

### F2 — 33 trang có JSON-LD lỗi cú pháp
- Phát hiện: 33 trang có ít nhất 1 khối JSON-LD không parse được (lỗi ký tự điều khiển trong nội dung Answer), bao gồm trang danh mục chủ lực /san-pham/may-cnc-nesting/ đã nêu ở bản Sprint.
- Bằng chứng: parse từng khối JSON-LD trên 2.083 trang; danh sách 33 trang nằm trong phụ lục CSV.
- Tác động: schema trên các trang này bị Google bỏ qua; lỗi phát sinh từ dữ liệu nhập (ký tự lạ trong câu trả lời FAQ) và không có bước validate khi publish.
- Khuyến nghị: làm sạch dữ liệu FAQ nguồn; bổ sung validate JSON-LD bắt buộc trong quy trình publish của CMS (cổng QA theo chuẩn v2).
- Agent sở hữu: Schema

### F3 — Trang phân trang ?page= vừa nằm trong sitemap, vừa cực chậm
- Phát hiện: 115 URL phân trang nằm trong sitemap (đã nêu ở Sprint). Ở crawl Full, toàn bộ 12 trang tải chậm nhất site (9,7–11,5 giây) đều là trang ?page=2/?page=3 của các danh mục.
- Tác động: Google tốn ngân sách crawl vào nhóm trang chậm nhất và giá trị thấp nhất của site.
- Khuyến nghị: loại URL phân trang khỏi sitemap; kiểm tra truy vấn phân trang ở tầng dữ liệu (khả năng cao thiếu index/cache cho trang 2+).
- Agent sở hữu: Technical Audit + Performance

### F4 — TTFB các trang chủ lực chậm (giữ nguyên từ Sprint, đã đối chiếu thêm)
- Trang chủ 1,45s, danh mục nesting 1,88s, trang /may-cnc-ai-nesting 1,29s (đo phía server, 1 lần/trang). Thời gian tải HTML toàn trang khi crawl hàng loạt có trung vị 0,66s — tức trang thường không chậm, nhưng các trang chủ lực nặng (HTML 76–123KB) phản hồi chậm rõ rệt.
- Khuyến nghị: cache toàn trang cho khách ẩn danh + rà truy vấn trang danh mục.
- Agent sở hữu: Performance

## FINDING MỨC MEDIUM

- F5 Ảnh thiếu alt: 527 trang có ảnh thiếu/rỗng alt, tổng 2.978/56.693 ảnh (5,3%). Tập trung ở nhóm trang landing gốc (ví dụ trang máy phay CNC nesting HT-R1M thiếu 8/67 ảnh). Trang mẫu Sprint đạt 100% nên đây là vấn đề theo template landing, không phải toàn site. (Image SEO — danh sách trang ở phụ lục)
- F6 Meta description trùng lặp diện rộng: khoảng 69 nhóm description bị dùng chung cho 2–11 trang (ví dụ một mẫu hotline dùng cho 11 trang, một mẫu máy chà nhám thùng dùng cho 10 trang) — description đang sinh theo mẫu danh mục, không riêng cho từng sản phẩm. Thêm 7 trang thiếu hẳn description. (Content)
- F7 Sitemap còn 9 URL đang redirect (3 bài/list redirect về /san-pham/, 1 sản phẩm redirect về trang chủ) và chứa trùng 2 URL. Sitemap chuẩn chỉ chứa URL đích cuối, canonical, trả 200 trực tiếp. (Technical Audit)
- F8 Trang landing gốc thiếu Product schema (giữ từ Sprint M3): tương phản với trang chi tiết .html phủ Product schema gần như tuyệt đối — 1.204/1.208 trang, 4 ngoại lệ đều là trang đang redirect. Cần đồng bộ cho nhóm landing bán hàng. (Schema)

## FINDING MỨC LOW

- F9 H1 bất thường ở 5 trang: 1 trang landing triển lãm FUVICO 2026 không có H1 (trang này còn có canonical chứa 2 dấu gạch chéo "//"), 4 bài tin tức cũ có 2 thẻ H1.
- F10 Title trùng: 8 nhóm, đáng chú ý có 1 trang dùng trùng nguyên title trang chủ.
- F11 Headers và định dạng URL: giữ nguyên các mục L1, L2 của bản Sprint (HSTS khai báo trùng, lộ X-AspNet-Version, lẫn lộn .html/không .html).

## ĐIỂM ĐẠT TOÀN SITE (đã kiểm chứng 100% URL)
- 2.083/2.083 URL trong sitemap trả HTTP 200 (sau vòng crawl lại; lưu ý site có dấu hiệu giới hạn tốc độ khi bị crawl dồn dập — 9 trang từng trả 403 cho crawler ở vòng đầu và trả 200 khi crawl lại với nhịp thường).
- 0 trang thiếu title, 0 trang thiếu canonical, 0 trang noindex lọt vào sitemap, 0 trang nội dung mỏng dưới 300 từ.
- Canonical tự tham chiếu đúng gần như tuyệt đối (ngoại lệ là 9 URL redirect ở F7).

## CHƯA ĐO ĐƯỢC
- Core Web Vitals lab/field: vẫn chưa có (API PageSpeed công khai hết quota ở lượt Sprint). Cần API key hoặc quyền GSC/CrUX qua Google Data Agent.
- Index coverage thực tế trong Search Console: cần quyền GSC.

## TRẠNG THÁI CỔNG RB-01 SAU BẢN FULL
- G1 (snapshot toàn site): ĐẠT — snapshot 2.083 URL kèm dữ liệu phân tích từng trang.
- G2 (action plan): ĐẠT — 1 Critical, 3 High, 4 Medium, 3 Low; phụ lục CSV đủ để giao việc.
- G3 (QA spot-check): ĐẠT — QA đã crawl lại 393 URL lỗi vòng đầu và kiểm chứng mờ finding F1.
- Việc chờ Hai duyệt tiếp theo: phương án xử lý F1 (render FAQ hiển thị hay tắt schema), thứ tự ưu tiên sửa F2/F3, và cấp quyền GSC/PageSpeed để bổ sung CWV + index coverage vào Pilot A.
