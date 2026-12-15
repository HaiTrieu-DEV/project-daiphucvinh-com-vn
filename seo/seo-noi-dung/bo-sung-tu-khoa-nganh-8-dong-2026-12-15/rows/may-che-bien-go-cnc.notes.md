# Bổ sung lớp từ khóa ngành — Máy chế biến gỗ CNC (may-che-bien-go-cnc.csv)

Ngày sửa: 15/12/2026. File: `may-che-bien-go-cnc.csv` (18 cột plan v5, 1 dòng dữ liệu). Chỉ sửa `ContentNew`, `SchemaNew` (đồng bộ FAQ) và cột `Số từ biên tập hiện tại`; ghi bằng Python csv, UTF-8 không BOM. Cách đếm cụm ngành: văn bản hiển thị trong `ContentNew` (bóc thẻ HTML, không tính `title`/`alt`/URL).

## Số đếm trước / sau

| Chỉ số | Trước | Sau |
|---|---|---|
| Cụm "chế biến gỗ" (hiển thị) | 3 | **7** |
| — máy chế biến gỗ | 3 | 3 |
| — ngành chế biến gỗ | 0 | 1 |
| — xưởng chế biến gỗ | 0 | 2 |
| — dây chuyền chế biến gỗ | 0 | 1 |
| — nhà máy chế biến gỗ | 0 | 0 |
| Số từ `ContentNew` (= cột "Số từ biên tập hiện tại") | 3.209 | **3.225** (+16) |
| FAQ hiển thị / SchemaNew | 8 / 8, khớp 1:1 | 8 / 8, khớp 1:1 |
| MetaDescription | 157 ký tự | 157 ký tự (không đổi) |

Ba lần có sẵn (giữ nguyên): anchor "máy chế biến gỗ" ở đoạn mở đầu; "ngành máy chế biến gỗ từ năm 2008" ở mục "Vì sao mua…"; cùng câu đó trong FAQ 7.

## Vị trí đã sửa (4 chỗ, viết lại câu cho mượt)

1. **Mở đầu** (đoạn 2, sau khối trả lời đầu bài): "Mua nhầm dòng CNC là sai lầm đầu tư tốn kém nhất của xưởng vừa và nhỏ" → "…của **các xưởng chế biến gỗ** vừa và nhỏ".
2. **Mục ứng dụng — H3 "Máy CNC nesting — chuyên cắt ván nội thất"**: "đây là thiết bị trung tâm của dây chuyền, thay thế đồng thời cưa cắt ván…" → "đây là thiết bị trung tâm của **dây chuyền chế biến gỗ**, thay thế…". Ngữ cảnh đi kèm đúng sự thật: xưởng nội thất ván MDF, HDF, melamine ngay trước đó.
3. **CTA giữa bài** (hộp `fv-faq-cta` sau mục "Nên bắt đầu từ dòng máy CNC gỗ nào?"): "Chưa rõ xưởng mình nên bắt đầu từ dòng CNC nào?" → "Chưa rõ **xưởng chế biến gỗ của mình** nên bắt đầu từ dòng CNC nào?".
4. **FAQ 6 "Máy CNC gỗ là gì?"**: câu kết đáp án "…năng suất vượt trội so với máy truyền thống." → "…so với máy truyền thống **trong ngành chế biến gỗ**." Đã đồng bộ nguyên văn sang `SchemaNew` (cùng câu hỏi/câu trả lời).

Không thêm link mới; không chèn cụm trơ trọi — cả 4 chỗ đều là viết lại câu sẵn có trong ngữ cảnh thật của bài CNC gỗ.

## Cổng giữ nguyên (đã tự đếm/kiểm lại sau khi ghi file)

- FAQ hiển thị == SchemaNew: 8 câu, khớp từng câu hỏi/câu trả lời (parse JSON schema đối chiếu với HTML FAQ).
- MetaDescription không đổi: 157 ký tự.
- TOC anchor: 9 link `.fv-toc` khớp 9/9 `id` H2 mục (10 H2 gồm tiêu đề bài), không gãy, không trùng `id`; không thêm/xóa H2, không đổi `id`/tiêu đề heading nào.
- 0 inline style (`style=` = 0).
- Bảng không đổi: 2 bảng (bảng đối chiếu + bảng `fv-spec`) giữ nguyên nguyên văn trước/sau.
- Khối trả lời đầu mỗi H2 không bị chạm: cả 4 chỗ sửa nằm ngoài đoạn đầu của các mục H2 (đoạn mở đầu thứ hai, đoạn H3 nesting, CTA, đáp án FAQ).
- Các cột còn lại của CSV không đổi; file vẫn 18 cột, 1 dòng, UTF-8 không BOM.

## Ghi chú ngoài phạm vi (không tự sửa)

Bài vốn đã có 2 anchor link "máy chế biến gỗ" → `/san-pham/` (mở đầu + mục "Vì sao mua…"), trong khi chuẩn lớp từ khóa ngành (mục 8) ghi anchor đầu ngành tối đa 1 link/bài. Giữ nguyên theo phạm vi đợt này (chỉ bổ sung ngữ cảnh ngành, không gỡ link sẵn có); cần quyết định riêng nếu muốn đưa về 1 anchor.

## Rà soát dấu hiệu văn phong AI — 15/12/2026

Baseline trước rà soát: điểm AI 11,1 (ngưỡng WARN 10), gạch dài — 25 lần, từ sáo "vượt trội"×1, in đậm 24 thẻ (7,4/1.000 từ), 3.225 từ. Cách sửa: viết lại câu gạch dài chèn ngoặc/giải thích bằng dấu phẩy, ngoặc đơn, hai chấm hoặc tách câu, giữ nguyên ý/dữ kiện; không xóa sạch gạch dài.

### Chỗ đã sửa (14 câu, gỡ 17 gạch dài)

1. Mở đầu: "gồm 6 dòng máy điều khiển bằng máy tính — phay router, … và đục CNC — mỗi dòng phụ trách…" → hai chấm liệt kê + tách câu "Mỗi dòng phụ trách một công đoạn riêng."
2. Mở đầu: "CNC không phải một chiếc máy — đó là một họ công nghệ…" → tách câu "…một chiếc máy. Đó là một họ công nghệ…".
3. Mở đầu: "tại Đại Phúc Vinh CNC — thuộc hệ thống [anchor máy chế biến gỗ] của tập đoàn — để anh/chị…" → ngoặc đơn "(thuộc hệ thống … của tập đoàn) để anh/chị…". Anchor giữ nguyên.
4. H3 gia công trung tâm: "router phẳng không xử lý được — từ chân bàn ghế cong…" → dấu phẩy.
5. H3 khoan CNC: "trong một lần gá — khâu quyết định tốc độ…" → tách câu ". Đây là khâu quyết định…".
6. H3 tiện/đục: "Máy đục CNC nhiều đầu — tiêu biểu là các dòng phay CNC 4 trục 16 dao — chạm khắc…" → ngoặc đơn "(tiêu biểu là các dòng …) chạm khắc…".
7. Xưởng ván công nghiệp: "khâu tạo phôi chi tiết — phần chiếm nhiều nhân công…" → dấu phẩy.
8. Lợi ích CNC: "(chi tiết thứ 1.000 giống hệt chi tiết đầu tiên — điều kiện tiên quyết…)" → dấu phẩy trong ngoặc.
9. Checklist kỹ sư (câu dẫn): "khung tham chiếu chung cho mọi dòng máy — thông số cụ thể từng model…" → tách câu.
10. Checklist, mục độ chính xác lặp lại: "đo đối chiếu — đây là thông số quyết định…" → tách câu ". Đây là thông số…".
11. Lỗi quản lý file: "CNC chạy bằng file — đặt tên file tùy tiện…" → tách câu.
12. Checklist đọc thông số, tốc độ trục: "chạy ở dải tốc độ thấp hơn — cần đối chiếu khuyến nghị…" → dấu phẩy.
13. Checklist đọc thông số, so sánh chéo: "hai cơ chế gia công khác nhau — chỉ so sánh thông số…" → tách câu.
14. FAQ 5 (liên thông dữ liệu): "Được — đây là xu hướng nhà máy thông minh:" → "Được. Đây là xu hướng nhà máy thông minh:". Đã đồng bộ nguyên văn sang `SchemaNew`.
15. FAQ 6 (máy CNC gỗ là gì): "năng suất vượt trội so với máy truyền thống trong ngành chế biến gỗ" → "rút ngắn thời gian gia công so với máy truyền thống trong ngành chế biến gỗ". Đã đồng bộ nguyên văn sang `SchemaNew`; cụm "chế biến gỗ" giữ nguyên 7 lần.

### Gạch dài còn lại (8 lần, giữ có chủ đích)

- 5 tiêu đề H3 dạng "Tên dòng máy — đặc điểm" (router, nesting, gia công trung tâm, khoan CNC, tiện/đục CNC).
- 2 lần trong blockquote trích dẫn kinh nghiệm kỹ sư (gạch trong câu trích + gạch ghi nguồn).
- 1 lần trong CTA giữa bài (không đổi CTA theo kỷ luật đợt này).

### Kết quả sau rà soát

- Gạch dài: 25 → **8**; từ sáo: 1 → **0** ("vượt trội" đã thay bằng dữ kiện cụ thể, không thêm từ sáo mới).
- Số từ `ContentNew`: 3.225 → **3.213** (−12; chủ yếu do gạch dài đứng riêng bị tính là một "từ" khi đếm, cộng thêm "Đây là" ở 2 chỗ tách câu). Cột `Số từ biên tập hiện tại` đã cập nhật 3213.
- Cụm "chế biến gỗ" hiển thị: **7 lần** (≥ ngưỡng cổng 4), không đổi.
- 2 anchor "máy chế biến gỗ" → `/san-pham/` giữ nguyên theo chốt của Hải Triều (mở đầu + mục "Vì sao mua…"), không gỡ.
- Không đổi thông số, meta (MetaDescription 157 ký tự), TOC anchor, bảng, CTA; FAQ hiển thị == SchemaNew 8/8 sau đồng bộ; CSV UTF-8 không BOM, 18 cột.
- Đã đồng bộ: dòng tương ứng trong `8-dong-da-bo-sung.csv` khớp CSV rows; zip `dm-may-che-bien-go-cnc-lam-moi-2026-12-07.zip` cập nhật CSV + preview HTML (ContentNew mới nguyên văn đúng 1 lần) + brief, đóng lại cùng tên/cấu trúc 3 file.
- Kiểm chứng bằng `kiem-tra-goi-danh-muc.py` trên CSV rows: xem kết quả chạy kèm báo cáo đợt này (0 FAIL, điểm AI dưới 7).
