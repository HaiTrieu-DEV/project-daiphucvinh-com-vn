# Gói làm mới C1 + C2 — tóm tắt và điểm cần chốt (21/12/2026)

Hải Triều duyệt làm mới hai mục đầu hàng đợi freshness
(`seo/phan-tich-seo/hang-doi-freshness-2026-12-21.md`) ngày 21/12/2026.
Hai gói soạn sẵn sàng dán, **chưa sửa live, chưa đăng** — chờ anh duyệt
nội dung và chốt các điểm dưới đây.

| Gói | File | Gate (chạy lại độc lập 21/12) |
|---|---|---|
| C1 Top 6 CNC nesting | `c1-top-6-cnc-nesting.md` + `c1-gate.csv` | 11 PASS, 0 WARN, 0 FAIL |
| C2 Top 10 máy chế biến gỗ | `c2-top-10-may-che-bien-go.md` + `c2-gate.csv` | 10 PASS, 1 WARN, 0 FAIL |

WARN duy nhất của C2: đoạn giới thiệu H2 FAQ 17 từ (ngoài khoảng 25–90) —
mức WARN đã chốt chấp nhận cho H2 FAQ từ 15/12/2026, ghi rõ trong gói.

## C1 — Top 6 CNC nesting (bỏ khung 2021)

- Bài cũ `top-6-may-cnc-nesting-dang-dau-tu-nhat-2021.html` còn live (200),
  title/H1/meta nguyên "2021". Gói giữ nguyên slug, title/meta 2026 vì nội
  dung sửa thực chất (đủ điều kiện kỷ luật freshness).
- 6 model mới, thông số truy vết raw HTML `#tabs-desc1`/`#tabs-tskt` trang
  sản phẩm live 21/12/2026, ảnh og:image kiểm 200 và nhìn nhãn model khớp:
  MK4, HT-R1M, PRO-R4F, PRO-R1V9F, WM-0820AI-RT2D, WM-0630AI-R2D.
- Cập nhật chiều 21/12/2026 theo 2 model mới Hải Triều bổ sung:
  WM-0820AI-RT (`may-phay-long-cnc-router-cong-nghe-ai-wm-0820ai-rt`, 200)
  và WM-0820AI-RT2D
  (`may-phay-long-cnc-router-cong-nghe-ai-2-ban-lam-viec-kep-wm-0820ai-rt2d`,
  200), sitemap lastmod 2026-12-21. URL WM-2060AI-R2D kiểm chứng 301 →
  trang WM-0820AI-RT2D, nên gói thay WM-2060AI-R2D bằng WM-0820AI-RT2D
  (bàn 800x2000 mm x 2, dày tối đa 30 mm, motor 12 kW x 2, tổng 36 kW,
  rulo kép tải nặng) trong nội dung, bảng so sánh, `fv-spec`, FAQ/schema và
  link nội bộ; mã cũ chỉ còn nhắc dạng mã đã chuyển sang mã hiện hành.
  WM-0820AI-RT là bản 1 bàn cùng cấu hình (3500x1900x2350 mm, 2200 kg,
  tổng 17 kW), trùng vai AI lọng với WM-0820AI-RT2D nên không vào top 6,
  chỉ nhắc như biến thể 1 bàn trong mục WM-0820AI-RT2D. Gói C2 không nhắc
  WM-2060AI-R2D nên không ảnh hưởng, không sửa C2.
- Catalogue WM-2060AI-R2D làm 18/12/2026 nay là mã cũ — ghi nhận trong gói
  C1 mục Chờ xác nhận, chưa tự làm lại catalogue.
- Loại khỏi danh sách cũ: HT-R4F (trang sản phẩm ghi bảo hành "Ngừng KD"),
  HT-R4 (trùng vai 4 đầu thường với MK4), PRO-1A (đã đổi mã PRO-R1AF, trùng
  vai 1 đầu ATC full line với PRO-R1V9F). Cả 6 URL cũ đều còn 200.
- Phân vai: từ khóa chính "top máy cnc nesting đáng đầu tư" (góc chọn mua),
  không giành "máy cnc nesting" của danh mục `/san-pham/may-cnc-nesting/`.
- Cập nhật thông số WM-0630AI-R2D theo duyệt của Hải Triều 21/12/2026:
  crawl lại raw HTML trang sản phẩm xác nhận khổ làm việc 3000x650x100 mm,
  máy 12100x2700x2700 mm, cắt 10 m/phút, công suất 45 kW, 6400 kg, mũi
  cắt 6-8 mm; đã thay mọi chỗ bài ghi "chưa công bố" cho model này (bảng
  so sánh, `fv-spec`, mục model, bảng tình huống, checklist điện/mặt bằng,
  FAQ khổ ván hiển thị + schema), gate chạy lại 11 PASS, 0 WARN, 0 FAIL.
- Bài 3.918 từ sau cập nhật thông số WM-0630AI-R2D, FAQ 8 == schema, MetaDescription
  157 ký tự, "chế biến gỗ" 7 lần, gate chạy lại 11 PASS, 0 WARN, 0 FAIL.

## C2 — Tiền đề trùng lặp sai: cả hai URL đã 301 về danh mục gốc

Crawl raw HTML 21/12/2026, kiểm chứng lại độc lập bằng `curl -I`:

- `tin-tuc-su-kien/top-10-loai-may-che-bien-go-pho-bien-nhat-hien-nay.html`
  → **301 → `/san-pham/`**
- `san-pham/top-10-loai-may-che-bien-go-duoc-ua-chuong-nhat-hien-nay.html`
  → **301 → `/san-pham/`**

Title/H1/meta "Máy Chế Biến Gỗ : Giải Pháp Toàn Diện Nâng Tầm Sản Xuất Nội
Thất 2026" và ~5.070 từ là của trang đích `/san-pham/` (không canonical,
0 FAQ/schema), không phải hai bài top-10 — hai bài gốc không còn tồn tại để
so trùng. Vấn đề thật còn lại: **sitemap vẫn khai hai URL đã 301** với
lastmod 2020. Không thấy link nội bộ trỏ vào hai URL trên trang chủ,
`/san-pham/` và 10 danh mục đã crawl; traffic/GSC/backlink `unknown`.

Gói C2 vẫn soạn trọn cho **phương án A (đề xuất)**: khôi phục URL tin tức
làm bài top-10, URL sản phẩm giữ 301 đổi đích về bài tin tức, bỏ URL sản
phẩm khỏi sitemap. Phân vai: danh mục `/san-pham/` giữ từ khóa đầu "máy chế
biến gỗ", bài giữ "top 10 máy chế biến gỗ" góc chọn theo tình huống xưởng,
xếp theo công đoạn, không tuyên bố thứ hạng bán chạy. Top-10 bản v2
(cập nhật model 24/12/2026 theo yêu cầu Hải Triều): CNC nesting HT-R1V9M,
panel saw TECTRA-290F, dán cạnh PRO-720M + bản keo PUR PRO-720MB, khoan CNC
6 mặt HT-6SD-M2HA, chà nhám thùng WM-1300RRP, bào 4 mặt WM-516GH, hấp mềm
ép uốn cong gỗ solid WM-BL2200 + WM-3180BW, sơn sấy UV WM-313D, phay finger
ghép dọc WM-600FJL, hút bụi MF-9040. Bài 3.560 từ, FAQ 8 == schema,
MetaDescription 160 ký tự, gate 13 PASS, 4 WARN, 0 FAIL.

## Điểm cần Hải Triều chốt

1. ~~**C2 chọn phương án nào**~~ — **ĐÃ CHỐT phương án A ngày 24/12/2026**:
   khôi phục URL tin tức làm bài top-10 như gói đã soạn, URL sản phẩm giữ
   301 đổi đích về bài tin tức, gỡ URL sản phẩm khỏi sitemap. Hướng dẫn
   thực hiện từng bước:
   `00-huong-dan-thuc-hien-c2-phuong-an-a-2026-12-24.md`; zip bàn giao bản
   v2 (cập nhật 6 model 24/12/2026, thay bản gửi 13:30 cùng ngày)
   `goi-c2-top-10-phuong-an-a-2026-12-24-v2.zip`. Kiểm live 24/12/2026: cả
   hai URL vẫn 301 → `/san-pham/`, sitemap (1.988 URL) vẫn khai cả hai.
   Việc còn lại phía Hải Triều: đối chiếu GSC trước khi gỡ 301, đăng bài,
   đổi đích 301, cập nhật sitemap, IndexNow + request index, báo HAKU
   nghiệm thu live.
2. ~~Nếu A: đích 301 của URL sản phẩm về bài tin tức hay giữ `/san-pham/`~~
   — đã chốt trong phương án A 24/12/2026: đích 301 về bài tin tức,
   `lastmod` = ngày đăng thật, đối chiếu GSC trước khi gỡ 301 (bước 1
   trong file hướng dẫn).
3. Có mở việc riêng sửa title sáo "Giải Pháp Toàn Diện Nâng Tầm" của danh
   mục gốc `/san-pham/` không (trang giữ từ khóa đầu, không canonical,
   0 FAQ/schema).
4. **C1 slug** còn hậu tố `-2021`: giữ URL cũ (gói hiện tại) hay đổi slug
   kèm 301.
5. Dữ kiện chờ xác nhận trong từng gói (ngoài nội dung dán): nhãn video
   trên 2 trang WM-0820AI-RT/WM-0820AI-RT2D ghi WM-0830AI-LS laser, không
   khớp mã router; PRO-R4F meta ghi Delta nhưng đặc điểm nổi bật ghi
   Syntec; HT-R1M/WM-0630AI-R2D thuộc lưới danh mục nesting không;
   HT-R1V9M không công bố kích thước máy tổng/tổng công suất; PRO-720MB là
   mã riêng bản keo PUR, xác nhận cách gọi option; FAQ trang bộ
   WM-BL2200 + WM-3180BW ghi bảo hành 24 tháng mâu thuẫn đầu trang 12 tháng
   (bài dùng 12); ảnh og:image chưa nhìn duyệt đầy đủ.
