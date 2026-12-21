# Hàng đợi freshness daiphucvinh.com.vn — rà soát 21/12/2026

Rà soát theo chuẩn D "Kỷ luật freshness" (`seo-knowledge-base: seo-noi-dung/lam-moi-noi-dung/README.md`, áp 21/12/2026) trước January 2027 core update (Google công bố trọng tâm freshness + câu hỏi dài/phức tạp). Chỉ rà soát và đề xuất hàng đợi — không sửa live, không đổi `lastmod`, không đăng bài. Mọi mục dưới đây chờ Hải Triều duyệt mới triển khai.

## Phương pháp và giới hạn

- Crawl sitemap live ngày 21/12/2026: `robots.txt` khai một sitemap duy nhất `https://daiphucvinh.com.vn/sitemap.xml` (không sitemap con). Phân loại theo thẻ theo quy ước 17/12: có `changefreq`+`priority` = danh mục; có `lastmod` = chi tiết. Không chồng lấn, không URL thiếu cả hai.
- Crawl mẫu nội dung thật 17 trang ứng viên (title/H1/meta/trích đoạn) để xác nhận dấu hiệu hết hạn — không kết luận chỉ từ `lastmod`.
- Không có dữ kiện GSC/traffic trong đợt rà này: mức độ nhận traffic của từng trang ghi `unknown`. Ưu tiên xếp theo loại trang (danh mục/từ khóa đầu trước bài tin phụ) và độ rõ của dữ kiện hết hạn.
- **Giới hạn quan trọng — `lastmod` không phản ánh lần sửa thật gần nhất:** nhiều trang `lastmod` 2020–2021 nhưng title live đã là bản 2025–2026 (ví dụ mục C2, T2, T3 dưới đây). Phân bố tuổi `lastmod` vì vậy **phóng đại độ cũ**; nó là tín hiệu rà soát, không phải bằng chứng nội dung hết hạn. Ngược lại, khi sửa thực chất thì phải đồng bộ `lastmod` để truy vết được (chuẩn D).

## Phân bố tuổi lastmod (21/12/2026)

Tổng **1.986 URL** (kiểm 19/12 là 1.987 — giảm 1 URL, chưa xác định URL nào rời sitemap): **133 danh mục** (không `lastmod`) + **1.853 chi tiết**.

| Tuổi lastmod | Số URL chi tiết | Tỉ lệ |
|---|---|---|
| ≤ 3 tháng | 62 | 3,3% |
| 3–6 tháng | 83 | 4,5% |
| 6–12 tháng | 118 | 6,4% |
| > 12 tháng | 1.590 | 85,8% |

Chi tiết theo loại: tin tức `/tin-tuc-su-kien/` 82 (mới nhất 07/2025; 78/82 từ 2024 trở về trước) · sản phẩm `/san-pham/*.html` 1.211 (chỉ 23 trang `lastmod` 2025–2026) · trang gốc (sản phẩm/bài viết slug gốc) 560 (498 trang `lastmod` 2025–2026 — nhóm tươi nhất). Mẫu 2 trang sản phẩm `lastmod` 2018–2019 cho thấy nội dung đã chuẩn hóa (`dDescP`, FAQ hiển thị + FAQPage schema) — tuổi `lastmod` cũ không đồng nghĩa nội dung cũ.

## Hàng đợi ưu tiên cao

### C1. Listicle năm cũ còn nguyên tuyên bố 2021
- URL: https://daiphucvinh.com.vn/tin-tuc-su-kien/top-6-may-cnc-nesting-dang-dau-tu-nhat-2021.html — `lastmod` 2021-04-01, crawl mẫu 21/12.
- Dấu hiệu: title/H1/meta đều "TOP 6 MÁY CNC NESTING ĐÁNG ĐẦU TƯ NHẤT 2021".
- Hành động đề xuất: làm mới thực chất theo dòng máy nesting hiện hành (model/thông số truy vết từ trang sản phẩm thật), hoặc bỏ khung năm nếu không duy trì listicle theo năm. Chỉ đổi năm trong title mà không sửa danh sách model là cấm theo chuẩn D.

### C2. Cặp trang trùng nội dung gắn từ khóa đầu "máy chế biến gỗ"
- URL: https://daiphucvinh.com.vn/tin-tuc-su-kien/top-10-loai-may-che-bien-go-pho-bien-nhat-hien-nay.html (`lastmod` 2020-08-20) và https://daiphucvinh.com.vn/san-pham/top-10-loai-may-che-bien-go-duoc-ua-chuong-nhat-hien-nay.html (`lastmod` 2020-11-24), crawl mẫu 21/12.
- Dấu hiệu: hai URL cùng title/H1/meta "Máy Chế Biến Gỗ : Giải Pháp Toàn Diện Nâng Tầm Sản Xuất Nội Thất 2026", cùng ~5.070 từ văn bản hiển thị — trùng lặp gần như toàn bộ, đồng thời `lastmod` cũ hơn nội dung thật.
- Hành động đề xuất: Hải Triều quyết giữ một URL chính (gộp/redirect hoặc canonical), bản giữ lại làm mới thực chất một lần; không refresh cả hai bản trùng. Đây là mục gắn từ khóa đầu nên xếp cao dù nội dung không cũ.

### C3. Chính sách trả góp 2023 — dữ kiện tài chính có nguy cơ hết hạn
- URL: https://daiphucvinh.com.vn/tin-tuc-su-kien/chuong-trinh-mua-may-tra-gop-co-hoi-dau-tu-tiet-kiem-cho-doanh-nghiep.html — `lastmod` 2023-03-03, crawl mẫu 21/12.
- Dấu hiệu: "giảm ngay 0,5%/năm lãi suất hiện hành", "Hỗ trợ trả góp tất cả các máy trên 30 triệu".
- Hành động đề xuất: cần Hải Triều xác nhận chính sách trả góp hiện hành (còn chương trình không, mức hỗ trợ, ngưỡng) trước khi sửa; dữ kiện tài chính không tự suy từ trang cũ.

### C4. Dịch vụ cho thuê robot gắn bối cảnh Covid-19
- URL: https://daiphucvinh.com.vn/tin-tuc-su-kien/dich-vu-cho-thue-robot-nganh-go.html — `lastmod` 2021-10-02, crawl mẫu 21/12.
- Dấu hiệu: title "Dịch vụ cho thuê Robot ngành gỗ giải pháp nhân sự dịch Covid-19", meta "giải pháp nhân sự sau đại dịch covid-19".
- Hành động đề xuất: xác nhận dịch vụ còn cung cấp không; còn thì viết lại khung hiện tại, không còn thì quyết định lưu trữ riêng (xóa là biện pháp cuối, duyệt riêng theo quy trình core update).

### C5. Bảy gói danh mục chà nhám còn lại
- Mốc đã biết 18/12: 7 gói (chổi-118, thùng 1300/6 tấc/9 tấc, sơn lót, băng, cạnh) còn nội dung cũ tháng 11/2026, chờ chọn phiên đăng. Mẫu crawl 21/12: `/san-pham/may-cha-nham-choi-118/` và `/san-pham/may-cha-nham-bang/` đã có `dDescP` + FAQ/schema và title theo chuẩn mới — nhưng chuẩn tháng 11 cũng có các dấu hiệu này nên **chưa kết luận đã đăng gói mới**; cần đối chiếu trạng thái phiên đăng thực tế.
- Hành động đề xuất: giữ nguyên kế hoạch 3 phiên đã trình 18/12; đây là làm mới thực chất đã đóng gói sẵn, chỉ chờ đăng + nghiệm thu live.

## Hàng đợi ưu tiên trung bình

### T1. Hướng dẫn chọn máy dán cạnh 2018 — mốc giá hết hạn
- URL: https://daiphucvinh.com.vn/tin-tuc-su-kien/huong-dan-chon-may-dan-canh-phu-hop-nhat-voi-nhu-cau-679.html — `lastmod` 2018-08-07, crawl mẫu 21/12.
- Dấu hiệu: "Với khoảng hơn 100 triệu bạn sẽ mua được các dòng máy Compact, nhưng để sở hữu một chiếc dòng PRO bạn sẽ cần hơn gấp đôi số đó."
- Hành động đề xuất: cập nhật khung ngân sách theo mặt bằng hiện tại (nguồn: Hải Triều/báo giá thật) hoặc bỏ mốc tiền cụ thể, giữ tiêu chí chọn máy.

### T2. Cụm trang cưa bàn trượt tuyên bố giá/tồn kho, lastmod lệch nội dung
- URL: `/san-pham/gia-may-cua-ban-truot-555.html` và `/san-pham/bao-gia-may-cua-ban-truot-2-luoi-353.html` (`lastmod` 2020-02-25), `/san-pham/may-cua-ban-truot-tot-nhat-hcm-543.html` (`lastmod` 2018-08-18), crawl mẫu 21/12.
- Dấu hiệu: title live đã là "Máy Cưa Bàn Trượt 2 Lưỡi Quốc Dân 2025 - 2026", "Báo Giá Máy Cưa Bàn Trượt Holztek Chính Hãng - Giá Tốt Thị Trường", "...Giá Tốt, Chất Lượng Cao - Sẵn Hàng" kèm hotline trong meta — tuyên bố giá/tồn kho cần đúng tại thời điểm đọc, trong khi `lastmod` đứng yên từ 2018–2020.
- Hành động đề xuất: xác nhận model còn bán/tồn kho/tuyên bố giá; sửa thực chất phần nào thì đồng bộ `lastmod` phần đó.

### T3. Trang slug công nghệ, title báo giá 2025–2026
- URL: https://daiphucvinh.com.vn/tin-tuc-su-kien/cong-nghe-gia-cong-van-cnc-hien-dai-nhat-hien-nay-663.html — `lastmod` 2021-04-01, crawl mẫu 21/12.
- Dấu hiệu: title/H1 "BÁO GIÁ MÁY CNC CẮT VÁN CÔNG NGHIỆP 2025 - 2026 | Best Sale" lệch slug bài công nghệ; nội dung báo giá cần kiểm chứng mặt bằng hiện tại.
- Hành động đề xuất: kiểm nội dung thật bên trong; quyết định trang này là bài công nghệ hay trang báo giá, rồi làm mới theo đúng vai.

### T4. Listicle khung năm sắp sang năm mới — lịch refresh trước 2027
- URL: https://daiphucvinh.com.vn/top-4-may-cnc-3d-5-truc-hien-dai-hieu-qua-nhat-nganh-che-bien-go-nam-2025-2026 (`lastmod` 2025-07-26) và https://daiphucvinh.com.vn/top-5-may-hut-bui-cong-nghiep-ve-sinh-nha-xuong-tot-nhat-2026 (`lastmod` 2026-01-27), crawl mẫu 21/12.
- Dấu hiệu: khung "2025 - 2026" và "Tốt Nhất 2026" hết hạn khi sang 2027, đúng cửa sổ January 2027 core update nhấn freshness.
- Hành động đề xuất: lên lịch rà soát danh sách model cuối 12/2026–đầu 01/2027; chỉ đổi khung năm kèm sửa thực chất danh sách/thông số.

### T5. Trang tuyển dụng/việc làm — xác nhận còn hiệu lực
- URL: `/viec-lam-nganh-cnc-tai-ha-noi-co-hoi-cho-sales-ky-thuat-nam-2025` (`lastmod` 2025-12-16, slug gắn năm 2025) và 3 trang tuyển dụng 2026 (`lastmod` 2026-03-30, 2026-04-30, 2026-08-06).
- Hành động đề xuất: xác nhận vị trí còn tuyển không; hết hạn thì cập nhật trạng thái/gỡ theo quyết định riêng, không đổi ngày để giả tươi.

## Ưu tiên thấp / quyết định lưu trữ

- **Kho tin sự kiện 2016–2022:** phần lớn trong 82 bài tin là triển lãm, khai trương, tuyển dụng, khuyến mãi, chúc Tết đã qua (33 URL slug sự kiện, 10 URL tuyển dụng cũ, 2 khuyến mãi 2018). Không làm mới các bài này — chúng là hồ sơ lịch sử. Nếu muốn thu gọn sitemap/index, đó là quyết định lưu trữ riêng của Hải Triều (xóa là biện pháp cuối theo quy trình core update), không thuộc hàng đợi freshness.
- **Trang sản phẩm `lastmod` > 12 tháng (1.188/1.211):** không xếp hàng đợi hàng loạt theo tuổi. Chỉ đưa vào hàng đợi khi có dữ kiện model ngừng bán hoặc thông số trang sản phẩm đã thay đổi — dữ kiện này cần đối chiếu CMS/danh mục hiện hành, hiện ghi `unknown`.

## What to skip — không đụng

- 498 trang gốc `lastmod` 2025–2026 (bài Cường, bài hướng dẫn, sản phẩm mới): tươi, không dấu hiệu hết hạn trong rà soát này.
- 111 danh mục chuẩn hóa xong 21/11/2026 và cụm ép cong/hấp/sấy/cao khung cập nhật 17/12/2026: vừa làm mới thực chất.
- Bài nguyên lý evergreen (ví dụ nguyên lý gia nhiệt cao tần 2021): dữ kiện vật lý không hết hạn theo năm; chỉ sửa khi có dữ kiện kỹ thuật mới.
- Trang đang hiệu quả tốt không có dữ kiện hết hạn: giữ nguyên theo chuẩn D, kể cả khi `lastmod` cũ — không đổi ngày chay trước core update.

## Việc cần Hải Triều duyệt

1. Thứ tự triển khai hàng đợi cao C1–C5 (C3/C4 cần anh xác nhận chính sách/dịch vụ hiện hành trước).
2. Quyết định URL chính cho cặp trùng C2.
3. Lịch refresh T4 quanh mốc January 2027 core update.
4. Có rà soát lưu trữ kho tin sự kiện 2016–2022 hay giữ nguyên làm hồ sơ.
5. Khi có dữ kiện GSC (đọc số từ 26/12 theo quy trình core update), đối chiếu lại ưu tiên theo trang thật sự nhận traffic — hiện `unknown`.
