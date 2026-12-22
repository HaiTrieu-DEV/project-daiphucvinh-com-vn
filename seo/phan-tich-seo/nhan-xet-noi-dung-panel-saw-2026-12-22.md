# Nhận xét chất lượng nội dung danh mục Máy Cưa Panel Saw — 22/12/2026

Đối chiếu hai file Hải Triều gửi, gói B đã giao 21/12, trang live
`/san-pham/may-cua-panel-saw-27/` (crawl HTML gốc 22/12) và audit đối thủ
21/12. Chỉ đọc, không sửa live.

## 1. Mỗi file là bản nào

| File | Lai lịch | Bằng chứng |
|---|---|---|
| `dm-panel-saw.csv` | **Bản plan nâng cấp 07/12/2026** (đợt chuẩn hóa plan v5), chưa đăng | Ghi chú trong file: "Đăng lại ContentNew + SchemaNew đã nâng cấp chuẩn SEO/AEO 07/12/2026", trạng thái live 04/12 "live vẫn là bản gốc (2222 từ)"; số SP ước 42, ghi "Đang #1 — giữ & tối ưu" |
| `dm-may-cua-panel-saw.csv` | **Bản gói B 21/12/2026** — trùng khớp byte-for-byte với gói đã giao trong `dm-may-cua-panel-saw-2026-12-21/` (md5 `157fc14b…`) | Hành động trong file ghi rõ nâng cấp 21/12 theo đề xuất ưu tiên cao #1 audit đối thủ; 34 SP theo kiểm kê 63 SP |
| Trang live 22/12 | **Vẫn là bản gốc cũ**, chưa đăng bản nào trong hai bản trên | 4 H2, FAQ hiển thị 5 == schema 5 (câu hỏi chung chung: tham quan, giao máy, vận chuyển, bảo hành, cài đặt), meta 153 (trùng meta bản A vì bản A giữ meta live), iframe cũ `ZcYBXP2gt3w`, không có dấu hiệu nội dung bản B (không "34 model", không mục báo giá) |

## 2. So sánh chất lượng theo chuẩn hiện hành

Script cổng chạy trên từng file:

| Tiêu chí | A — plan 07/12 | B — gói 21/12 |
|---|---|---|
| Cổng kiểm tra | 10 PASS, 1 WARN, 0 FAIL | **11 PASS, 0 WARN, 0 FAIL** |
| Số từ thật | 2.815 | **3.662** |
| H2 / TOC | 6 H2, TOC 5 anchor | **12 H2, TOC 11 anchor** |
| Khối trả lời đầu H2 | WARN: H2 tiêu đề không có đoạn đầu, H2 FAQ 17 từ | Đạt mọi H2 (25–90 từ) |
| FAQ hiển thị == schema | 8 == 8 | 8 == 8 |
| Meta description | 153 ký tự | 159 ký tự |
| Cụm ngành "chế biến gỗ" | 6 lần | 5 lần |
| Inline style | 0 | 0 |
| Điểm dấu hiệu AI | 3,2 (in đậm 14 thẻ, gạch dài 9) | **0,0** |
| CTA cuối FAQ + token showroom | Đạt | Đạt |
| Bảng thông số | 1 bảng, dải số cũ (khổ 2.500–3.300mm, lưỡi 305–450mm) không khớp kiểm kê 34 SP hiện tại (khổ tới 3.800mm, lưỡi 300–450mm) | **2 bảng** (so sánh panel/nesting/bàn trượt + fv-spec 34 model, kèm tỷ lệ CNC 23/34, servo 25/34, optimize 15/34) |
| Model nhắc trong bài | 6 model, đều có thật | **19 model**, đều có thật trong kiểm kê |
| Từ khóa phụ "máy cắt ván tự động" | 0 lần | 7 lần + MetaTitle/meta/FAQ |
| Link nội bộ | 24 link nhưng 6 link tự trỏ về chính danh mục, 3 link http sang site khác (holztek, maychebiengotw, woodmaster) — cũ, loãng | 8 link tương đối sạch: 4 trang SP đại diện + nesting/bàn trượt/ô cắt ván/phân định |
| Claim không nguồn | Có "độ chính xác tuyệt đối 100%" — khẳng định tuyệt đối không truy vết được | Không; còn ghi trung thực mâu thuẫn độ dày 120mm theo lưỡi D450 |
| Video/ảnh | 1 iframe YouTube + 4 ảnh (2 ảnh album daiphucvinh.com) | Không iframe, 4 ảnh SP thật daiphucvinh.com.vn đã nhìn duyệt |
| ShortContent | 112 từ | 65 từ |

Điểm mạnh riêng của A: FAQ thiên thương mại trực diện ("Giá máy cưa panel
saw bao nhiêu tiền?", giao hàng/lắp đặt), có video nhúng, ShortContent dài
hơn. Điểm yếu: cấu trúc mỏng (6 H2, thiếu nguyên lý/phân loại/so
sánh/cách chọn/báo giá/lỗi thường gặp), thông số và số SP (42) đã cũ so
với lưới thật 34, link tự trỏ + link chéo site http, claim tuyệt đối.

Điểm mạnh của B: cấu trúc 12 H2 dạng câu hỏi, dữ kiện truy vết kiểm kê
34 SP, phủ fan-out "máy cắt ván tự động", phân định nesting/bàn trượt,
yếu tố báo giá, lỗi thường gặp, điểm AI 0,0. Điểm yếu: chưa có video,
FAQ ít câu thương mại trực diện hơn A (giá hỏi theo yếu tố, không câu
giao hàng/lắp đặt), ShortContent ngắn hơn.

## 3. So với đối thủ (audit 21/12)

Quốc Duy (một thực thể, refresh loạt panel 18/12): danh mục panel
~3.056 từ, 11 H2, phân loại 5 dòng best-for, mục yếu tố báo giá; yếu ở
meta 143, FAQ 3 câu không schema, không TOC, không bảng so sánh/fv-spec/
checklist/lỗi thường gặp.

- **Bản A vs đối thủ:** thua cấu trúc (6 vs 11 H2), thua độ sâu phân
  loại/báo giá, thông số cũ; thắng FAQ 8 có schema, meta 153, TOC, CTA.
  Đăng A chỉ là nâng cấp vừa phải, vẫn thua đối thủ ở trục cấu trúc mà
  họ vừa refresh.
- **Bản B vs đối thủ:** thắng hoặc ngang mọi trục đo được — 12 vs 11 H2,
  3.662 vs ~3.056 từ, meta 159 vs 143, FAQ 8 có schema vs 3 không
  schema, có TOC/so sánh/fv-spec/lỗi thường gặp mà họ không có, phân
  loại theo khổ/cấu hình thật ngang trục best-for của họ, yếu tố báo giá
  ngang. Khoảng trống còn lại: video vận hành trong bài (A và live đều
  có iframe, B chưa), và độ phủ model/trang vệ tinh của cụm Quốc Duy —
  mục what-to-skip đã chốt không đua.
- SERP mẫu 21/12 (một lần, kèm caveat): trang -27 của mình có mặt ở
  "máy cưa panel saw", cụm Quốc Duy giữ 2 vị trí. Ghi chú "Đang #1" trong
  bản A là dữ kiện cũ của plan, không còn kiểm chứng được ở mẫu 21/12 —
  volume/thứ hạng CHƯA ĐO, không kết luận.

## 4. Nhận xét tổng + khuyến nghị

**Đăng bản B (gói 21/12).** Đây là bản duy nhất vượt cấu trúc đối thủ
sau đợt refresh 18/12 và khớp lưới thật 34 SP; bản A đã lỗi thời về số
liệu (42 SP, dải thông số cũ) dù từng là bản chuẩn của đợt 07/12. Trang
live hiện tại yếu nhất cả ba (4 H2, FAQ 5 chung chung) nên việc đăng B
là nâng cấp thực chất, đủ điều kiện freshness.

Giữ lại từ bản A khi đăng B (sửa nhỏ, không đổi cấu trúc B):

1. Nhúng lại video YouTube `ZcYBXP2gt3w` (iframe classic 560×315) vào mục
   nguyên lý/vận hành của B nếu video đúng máy panel của nhà — A và live
   đều đang dùng video này.
2. Cân nhắc đổi 1 câu FAQ của B sang dạng thương mại trực diện kiểu A
   (giao hàng/lắp đặt/hướng dẫn vận hành) nếu muốn phủ intent mua; giữ
   FAQ hiển thị == schema sau khi đổi.
3. Không lấy lại: số 42 SP, dải thông số cũ, link tự trỏ/link http chéo
   site, claim "chính xác tuyệt đối 100%".

Trước khi đăng, các điểm chờ trong brief gói B giữ nguyên: trùng model
TECTRA 280 và PRO-10CA, content-home Holztek khi cập nhật sau. Đăng xong
nghiệm thu live: lưới 34, FAQ 8 == schema, TOC 11/11, meta 159.
