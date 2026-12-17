# Nghiệm thu live 3 danh mục anh em — 17/12/2026

Crawl HTML gốc chiều 17/12/2026, đối chiếu 3 gói đã giao. Chỉ đọc live.

## Kết luận chung

Cả ba danh mục **đạt**: lưới đúng số và đúng họ máy, nội dung gói đã dán đủ, FAQ 8 == schema 8, breadcrumb cha "Máy chế biến gỗ", sitemap có mặt với changefreq + priority. Còn 1 lỗi nhỏ: title tag trang WM-DR10 chưa sửa.

## 1. Máy sấy gỗ — /san-pham/may-say-go/

- HTTP 200, canonical đúng URL, robots index/follow, breadcrumb Trang chủ → Máy chế biến gỗ → MÁY SẤY GỖ.
- Title/H1/meta khớp gói nguyên văn (meta 159 ký tự), không sửa tay.
- **Nội dung đã dán đủ** (không phải danh mục trống): TOC 13/13 anchor khớp id, FAQ hiển thị 8 == FAQPage schema 8, CTA cuối FAQ có, token showroom đã render, link sang hấp/ép cong/cảo khung có mặt.
- **Lưới 6 SP đúng kỳ vọng**: WM-DR3J, WM-DR10 (sấy gió chân không), WM-DR10J, WM-DR10-50K, lò sấy 3m³ (WM-DR3-20K), lò sấy 6m³ (WM-DR6-30K). Không phân trang.
- Sitemap: có mặt, changefreq daily, priority 0.9.
- **Chưa đạt**: title tag trang chi tiết WM-DR10 vẫn là "MÁY HẤP LÀM MỀM GỖ 3800MM WM-BL3800 WOODMASTER" — chưa sửa như brief ghi.

## 2. Máy hấp làm mềm gỗ — /san-pham/may-hap-lam-mem-go/

- HTTP 200, canonical đúng, robots index/follow, breadcrumb cha Máy chế biến gỗ.
- Title/meta khớp gói (meta 156 ký tự).
- **Lưới về đúng 6 SP**: WM-D700STN, bộ hấp mềm + ép uốn solid (WM-BL2200 + WM-3180BW), WM-BL3800, WM-D900x2000JST, lò hấp làm mềm gỗ (WM-BL2200), bộ máy uốn cong gỗ solid (WM-1600HBP). **Không còn máy sấy, không còn uốn solid rời** (WM-3180BW chỉ xuất hiện trong bộ, WM-1800JSB đã ra khỏi lưới).
- FAQ 8 == schema 8, TOC 12/12, CTA cuối FAQ, showroom render, link ép cong/cảo khung có.
- Sitemap: changefreq daily, priority 0.9.
- Lưu ý nhỏ: bài hấp chưa link sang danh mục sấy trong thân bài (gói viết trước khi có danh mục sấy; chỉ có link menu) — bổ sung 1 link phân định khi tiện.

## 3. Máy ép cong cao tần — /san-pham/may-ep-cong-cao-tan/

- HTTP 200, canonical đúng, robots index/follow, breadcrumb cha Máy chế biến gỗ.
- Title/meta khớp gói (meta 152 ký tự).
- **Lưới đúng 12 SP**: 3 bộ ép cong HF, 4 thân/bộ ép nguội thủy lực, 2 tủ cao tần, WM-1800JSB và máy uốn cong gỗ tự nhiên (2 uốn solid đã quay về). **Không còn WM-DR10**.
- FAQ 8 == schema 8, TOC 11/11, CTA cuối FAQ, showroom render, link hấp/cảo khung có.
- Sitemap: changefreq daily, priority 0.9.
- Lưu ý nhỏ: bài ép cong chưa link sang danh mục sấy trong thân bài (chỉ link menu).

## Việc còn lại cho Hải Triều

1. Sửa title tag (và ảnh đại diện nếu còn nhầm) trang WM-DR10.
2. Tùy chọn: bổ sung link phân định sang /san-pham/may-say-go/ trong thân bài hấp và ép cong.
3. Các điểm chờ xác nhận trong brief từng gói (trùng model sấy, thông số thiếu WM-DR10, khổ bàn HT48X120T...) giữ nguyên trạng thái chờ.
