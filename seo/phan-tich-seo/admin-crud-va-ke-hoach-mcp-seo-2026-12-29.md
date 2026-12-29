# Phân tích CRUD admin và kế hoạch cổng MCP SEO — daiphucvinh.com.vn

Ngày: 29/12/2026. Căn cứ: kiểm tra chỉ-đọc ba trang admin "Quản lý menu", "Quản lý sản phẩm", "Quản lý tin tức" do Hải Triều cấp quyền truy cập. Không sửa dữ liệu live trong lần kiểm tra này. Mã nguồn VB.NET của website chưa được cung cấp; các điểm cần mã nguồn để xác nhận được liệt kê ở mục 6.

## 1. Tổng quan nền tảng

- Nền: ASP.NET WebForms, VB.NET, cơ chế postback + ViewState.
- Nội dung soạn bằng CKEditor, lưu HTML thô, có shortcode nội bộ (ví dụ token hệ thống showroom, tham khảo sản phẩm).
- Schema nhập dạng code thô trong trường riêng, không có trình tạo schema có cấu trúc.
- Sidebar admin đã có sẵn các công cụ liên quan SEO: Keyword replace, quản lý redirect, quản lý shortcode, IndexNow, Logs Content AI. Đây là nền tốt: cổng MCP không cần xây lại các cơ chế này, chỉ cần gọi đúng tầng dữ liệu/logic sẵn có khi có mã nguồn.
- Hệ quả kiến trúc quan trọng nhất: **không giả lập postback/ViewState để tự động hóa**. Giả lập postback mong manh (ViewState, thứ tự control, token), khó kiểm soát diff và rollback. Cổng MCP phải gọi tầng dữ liệu (bảng/stored procedure) hoặc tầng nghiệp vụ trong mã nguồn VB.NET, sau khi anh cung cấp mã nguồn.

## 2. Bảng CRUD ba trang

### 2.1. Quản lý menu — `menu.aspx?lv=1..3`

| Hạng mục | Hiện trạng |
|---|---|
| Cấu trúc | 3 cấp qua tham số `lv`, 8 mục cấp 1 |
| Tạo | Có, qua form postback |
| Đọc/liệt kê | Danh sách theo cấp; sửa qua postback, không có `?id=` trên URL |
| Cập nhật | Sửa từng mục; ngoài ra cập nhật inline toàn bảng (sửa nhiều dòng rồi lưu một lượt) |
| Xóa | Có |
| Sắp xếp | Nhập số thứ tự thủ công |
| Trường dữ liệu | Tên, URL, SEO Title, SEO Keywords, SEO Description, Schema (code thô), thứ tự, trạng thái 3 mức, nội dung ngắn (CKEditor), nội dung chính (CKEditor, có shortcode), ảnh, banner |

Nhận xét: menu đồng thời là trang danh mục SEO (có nội dung dài, FAQ, schema, shortcode) — đây là loại bản ghi giá trị SEO cao nhất trong ba trang, và cũng rủi ro nhất khi sửa tự động vì một mục menu chứa toàn bộ bài danh mục. Cập nhật inline toàn bảng tiện cho người nhưng nguy hiểm cho tự động hóa: một lần lưu chạm nhiều bản ghi, khó diff từng bản ghi.

### 2.2. Quản lý sản phẩm — `pro.aspx`

| Hạng mục | Hiện trạng |
|---|---|
| Liệt kê | 100 dòng/trang, lọc theo danh mục, trạng thái, từ khóa |
| Tạo | Có |
| Đọc/sửa | Sửa qua `?edit=id` — có định danh bản ghi trên URL, thuận lợi cho tự động hóa |
| Cập nhật | Từng bản ghi; thao tác hàng loạt: xóa, đánh dấu nổi bật, đổi danh mục/hãng |
| Xóa | Có, gồm xóa hàng loạt |
| Trường dữ liệu | Tên, mã, danh mục, hãng, giá, SEO Title, SEO Keywords, SEO Description, Schema (code thô), slug, 4 vùng CKEditor (gồm đặc điểm nổi bật và bảng thông số HTML), video, ảnh + thư viện ảnh, bộ lọc checkbox, sản phẩm liên quan |

Rủi ro dữ liệu đã thấy: meta còn placeholder `[Tên Công Ty]` chưa thay; SEO Title do AI tạo bị trùng giữa các sản phẩm; giá bằng 0; slug lỗi bỏ dấu tiếng Việt; URL sản phẩm nhiều mẫu không thống nhất. Đây chính là nhóm việc cổng MCP SEO xử lý tốt nhất ở chế độ đề xuất-có-duyệt: quét toàn bộ, phát hiện lỗi theo quy tắc, sinh bản sửa, người duyệt từng lô.

### 2.3. Quản lý tin tức — `news.aspx`

| Hạng mục | Hiện trạng |
|---|---|
| Liệt kê | 50 dòng/trang, 5 danh mục tin |
| Tạo | Có |
| Đọc/sửa | Sửa qua postback, không có `?id=` trên URL |
| Cập nhật/xóa | Có |
| Trường dữ liệu | Tiêu đề, danh mục, slug, SEO Title/Keywords/Description, Schema (code thô), trạng thái, ảnh, nội dung CKEditor |
| Thiếu | Không có tag, tác giả, lịch đăng, trường OG, canonical, robots |

Nhận xét: tin tức là nơi đăng bài Top 6, Top 10, bài bàn giao — nhu cầu SEO chính là meta/schema/FAQ đồng bộ và internal link. Thiếu trường OG/canonical/robots nghĩa là các thẻ này hoặc do template tự sinh, hoặc không kiểm soát được từng bài; cần mã nguồn để xác nhận cơ chế sinh thẻ.

## 3. Trường SEO hiện có và khoảng trống

| Trường | Menu | Sản phẩm | Tin tức |
|---|---|---|---|
| SEO Title | Có | Có | Có |
| SEO Keywords | Có | Có | Có |
| SEO Description | Có | Có | Có |
| Schema code thô | Có | Có | Có |
| Slug chỉnh tay | URL nhập tay | Có | Có |
| OG title/description/image | Chưa thấy | Chưa thấy | Không có |
| Canonical từng bản ghi | Chưa thấy | Chưa thấy | Không có |
| Robots từng bản ghi | Chưa thấy | Chưa thấy | Không có |
| Tác giả/ngày cập nhật hiển thị | Chưa thấy | Chưa thấy | Không có |
| Lịch đăng | — | — | Không có |

Khoảng trống này khớp các điểm nghiệm thu gần đây: bài C1 thiếu canonical, og:image từng là placeholder. Cổng MCP giai đoạn đầu không tự thêm trường mới vào CMS; trước hết đọc mã nguồn để biết template sinh OG/canonical thế nào, rồi mới đề xuất bổ sung trường hoặc quy tắc sinh tự động.

## 4. Rủi ro tự động hóa

1. **Giả lập postback/ViewState**: mong manh, không diff được, dễ ghi đè ngoài ý muốn. Loại bỏ phương án này.
2. **Cập nhật inline toàn bảng (menu)**: một thao tác chạm nhiều bản ghi; tự động hóa qua đường này không kiểm soát được phạm vi.
3. **HTML thô + shortcode trong CKEditor**: ghi đè nội dung mà không hiểu shortcode sẽ làm mất token showroom/tham khảo sản phẩm hoặc vỡ cấu trúc `dDescP`, TOC anchor, FAQ. Mọi ghi nội dung phải qua diff và kiểm tra shortcode còn nguyên.
4. **Schema code thô**: một dấu phẩy sai làm hỏng toàn bộ JSON-LD; cần validate JSON + đối chiếu FAQ hiển thị == schema trước khi ghi.
5. **Đổi slug không redirect**: mất index và internal link. Slug phải khóa mặc định; đổi slug bắt buộc tạo redirect 301 cùng lúc, dùng cơ chế redirect sẵn có trong sidebar.
6. **Xóa/đổi hàng loạt**: sản phẩm có xóa hàng loạt và đổi danh mục/hãng hàng loạt — cấm trong giai đoạn đầu của cổng MCP.
7. **Placeholder và dữ liệu bẩn sẵn có**: `[Tên Công Ty]`, giá 0, Title trùng — công cụ quét phải phân biệt lỗi cũ với lỗi do lần ghi mới gây ra, tránh báo cáo sai.
8. **Không có lịch đăng/tác giả/OG**: tự động hóa không bù được trường không tồn tại; không hứa hẹn tính năng ngoài dữ liệu thật.
9. **Quyền truy cập**: cổng MCP ghi dữ liệu sản xuất phải có xác thực riêng, phân quyền đọc/ghi, log đầy đủ; không dùng chung tài khoản admin của người.

## 5. Kiến trúc cổng MCP đề xuất

### 5.1. Nguyên tắc

- MCP gọi **tầng dữ liệu/nghiệp vụ trong mã nguồn VB.NET** (bảng, stored procedure, hàm sinh slug/redirect/IndexNow), không giả lập giao diện admin.
- **Đọc trước, ghi sau**: đợt 1 chỉ đọc; đợt ghi mở từng loại thao tác, mỗi thao tác ghi đều qua cổng duyệt của người.
- Mọi ghi đều có: bản ghi đích xác định duy nhất, diff trước/sau, dry-run, bản sao lưu giá trị cũ, log người duyệt + thời điểm, khả năng khôi phục.
- Slug khóa mặc định; đổi slug là thao tác riêng, bắt buộc kèm redirect 301.
- Cấm xóa hàng loạt và đổi danh mục/hãng hàng loạt trong giai đoạn đầu.

### 5.2. Đợt 1 — chỉ đọc (read-only)

| Tool | Chức năng |
|---|---|
| `get_page_audit_summary` | Tóm tắt kiểm tra một URL live: title, meta, H1/H2, FAQ == schema, canonical, og:image, inline style, link/ảnh hỏng (kiểu kiểm tra đã dùng khi nghiệm thu) |
| `list_menu` / `get_menu` | Liệt kê cây menu 3 cấp, đọc một mục gồm trường SEO, schema, nội dung, shortcode hiện diện |
| `search_products` / `get_product` | Tìm sản phẩm theo danh mục/trạng thái/từ khóa, đọc một sản phẩm đầy đủ trường |
| `list_news` / `get_news` | Liệt kê tin theo danh mục, đọc một bài đầy đủ trường |
| `scan_seo_issues` | Quét theo quy tắc: meta placeholder, Title trùng, meta ngoài 150–160, giá 0, slug lỗi dấu, schema JSON hỏng, FAQ lệch schema, thiếu og:image |
| `get_redirects` / `get_shortcodes` | Đọc bảng redirect và danh mục shortcode hiện có |

Đầu ra đợt 1 là báo cáo và danh sách đề xuất sửa, chưa chạm dữ liệu.

### 5.3. Đợt 2 — ghi có cổng duyệt người

| Tool | Chức năng | Điều kiện |
|---|---|---|
| `propose_update` | Sinh đề xuất sửa một bản ghi (meta, schema, hoặc một vùng nội dung) kèm diff | Chỉ tạo đề xuất, chưa ghi |
| `apply_update` | Ghi đề xuất đã được người duyệt | Diff + dry-run + backup giá trị cũ + log; validate schema JSON và FAQ == schema trước ghi |
| `rollback_update` | Khôi phục giá trị cũ từ backup | Theo log của lần ghi |
| `propose_slug_change` | Đề xuất đổi slug kèm redirect 301 | Duyệt riêng, không gộp với sửa nội dung |
| `request_indexnow` | Gửi IndexNow cho URL vừa sửa | Sau khi ghi thành công và kiểm tra live |

Phạm vi ghi mở theo thứ tự rủi ro tăng dần: meta sản phẩm/tin → schema → nội dung tin → nội dung menu/danh mục (giá trị cao nhất, rủi ro cao nhất, mở cuối). Mỗi lần ghi một bản ghi; sửa hàng loạt chỉ dưới dạng lô đề xuất để người duyệt, hệ thống áp từng bản ghi một và dừng khi gặp lỗi.

### 5.4. Đợt 3 — mở rộng sau khi đợt 2 ổn định

- Tạo bản ghi mới dạng nháp (tin tức, sản phẩm) để người duyệt rồi mới xuất bản; không tự xuất bản.
- Kiểm tra sau ghi tự động: crawl lại URL, đối chiếu với diff, báo lệch.
- Báo cáo định kỳ lỗi SEO theo quy tắc quét, so với kỳ trước.

Vẫn cấm: xóa bản ghi qua MCP, đổi slug không redirect, ghi nội dung menu không qua diff, thao tác hàng loạt không duyệt.

## 6. Mã nguồn VB.NET cần anh cung cấp

Để thiết kế đúng tầng gọi, cần các phần sau (chỉ mã nguồn, không kèm mật khẩu/khóa thật; chuỗi kết nối và bí mật để ngoài gói):

1. Bảng và stored procedure liên quan **Menu, Product, News**: tên bảng, khóa chính, các cột tương ứng trường trên form, quan hệ danh mục/hãng/liên quan.
2. **Enum trạng thái** của từng loại bản ghi (menu 3 mức, sản phẩm, tin tức) và ý nghĩa từng giá trị.
3. Cơ chế **sinh slug** (bỏ dấu, xử lý trùng) và nơi lưu slug/URL cho từng loại.
4. Cơ chế **redirect** sẵn có: bảng redirect, cách khớp URL cũ, mã chuyển hướng.
5. Cơ chế **shortcode**: danh sách shortcode, cách render, nơi định nghĩa.
6. Cơ chế **IndexNow** và **Keyword replace**, **Logs Content AI** trong sidebar: bảng/logic liên quan.
7. Cách template sinh **canonical, OG, robots, schema** ở trang chi tiết menu/sản phẩm/tin.
8. Cơ chế **xác thực/phân quyền admin** hiện tại, để thiết kế tài khoản riêng cho cổng MCP với quyền tối thiểu.
9. Quy ước **ảnh/thư viện ảnh**: thư mục lưu, cách đặt tên, trường lưu đường dẫn.

## 7. Lộ trình và cổng nghiệm thu

| Giai đoạn | Việc | Cổng nghiệm thu |
|---|---|---|
| 0 | Anh cung cấp mã nguồn theo mục 6; đối chiếu bảng/trường với form admin đã kiểm tra | Bảng ánh xạ trường form ↔ cột dữ liệu khớp 3 trang; điểm chưa rõ ghi `unknown`, không suy đoán |
| 1 | Cổng MCP chỉ đọc: list/search/get 3 loại bản ghi, quét lỗi SEO, audit URL | Số đếm tái lập được: tổng bản ghi MCP đọc khớp số dòng admin theo cùng bộ lọc; quét lỗi đối chiếu tay một mẫu; không có đường ghi nào hoạt động |
| 2a | Ghi meta/schema có duyệt, từng bản ghi, diff/dry-run/backup/log/rollback | Thử trên một bản ghi ít rủi ro: diff đúng, ghi đúng, crawl live khớp, rollback khôi phục nguyên trạng, log đủ người duyệt |
| 2b | Ghi nội dung tin, rồi nội dung menu/danh mục | Shortcode còn nguyên sau ghi; FAQ hiển thị == schema; TOC anchor không gãy; nghiệm thu live như các gói nội dung hiện tại |
| 2c | Đổi slug kèm redirect 301, IndexNow sau sửa | URL cũ trả 301 một bước về URL mới; sitemap không còn URL cũ; IndexNow có log phản hồi |
| 3 | Tạo nháp, kiểm tra sau ghi tự động, báo cáo định kỳ | Nháp không tự xuất bản; báo cáo lỗi so kỳ trước tái lập được từ dữ liệu quét |

Nguyên tắc xuyên suốt: mỗi giai đoạn xong mới mở giai đoạn sau; đóng/mở từng loại thao tác ghi là quyết định của Hải Triều; mọi lần ghi đều truy vết được tới đề xuất, diff và người duyệt.
