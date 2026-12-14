# Phân tích danh mục chính "MÁY CHÀ NHÁM" — hiện trạng, khoảng trống và đề xuất chuẩn hóa cây danh mục

Ngày phân tích: 14/12/2026. Phạm vi: danh mục chính https://daiphucvinh.com.vn/san-pham/he-thong-may-cha-nham-11/ cùng toàn bộ danh mục con và sản phẩm chà nhám trên site. Đây là báo cáo **phân tích + đề xuất** — không sửa nội dung live; mọi thay đổi taxonomy cần Hải Triều duyệt vì ảnh hưởng URL và lưới sản phẩm trong CMS.

## Nguồn dữ liệu và giới hạn đo

- Fetch trực tiếp trang live ngày 14/12/2026 bị timeout ở cả trang danh mục chính, danh mục con và sitemap, nên kiểm kê dựa trên các mốc crawl gần nhất còn kiểm chứng được:
  - Crawl toàn site 20/11/2026 (`audit-cum-2026-11-20/daiphucvinh.com.vn.jsonl`, 1.966 URL): danh sách URL + tiêu đề sản phẩm.
  - Audit danh mục 21/11/2026 (`audit-danh-muc-2026-11-21/categories.json` + `spec-data.json`): 111 danh mục, sản phẩm có bảng thông số trong nội dung từng danh mục (kèm thông số từng sản phẩm).
  - Kiểm chứng live sáng 14/12/2026 của gói nâng cấp chà nhám chổi: danh mục `may-cha-nham-choi-118` có đúng 15 sản phẩm có bảng thông số, khớp dữ liệu 21/11 cộng máy bắn cát — cho thấy dữ liệu 21/11 vẫn phản ánh đúng cấu trúc hiện tại ở danh mục này.
- "Danh mục con hiện tại" trong file kiểm kê là danh mục mà sản phẩm xuất hiện trong **bảng thông số tổng hợp** của trang danh mục. Lưới sản phẩm đầy đủ trong CMS có thể chứa thêm sản phẩm ngoài bảng thông số (ví dụ plan v5 ước tính `may-cha-nham-choi-118` ~30 sản phẩm từ link, trong khi bảng thông số chỉ có 15). Cần một lần crawl live thành công để chốt số lưới trước khi thi công chuyển danh mục.
- Đối chiếu: plan v5 (11 dòng danh mục chà nhám), bản đồ từ khóa (69 dòng chứa "chà nhám", tổng volume ghi trong bản đồ ≈ 12.200/tháng), đề xuất tái cấu trúc SPEC-122 trong `your_files/tai-cau-truc-danh-muc/`.

## 1. Hiện trạng cây danh mục

Nhóm cha "Máy chà nhám" gồm **12 danh mục**: 11 danh mục chà nhám + `may-chuot-go-83` (máy chuốt gỗ — họ hàng gần của chà nhám chổi, dùng đầu chổi nhám cho khâu hoàn thiện tinh/sơn lót). Kiểm kê được **149 URL sản phẩm** có "chà nhám" trong slug, phân loại theo bản chất máy như sau:

| Lớp máy | Số sản phẩm |
|---|---|
| Chà nhám thùng (drum, gồm veneer/piano/trục bào/2 mặt) | 45 |
| Chà nhám sơn lót (thùng sơn) | 18 |
| Chà nhám cạnh | 14 |
| Chà nhám chổi thùng (6/7/8/12 hàng trục) | 13 |
| Chà nhám chổi khác (2 bên, 2 cạnh, 2 mặt, trục đứng, 3 vùng, 4 hàng trục) | 12 |
| Chà nhám băng | 8 |
| Chà nhám tròn (cây tròn/song tròn/núm tròn) | 8 |
| Chà nhám chổi 4 mặt (8 trục ×2, 9 trục ×2, tự động ×1) | 5 |
| Chà nhám bo / giảm bén cạnh | 5 |
| Máy khác có đầu chà nhám (phay tubi/chép hình, tiện, dán cạnh) | 12 |
| Dây chuyền/hệ thống chà nhám sơn sấy | 3 |
| Phụ trợ (băng tải nạp phôi) | 2 |
| Cạo cước vân gỗ, chà nhám phôi ngắn, 2 mặt trên dưới (chưa rõ cơ cấu) | 4 |

Thành phần từng danh mục (sản phẩm trong bảng thông số; cột "link SP trên trang" là số link sản phẩm đếm được khi audit 21/11, gồm cả lưới/slider):

| Danh mục | Link SP trên trang | SP trong bảng thông số | Thành phần theo bản chất máy | Từ khóa chính (plan v5) |
|---|---|---|---|---|
| he-thong-may-cha-nham-11 (chính) | 52 | 10 | Chổi 4 mặt 2, chổi thùng 3, băng 2, thùng 2, sơn 1 | máy chà nhám thùng |
| may-cha-nham-thung-1300mm-59 | 34 | 12 | Thùng 12 | thông tin tổng hợp về máy chà nhám thùng 1300mm |
| may-cha-nham-thung-woodmaster | 29 | 16 | Thùng 13, **sơn lót 3** | máy chà nhám thùng trung quốc woodmaster |
| may-cha-nham-son-trung-quoc-va-dai-loan | 28 | 14 | Sơn lót 14 | máy chà nhám sơn trung quốc và đài loan uy tín hàng đầu |
| may-cha-nham-choi-118 | 30 | 15 (kiểm chứng live 14/12) | Chổi khác 6, **chổi thùng 5**, 4 mặt 2, **thùng 1**, bắn cát 1 | máy chà nhám chổi |
| may-cha-nham-canh-62 | 35 | 10 | Cạnh 7, **băng 3** | máy chà nhám cạnh |
| may-cha-nham-tron-114 | 30 | 8 | Tròn 6, **bo 1** (+1 song tròn từng bị đếm nhầm lớp) | máy chà nhám tròn |
| may-cha-nham-bang | 31 | 3 | Băng 3 | máy chà nhám băng |
| may-cha-nham-bo-60 | 27 | 4 | Bo/giảm bén 4 | máy chà nhám bo |
| may-cha-nham-thung-6-tac-57 | 31 | 5 | Thùng 5 | top 3 máy chá nhám thùng 6 tấc tốt nhất 2025 |
| may-cha-nham-thung-9-tac-58 | 30 | 4 | Thùng 4 | máy chà nhám thùng 9 tấc chất lượng cao |

Ba nhận xét cấu trúc quan trọng nhất:

1. **Danh mục chính đang đóng vai "trang trưng bày" chứ không phải trang họ:** từ khóa chính ghi "máy chà nhám thùng" nhưng bảng thông số chứa đủ 5 lớp máy; trong khi cụm thùng đã có 4 danh mục con theo khổ/thương hiệu. Từ khóa generic "máy chà nhám" (5.000/tháng trong bản đồ) đang hiển thị tại đây — vai trò đúng của trang này là trang họ generic, không phải trang thùng.
2. **Danh mục chổi lẫn chổi thùng đúng như Hải Triều chỉ ra:** 5/15 sản phẩm bảng thông số của `may-cha-nham-choi-118` là chổi thùng đa trục khổ rộng (6 trục 1300 ×2, 7 trục, 8 hàng trục 1000, 8 trục tải nặng 1100), cộng 1 máy chà nhám thùng 8 trục (drum) và 1 máy bắn cát xả lót. Trong khi đó toàn site có **13 máy chổi thùng** nhưng 8 máy không nằm trong bảng thông số của bất kỳ danh mục nào.
3. **54/149 sản phẩm không nằm trong bảng thông số của danh mục chà nhám nào** (kể cả 12 máy khác họ): nội dung danh mục hiện chỉ "kể tên" khoảng 95 sản phẩm; phần còn lại vô hình trong nội dung biên tập dù vẫn có trang sản phẩm.

## 2. Sản phẩm đặt sai hoặc lẫn danh mục

13 trường hợp lẫn rõ trong bảng thông số (chi tiết từng sản phẩm ở file kiểm kê):

- **Trong may-cha-nham-choi-118 (6):** 5 máy chổi thùng (may-cha-nham-choi-tai-nang, choi-thung-6-truc-1300mm-wm-1300-s6b, choi-thung-6-truc-1300mm, choi-thung-7-truc-hoan-thien-527, choi-thung-8-hang-truc-1000mm) và 1 máy thùng drum (may-cha-nham-thung-8-truc-1300mm). Máy bắn cát xả lót WM-16PC2 là trường hợp biên — họ chổi nhưng chức năng xả lót sơn, cần quyết định vị trí.
- **Trong may-cha-nham-canh-62 (3):** máy chà nhám băng đứng 1200mm, băng nằm 2400mm, băng nằm 2500mm — cả ba thuộc họ băng, và chính là các trang đang hiển thị cho từ khóa "máy chà nhám băng/chà nhám tăng".
- **Trong may-cha-nham-thung-woodmaster (3):** 3 máy chà nhám sơn 2 trục (630/1000/1300mm) nằm trong danh mục thùng theo thương hiệu.
- **Trong may-cha-nham-tron-114 (1):** máy chà nhám bo tròn giảm bén cạnh — thuộc họ bo/giảm bén.

Ngoài ra 4 trang sản phẩm đang hiển thị cho từ khóa nhưng bản đồ ghi "không còn nằm trong lưới danh mục nào": máy chà nhám chổi 4 mặt 8 trục Salida (479), máy chà nhám cạnh cong GF-506NE (101), máy chà nhám thùng trục bào 3 trục 1300mm, máy chà nhám veneer 2 trục WM-1300RRV — cần đưa lại vào lưới đúng danh mục.

## 3. Khoảng trống bao phủ

### 3.1 Nhóm máy có sản phẩm nhưng chưa có danh mục con / trang đích riêng

| Nhóm máy | Sản phẩm thật | Hiện trạng | Từ khóa liên quan trong bản đồ |
|---|---|---|---|
| **Chà nhám chổi thùng** (6/7/8/12 hàng trục, khổ 600–1300) | 13 | Lẫn trong choi-118 (5), 8 máy không trong bảng thông số nào | "máy chà nhám chổi thùng" 50/tháng — **chưa gán được**; "máy chà nhám chổi 6 trục" 50 hiển thị bằng trang sản phẩm |
| **Chà nhám chổi 4 mặt** (8/9 trục) | 5 | 2 ở danh mục chính, 2 ở choi-118, 1 mồ côi | "máy chà nhám chổi" 50 đang hiển thị bằng SP 4 mặt 8 trục mồ côi |
| **Thùng khổ 700/1000mm** | 11 (gồm 2 mặt, veneer 700/1000) | Không danh mục khổ riêng; nằm rải rác | "máy chà nhám thùng 1000mm", "1m", "1m3" chưa gán đúng |
| **Thùng veneer / piano / trục bào** | ~9 trong họ thùng | Chưa có khối nội dung riêng trong danh mục 1300mm | "máy chà nhám veneer", "thùng veneer" hiển thị bằng trang sản phẩm |
| **Bo cong / giảm bén cạnh** | 5 (2 giảm bén rõ tên) | Danh mục bo-60 có nhưng bảng thông số mới 4, nội dung 0 từ biên tập (audit 21/11) | "máy chà nhám bo" chưa có volume đo trong bản đồ; chưa có từ khóa "giảm bén/bo cong" |
| **Chà nhám phôi ngắn, cạo cước** | 1 + 1 | Không danh mục | Chưa có từ khóa trong bản đồ |

### 3.2 Từ khóa chà nhám chưa có trang đích đúng (bản đồ 69 dòng)

- **14 dòng "chưa gán được"**, đáng chú ý theo volume ghi trong bản đồ: "chà nhám gỗ" 500, "máy chà nhám rung" 500, "máy chà nhám chổi thùng" 50, "máy chà nhám thùng 1300mm", "máy chà nhám thùng 6 tấc" 50 (hai từ khóa sau đã có danh mục con tồn tại nhưng chưa được gán làm trang đích), "quy trình chà nhám gỗ" 50 (ý định thông tin — hợp bài định nghĩa).
- **16 dòng đang hiển thị bằng trang sản phẩm** thay vì danh mục, lớn nhất: "máy chà nhám băng" 500, "chà nhám băng" 50, "máy chà nhám chổi 6 trục" 50, "máy chà nhám 2 mặt/thùng 2 mặt" 50.
- **Nhóm ý định chưa có sản phẩm tương ứng trong kiểm kê:** "máy chà nhám cầm tay" 500 + "máy chà nhám gỗ cầm tay" 500 (đang trỏ về danh mục chính/cạnh), "máy chà nhám rung" 500, "máy chà nhám điện", "máy chà nhám đánh bóng", "máy chà nhám vuông/rung vuông". Kiểm kê 149 sản phẩm không thấy dòng cầm tay/rung cầm tay — đây là khoảng trống **sản phẩm**, không chỉ khoảng trống nội dung; chỉ viết nội dung định nghĩa nếu Hải Triều xác nhận có hàng hoặc chủ trương phủ từ khóa bằng nội dung giáo dục.
- Đối chiếu SPEC-122: đề xuất cũ giữ nguyên 111 URL, không tạo danh mục mới, không tách thêm họ chà nhám thùng theo khổ — đúng ở phía từ khóa. Điểm mới của phân tích này là bằng chứng phía sản phẩm: họ chổi thùng có 13 sản phẩm thật và từ khóa riêng chưa có trang đích, đủ điều kiện xét tạo danh mục con mà SPEC-122 chưa xét tới.

## 4. Đề xuất cây danh mục chuẩn hóa (chờ Hải Triều duyệt)

Nguyên tắc: giữ nguyên URL hiện có tối đa; chỉ tạo mới 1 danh mục con; đổi vai trò/tên hiển thị thay vì đổi slug.

| Danh mục | Hành động | Từ khóa chính đề xuất | Sản phẩm sẽ chứa |
|---|---|---|---|
| he-thong-may-cha-nham-11 | **Đổi vai trò** thành trang họ generic; bảng thông số chọn đại diện mỗi lớp máy + link xuống danh mục con | máy chà nhám | Đại diện 10–12 model tiêu biểu các lớp |
| **may-cha-nham-choi-thung (MỚI)** | **Tạo mới**, tách khỏi choi-118 | máy chà nhám chổi thùng | 13 (6/7/8/12 hàng trục; phân nhóm theo số trục trong nội dung) |
| may-cha-nham-choi-118 | Giữ, thu hẹp phạm vi: chổi cạnh/2 bên/trục đứng/2 mặt + 4 mặt | máy chà nhám chổi | 17 (12 chổi khác + 5 chổi 4 mặt); tách 4 mặt thành danh mục riêng khi có thêm model hoặc khi từ khóa 4 mặt được đo có volume |
| may-cha-nham-thung-6-tac-57 / 9-tac-58 / 1300mm-59 | Giữ; bổ sung khối veneer/piano/trục bào/2 mặt vào 1300mm-59 | máy chà nhám thùng 6 tấc / 9 tấc / 1300mm | 6 / 4 / 24 |
| may-cha-nham-thung-woodmaster | **Cân nhắc gộp** vào các danh mục khổ (danh mục theo thương hiệu chồng chéo danh mục theo khổ, đang lẫn 3 máy sơn); nếu giữ thì đổi vai trò trang thương hiệu và đưa máy sơn ra | — (gộp) hoặc máy chà nhám thùng woodmaster | 13 thùng Woodmaster |
| may-cha-nham-son-trung-quoc-va-dai-loan | Giữ URL, **đổi tên hiển thị** thành "Máy chà nhám sơn lót" | máy chà nhám sơn lót | 18 |
| may-cha-nham-bang | Giữ, đưa 3 máy băng từ canh-62 về, bổ sung bảng thông số đủ 8 máy | máy chà nhám băng | 8 |
| may-cha-nham-canh-62 | Giữ, đưa máy băng ra; khối nội dung cạnh cong | máy chà nhám cạnh | 14 |
| may-cha-nham-bo-60 | Giữ, đưa máy bo tròn giảm bén từ tron-114 về; nội dung bo cong/giảm bén | máy chà nhám bo (phụ: giảm bén cạnh, bo cong) | 5 |
| may-cha-nham-tron-114 | Giữ, đưa máy bo ra | máy chà nhám tròn | 8 |
| may-chuot-go-83 | Giữ ngoài cây chà nhám, liên kết chéo hai chiều với choi-118 và danh mục chổi thùng mới | máy chuốt gỗ | (theo danh mục hiện tại) |

Khổ thùng 700/1000mm (11 sản phẩm): chưa đề xuất danh mục riêng; đưa vào lưới + bảng thông số của danh mục chính và 1300mm-59 theo khổ gần nhất, đo lại từ khóa "thùng 1000mm/1m" ở chu kỳ RB-04 rồi quyết định.

## 5. Kế hoạch bổ sung nội dung theo ưu tiên

Chuẩn áp dụng mọi trang: khối trả lời trực tiếp 40–60 từ đầu mỗi H2, FAQ hiển thị == FAQ schema (danh mục 8 câu), meta description 150–160 ký tự, thông số chỉ từ trang sản phẩm thật.

1. **Tạo danh mục máy chà nhám chổi thùng** (sau khi duyệt cây): nội dung đầy đủ theo chuẩn danh mục, phân nhóm 6/7/8/12 hàng trục, bảng thông số 13 máy, FAQ 8; chuyển 5 máy chổi thùng khỏi choi-118 và đưa 8 máy còn lại vào lưới. Đây là khoảng trống lớn nhất cả về sản phẩm lẫn từ khóa.
2. **Viết lại vai trò danh mục chính** thành trang họ "máy chà nhám": phân loại toàn hệ (thùng/chổi thùng/chổi/cạnh/băng/bo/tròn/sơn lót), link xuống từng danh mục con, giữ các từ khóa generic đang hiển thị tại đây.
3. **Củng cố may-cha-nham-bang** để lấy lại từ khóa "máy chà nhám băng" 500/tháng từ trang sản phẩm: nội dung danh mục + bảng thông số 8 máy + liên kết nội bộ từ các trang băng nằm/đứng.
4. **Đổi tên hiển thị + nội dung danh mục sơn lót**, đưa 3 máy sơn từ woodmaster về; gán lại từ khóa "máy chà nhám thùng 1300mm/6 tấc" về đúng danh mục con đã tồn tại.
5. **Nội dung bo cong/giảm bén** trong bo-60 (định nghĩa giảm bén, phân biệt bo cạnh và bo tròn), bổ sung 5 máy vào bảng thông số.
6. **Khối veneer/piano/trục bào** trong thung-1300mm-59; đưa 4 trang sản phẩm mồ côi trở lại lưới danh mục.
7. **Bài định nghĩa** cho ý định thông tin chưa có trang: "quy trình chà nhám gỗ", và — chỉ khi Hải Triều xác nhận chủ trương — nội dung định nghĩa cho cầm tay/rung (không khẳng định có hàng).

## 6. Điểm chờ Hải Triều xác nhận

1. Duyệt cây đề xuất mục 4, đặc biệt: tạo mới danh mục chổi thùng; gộp hay giữ danh mục thùng Woodmaster; đổi tên hiển thị danh mục sơn lót.
2. Lưới sản phẩm live đầy đủ của từng danh mục (bảng thông số mới phủ 95/149 sản phẩm) — cần crawl live thành công hoặc xuất dữ liệu CMS để chốt danh sách chuyển danh mục.
3. Hai máy "chà nhám 2 mặt trên dưới" (11719/11720): cơ cấu chổi hay băng? Spec ghi băng nhám 1590×150mm, bản rộng 100mm.
4. Máy bắn cát xả lót WM-16PC2 và máy cạo cước 5 trục: xếp vào họ chổi, họ sơn lót hay chuốt gỗ?
5. Có hàng máy chà nhám cầm tay/rung cầm tay không (từ khóa 500 + 500/tháng đang không có sản phẩm tương ứng)?
6. Máy chà nhám chổi 4 mặt có bo góc được không (điểm chờ từ gói nâng cấp 14/12, ảnh hưởng nội dung danh mục chổi).

## Sản phẩm kèm theo

- `kiem-ke-san-pham-may-cha-nham-2026-12-14.csv`: 149 sản phẩm — tên, URL, model, danh mục con hiện tại (bảng thông số), phân loại bản chất máy, số trục, danh mục con đề xuất, ghi chú lẫn/mồ côi.
