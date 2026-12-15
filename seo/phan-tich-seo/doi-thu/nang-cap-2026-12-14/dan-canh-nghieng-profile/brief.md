# Brief Gói 1 — Dán cạnh nghiêng / profile (14/12/2026)

## Trang đích + crawl live
Crawl live lúc **2026-12-14 01:52 UTC (08:52 giờ VN)**:
1. https://daiphucvinh.com.vn/may-dan-canh-tu-dong-45-va-90-do-full-option-pro-45mf (PRO-45MF)
2. https://daiphucvinh.com.vn/may-dan-canh-tu-dong-90-45-do (PRO-945D)
3. https://daiphucvinh.com.vn/san-pham/may-dan-canh-13/ (danh mục)
Đối chiếu thêm: https://daiphucvinh.com.vn/san-pham/may-dan-canh-vat-45-do-chu-j/ (kiểm tra model profile/J-L của mình).

## Độ lệch so với báo cáo tuần (live thắng)
- Báo cáo ghi trang 90/45 độ "không FAQ schema" — live hiện tại **đã có FAQ hiển thị 3 câu + FAQPage schema 3 câu khớp nhau** (giống PRO-45MF). Gói này vì vậy là **mở rộng 3 → 7 câu** cho cả hai trang, giữ nguyên 3 câu cũ, thêm 4 câu từ dữ kiện live.
- Danh mục live khớp bản ContentNew plan v5 (4.603 từ, FAQ 8 câu hiển thị == schema 8). Ba đoạn H4 hỏi-đáp cũ trong thân bài (tắt nguồn điện, loại keo, mua máy cũ) vẫn còn trong nội dung — không thuộc khối fv-faq, giữ nguyên theo nguyên tắc "Giữ & tối ưu", không tự xóa.
- Meta danh mục live dài 169 ký tự (theo báo cáo tuần; crawl text không trích được nguyên văn meta cũ). Meta đề xuất mới lấy từ plan v5: 155 ký tự (xem dưới).
- Bảng thông số kỹ thuật chi tiết trên 2 trang sản phẩm không trích được giá trị qua crawl text (chỉ thấy tiêu đề mục) — nội dung mới chỉ dùng dữ kiện trích được từ live (đặc điểm, 10 chức năng, FAQ cũ, meta). **Khi đăng CMS phải giữ nguyên bảng thông số hiện có trên live**, chỉ thay/thêm phần nội dung + FAQ theo file gói này.

## Việc đã làm
### 1. PRO-45MF (`may-dan-canh-tu-dong-45-va-90-do-full-option-pro-45mf-noi-dung.html` + `-faq-schema.json` + `-preview.html`)
- Cấu trúc lại thành 3 H2 nội dung + H2 FAQ (trước: 1 H2 FAQ), mỗi H2 mở đầu bằng khối trả lời trực tiếp 49–55 từ.
- FAQ 3 → **7 câu** hiển thị == schema (giữ 3 câu cũ nguyên văn).
- Link nội bộ chèn: 3 (danh mục máy dán cạnh, PRO-945D, danh mục trong FAQ).

### 2. PRO-945D (`may-dan-canh-tu-dong-90-45-do-noi-dung.html` + `-faq-schema.json` + `-preview.html`)
- 3 H2 nội dung + H2 FAQ, khối trả lời trực tiếp đầu H2: 48–54 từ.
- FAQ 3 → **7 câu** hiển thị == schema (giữ 3 câu cũ nguyên văn; dữ kiện thêm: 10 chức năng, chuyển chế độ 1 chạm, công suất 13.6kW từ meta live, bảo hành 12 tháng).
- Link nội bộ chèn: 4 (danh mục ×2, PRO-45MF ×2).

### 3. Danh mục máy dán cạnh (`dm-may-dan-canh-13.csv` 18 cột/1 dòng + `dm-may-dan-canh-13-preview.html`)
- Thêm H2 "So sánh dán thẳng, dán nghiêng 45 độ và dán bọc profile" (khối trả lời trực tiếp 58 từ + bảng so sánh 4 tiêu chí) trước mục Showroom, kèm mục TOC liên kết.
- Thông số trong bảng chỉ lấy từ live: dòng thẳng ván 12–60mm/nẹp 0,4–3mm/tốc độ 10–23m/phút; dòng nghiêng ván 9–55mm/chỉ PVC 0,4–2mm; PRO-45MF 13–22m/phút, cạnh đứng 3–5mm; PRO-945D ván 18–25mm, chỉ 1–1.2mm.
- Cột profile: **không niêm yết model** vì không tìm thấy model dán bọc profile của mình trên live/workspace — ghi rõ "chưa công bố model… gửi mẫu để xác nhận" (chờ xác nhận, xem dưới).
- Link hai chiều: danh mục → PRO-45MF + PRO-945D (2 link mới trong bảng so sánh); hai trang sản phẩm → danh mục.
- Meta: cũ 169 ký tự (live) → mới **155 ký tự**: "Máy dán cạnh tự động 6–9 chức năng, keo EVA và PUR, dán ván dày 12–60mm cho xưởng nội thất ván công nghiệp. Xem thông số và cấu hình tại Đại Phúc Vinh CNC."
- Chỉ sửa cột ContentNew, Số từ, Việc còn lại; MetaDescription giữ nguyên văn bản plan v5 (155) làm bản đề xuất thay meta live 169. Token `[HE_THONG_SHOWROOM]` và `[THAM_KHAO_PRODUCT]` giữ nguyên dạng token.

## Số liệu tự kiểm chứng (script, không ước lượng)
| Trang | Từ trước → sau | FAQ hiển thị == schema | Meta |
|---|---|---|---|
| PRO-45MF | 207 → 807* | 7 == 7, khớp từng câu/trả lời | 150 (giữ nguyên) |
| PRO-945D | 244 → 812* | 7 == 7, khớp từng câu/trả lời | 160 (giữ nguyên) |
| Danh mục | 4.603 → 4.968 | 8 == 8, khớp từng câu/trả lời | 169 → 155 |

\* Số từ trang sản phẩm "trước" đếm trên phần biên tập trích được từ live (đặc điểm + chức năng + FAQ 3 câu), không gồm header/footer/bảng thông số không trích được; "sau" đếm trên file nội dung mới (không gồm bảng thông số live giữ nguyên khi đăng).
- Khối trả lời trực tiếp: PRO-45MF 55/51/49 từ; PRO-945D 54/50/48 từ; mục so sánh danh mục 58 từ — đều trong chuẩn 40–60.
- Link nội bộ mới: PRO-45MF 3, PRO-945D 4, danh mục 2 (chỉ tính link chèn trong gói này).
- HTML mới: 0 inline style; CSV đúng 1 dòng/18 cột.

## Dữ kiện chờ xác nhận (không đưa vào nội dung)
1. **Model dán bọc profile của Đại Phúc Vinh CNC**: có bán dòng này không, model/thông số gì? Nếu có, bổ sung vào cột profile của bảng so sánh; hiện để trạng thái chờ xác nhận.
2. Bảng thông số đầy đủ của PRO-45MF (độ dày ván/chỉ, công suất, kích thước) và PRO-945D (số nồi keo — live chỉ ghi "hệ thống nồi keo", tốc độ đưa phôi): cần đối chiếu khi đăng để không mất bảng cũ.
3. Nguyên văn meta description cũ của danh mục (169 ký tự) để lưu vết trước khi thay.

## Checklist thao tác CMS cho Hải Triều
- [ ] PRO-45MF: dán nội dung từ file `-noi-dung.html` vào phần mô tả, **giữ nguyên bảng thông số + ảnh hiện có**; thay SchemaLD FAQ bằng `-faq-schema.json` (7 câu); meta giữ nguyên.
- [ ] PRO-945D: tương tự; SchemaLD FAQ 7 câu; meta giữ nguyên.
- [ ] Danh mục: nhập dòng CSV (ContentNew + MetaDescription 155 ký tự); SchemaNew giữ nguyên 8 câu; kiểm tra token showroom/tham khảo render đúng.
- [ ] Sau đăng: mở live kiểm tra FAQ hiển thị đủ 7/7/8 câu, link hai chiều danh mục ↔ 2 trang 45/90 độ bấm được, TOC mục so sánh nhảy đúng.
- [ ] Xác nhận mục "chờ xác nhận" số 1 (model bọc profile) để quyết định bổ sung hay giữ nguyên câu chờ.

## Cập nhật 15/12/2026 — sửa lỗi cổng
- Gỡ BOM UTF-8 khỏi `dm-may-dan-canh-13.csv` (nội dung còn lại nguyên vẹn).
- Panel collapse sao chép từ live (`#collapseCollapsible1739005609393`, 2 anchor không trỏ tới H2) đã gỡ vỏ: tiêu đề "Chọn mua máy dán cạnh uy tín..." thành `<h4>` thường, thân panel giữ nguyên văn; preview HTML đồng bộ nguyên văn ContentNew. Kiểm chứng script cổng: hết anchor gãy.
