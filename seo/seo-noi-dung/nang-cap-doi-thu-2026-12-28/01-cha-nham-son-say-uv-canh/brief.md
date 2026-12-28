# Brief nâng cấp trang chà nhám sơn sấy UV cạnh WM-S4PL — 28/12/2026

Căn cứ: audit đối thủ 28/12/2026, ưu tiên cao 1 (Quốc Duy + SEMAC đẩy đồng bộ
chủ đề chà nhám sơn sấy UV cạnh 24–25/12; trang mình 1 H2, meta 144).
Chuẩn viết trung tâm A–K (khối định nghĩa A, best-for B, báo giá C, bảng
không gộp ô E, FAQ khớp schema, meta 150–160).
**Không sửa live, không push GitHub.** Gói này sẵn dán CMS chờ Hải Triều duyệt.

## Sản phẩm trong thư mục

1. `noi-dung-may-cha-nham-son-say-uv-canh-wm-s4pl.html` — nội dung `.dDescP`
   hoàn chỉnh: H2 tiêu đề, mở đầu, định nghĩa + phân định, TOC anchor, ảnh
   máy thật, 6 H2 câu hỏi, FAQ 8 câu (accordion `fv-faq` nguyên mẫu live),
   CTA sau FAQ, khối nguồn dữ kiện.
2. `meta-faq-schema.csv` — 1 dòng: URL, MetaTitle đề xuất, MetaDescription
   đề xuất, MetaKeyword (giữ nguyên live), SchemaNew (FAQPage JSON-LD bọc sẵn
   thẻ script, sinh tự động từ đúng FAQ hiển thị trong file HTML).
3. `brief.md` — file này.

## Dữ kiện thật đã crawl (28/12/2026, raw HTML trang live)

Trang: https://daiphucvinh.com.vn/san-pham/may-cha-nham-son-say-uv-canh-4-lan-14-cong-doan.html (200)

- Pane `#tabs-desc1`: thương hiệu Woodmaster - Trung Quốc, **mã WM-S4PL**,
  mới 100%, **bảo hành 12 tháng**, giá Liên hệ, sơ đồ chức năng 14 bước
  (1–3 chà nhám cạnh, 4 trục chổi, 5 phun sơn cao áp, 6 sấy UV, 7 phun,
  8 sấy, 9 chà nhám cạnh, 10 trục chổi, 11 phun, 12 sấy, 13 phun, 14 sấy).
- Pane `#tabs-tskt`: rộng 80–1500mm, dài ngắn nhất 200mm, dày 8–55mm,
  tốc độ 0–20m/ph, sấy 6kW×4, làm mát 0.4kW×4, motor phun 1.5kW×4,
  motor chà nhám 1.5kW×4, tổng 66.5KW, kích thước 9500×1300×1650mm,
  nặng 4000kg + ghi chú thông số có thể điều chỉnh trong giới hạn cho phép.
- FAQ live hiện 4 câu (hiển thị == FAQPage schema), vật liệu MDF/HDF/gỗ tự
  nhiên lấy từ FAQ này. Product schema: mpn/sku WM-S4PL.
- Ảnh máy thật trên trang (đã mở nhìn: máy WM-S4PL Woodmaster + sơ đồ bố trí
  công đoạn ghép dưới ảnh), bản nét cao `_22741.jpg` trả 200.
- Internal link đã kiểm 200 ngày 28/12/2026:
  - Hệ thống WM-EUV800: https://daiphucvinh.com.vn/san-pham/he-thong-may-cha-nham-son-say-2-canh-van-tu-dong-wm-euv800-11752.html
    (thông số so sánh crawl từ pane trang này: rộng 70–800mm, dày 5–80mm,
    0–20m/ph, tổng 52.5KW, 16000×1500×1550mm, hệ thống x2 máy 6 chức năng/máy,
    bảo hành 12 tháng).
  - Danh mục chà nhám sơn (máy chà nhám sơn lót): https://daiphucvinh.com.vn/san-pham/may-cha-nham-son-trung-quoc-va-dai-loan/
- CTA sao nguyên mẫu live (`fv-faq-cta`, data-fancybox/data-src="#trueModal"/
  data-modal="true"/href="javascript:;"/rel="nofollow"), bổ sung hotline
  0918 744 343 theo yêu cầu (số này không xuất hiện trong HTML live hiện tại,
  popup hotline do CMS render).

## Bất thường dữ kiện (giữ nguyên văn, chờ xác nhận — không tự sửa)

1. **Tổng công suất 66,5kW không khớp tổng thành phần công bố:**
   sấy 24 + làm mát 1,6 + phun 6 + chà nhám 6 = 37,6kW. Bài giữ nguyên
   66,5kW theo trang live và khuyên xưởng đối chiếu nguồn điện. Cần kỹ sư
   xác nhận con số đúng (thiếu hạng mục hay sai tổng) trước khi đăng.
2. **Thuật ngữ đầu phun lệch nhau:** pane ghi "trục phun sơn cao áp", sơ đồ
   trong ảnh máy ghi "phun sơn chân không". Bảng 14 công đoạn dùng nguyên văn
   pane ("cao áp"). Cần xác nhận đúng cơ chế phun.
3. **Mã WM-EUV800 lệch:** pane trang hệ thống ghi mã sản phẩm "WM-EUV80"
   (thiếu một số 0) trong khi tên trang/URL là WM-EUV800. Bài dùng WM-EUV800.
4. Product schema live khai `itemCondition: UsedCondition` và giá 0 trong khi
   pane ghi máy mới 100%, giá Liên hệ — ngoài phạm vi gói nội dung, báo để
   xử lý riêng ở tầng CMS/schema.

## Điểm cần Hải Triều xác nhận trước khi dán CMS

1. Tổng công suất đúng của WM-S4PL (66,5kW hay 37,6kW theo thành phần).
2. Đầu phun là cao áp hay chân không; ý nghĩa "4 lần" = 4 lượt phun + sấy
   (bài diễn giải theo đếm sơ đồ: 4 trục phun, 4 cụm sấy).
3. Khả năng xử lý biên dạng cạnh (thẳng/vát/bo/profile/cong) — trang live
   không công bố, bài viết trung thực dạng "gửi mẫu cạnh để kỹ sư xác nhận",
   không khẳng định. Có dữ kiện thật thì bổ sung vào bảng best-for.
4. MetaTitle đề xuất thêm mã WM-S4PL, bỏ hậu tố "- Thiết Bị Chế Biến Gỗ
   Chuyên Nghiệp" (title live 86 ký tự → đề xuất 77 ký tự). Đổi title là
   quyết định của anh; không duyệt thì giữ title live, meta description mới
   vẫn dùng được.
5. Cơ chế dán FAQ: file HTML chứa trọn FAQ hiển thị + CTA (có mốc comment
   đánh dấu điểm cắt). Nếu CMS tự sinh FAQ hiển thị từ SchemaNew thì chỉ dán
   phần trước mốc + nạp SchemaNew từ CSV, tránh FAQ trùng hai lần. FAQ nâng
   từ 4 lên 8 câu theo phân bổ chuẩn C (định nghĩa, chọn máy, quy trình,
   thông số, giá, mặt bằng/giao lắp, bảo hành, bảo dưỡng/lỗi).
6. Nội dung lỗi thường gặp và cột "vai trò" trong bảng 14 công đoạn là kiến
   thức quy trình sơn cạnh chung, không phải số liệu đo của riêng model —
   kỹ sư duyệt lại trước khi đăng.
7. Video: trang live không có video trong pane `#tabs-video` (pane trống),
   gói này không nhúng video. Có video vận hành thật của WM-S4PL thì bổ sung.

## Kết quả cổng kiểm (script tự chạy trên file HTML + CSV, 28/12/2026)

| Cổng | Kết quả |
|---|---|
| MetaDescription 150–160 ký tự | **160 ký tự — ĐẠT** (live hiện 144) |
| FAQ hiển thị == FAQ schema | **8 câu == 8 câu, khớp từng câu hỏi/đáp án — ĐẠT** (schema sinh từ chính FAQ hiển thị) |
| TOC anchor khớp H2 | **7 link TOC == 7 id H2, không gãy/trùng/thiếu — ĐẠT** |
| Inline style | **0 — ĐẠT** |
| H1 trong nội dung / bỏ cấp heading | 0 H1, 8 H2 (1 tiêu đề + 7 mục), H3 dưới H2 — ĐẠT |
| Định nghĩa khối A 40–60 từ | **59 từ — ĐẠT** |
| Đoạn đầu mỗi H2 40–60 từ | 53–60 từ cả 6 H2 nội dung — ĐẠT |
| Bảng 14 công đoạn không gộp ô | 14 dòng bước, 0 colspan/rowspan — ĐẠT |
| Cụm "chế biến gỗ" 5–8 lần | **5 lần** dạng biến thể tự nhiên — ĐẠT |
| Hotline 0918 744 343 + bảo hành 12 tháng | Có trong báo giá, so sánh, FAQ, CTA — ĐẠT |
| CTA sau FAQ đúng mẫu | Sau `fv-faq-item` cuối, đủ data-fancybox/data-src/data-modal/rel nofollow — ĐẠT |
| Link nội bộ + ảnh HTTP 200 | 4/4 URL (trang mình, WM-EUV800, danh mục chà nhám sơn lót, ảnh `_22741.jpg`) — ĐẠT |
| Độ dài nội dung | ~3.098 từ (trang live hiện ~2.224 từ tổng trang gồm menu/footer theo audit) |

Chưa kiểm được ở gói này: hiển thị thật sau khi dán qua CKEditor 4.8 và
popup hotline mở/đóng trên live — kiểm sau khi anh duyệt và dán, theo mục
5.7 chuẩn viết.
