# Brief gói 05 — Máy chà nhám thùng 9 tấc (may-cha-nham-thung-9-tac-58)

Ngày lập: 14/12/2026; **cập nhật theo chốt quy ước khổ 15/12/2026**. **Không sửa live, không sửa plan v5, không sửa CSV chuyển/brief tổng hợp, không push GitHub.**

## Chốt 15/12/2026 đã áp vào gói
- Quy ước khổ: **700 → 7 tấc, 1000 → 9 tấc**; **S4R vào chổi thùng** (ngoài gói này); giữ slug `may-cha-nham-choi-thung` (gói 01); **giữ TOC anchor `fv-toc` cả 9 gói** — gói này đã bổ sung TOC anchor khớp 12/12 H2 mục chính (trừ H2 tiêu đề bài).
- Lưới chính thức 9 tấc: **4 → 9 SP** = 4 Sherng Yuan khổ 910mm (SYC-3760RP, SY-37RP, SYC-3783RP, SY-920RP) + 5 Woodmaster khổ 1.000mm (WM-1000RP, WM-40RP-TB, WM-40RP, WM-1000RK, WM-1000RP-B). WM-1000RK ở lại 9 tấc (đã ở lưới 9 tấc live); 4 máy còn lại chuyển từ danh mục thùng Woodmaster khi thi công CMS.
- **WM-1000RRK vẫn chờ xác nhận** khổ làm việc thật: không vào bảng SP, bảng thông số, nội dung hay ảnh chính thức của gói (không tự xác minh được khổ thật ngoài công bố 1.000mm trên trang SP).
- Phương án quy ước cũ (1000 → 1300mm) đã gỡ khỏi nội dung/brief gói này.

## Nền đã dùng (live thắng)
- Nội dung nền dòng 9 tấc plan v5 (live khớp bản chuẩn 04/12/2026) — giữ, viết lại các phần dính lưới/khổ: hook, khối giải thích "vì sao danh mục 9 tấc có cả 910mm và 1.000mm", phân loại + **bảng 9 model theo nhóm khổ** (link trang SP từng model), ứng dụng, so sánh 6 tấc/1300mm, cách chọn theo nhóm khổ, CTA giữa bài, bảng `fv-spec`, checklist kỹ sư, mục vì sao mua, FAQ khổ thực tế/6 hay 9 tấc/khí nén.
- Chuẩn trình bày `CHUAN-TRINH-BAY.md` + skill `ckeditor_safe_category_publishing`: CSV 18 cột 1 dòng UTF-8 **không BOM**, FAQ **8 == 8**, MetaDescription **156 ký tự**, ContentNew **4.516 từ** (gồm TOC + bảng 9 model), 0 inline style, TOC anchor 12/12, preview đồng bộ CSV.
- Ảnh: giữ 3 ảnh Sherng Yuan đã nhìn duyệt trước đây; **không thêm ảnh nhóm 1.000mm** trong đợt này vì chưa nhìn duyệt được file ảnh máy thật (fetch ảnh WM-1000RP trả HTTP 200 nhưng không trích xuất/nhìn được nội dung ảnh trong phiên làm việc) — bổ sung sau khi nhìn duyệt, tránh dùng nhầm ảnh.

## Bảng thông số fv-spec tính lại trên 9 SP chính thức
Nguồn: trang SP thật của 9 model (4 Sherng Yuan + 5 Woodmaster, URL lấy từ CSV chuyển danh mục, fetch 15/12/2026). Chỉ hạng mục phủ ≥50% (≥5/9) mới vào bảng — 10 hạng mục:
- Chiều rộng làm việc 910–1.000mm (9/9); chiều cao/chiều dày tối đa 100–160mm (9/9; Sherng Yuan công bố chiều cao 125–130mm, Woodmaster công bố dải dày 3–100 đến 3–160mm); chiều dài phôi ngắn nhất 420–500mm (5/9, chỉ Woodmaster công bố).
- Motor trục nhám 20+15 – 30+20 HP (9/9; WM-1000RP-B công bố 22+15 kW, WM-40RP-TB tính mỗi cụm mặt trên/mặt dưới); motor đưa phôi 2–3 HP / 1,5–2,2 kW (7/9); motor bàn/nâng hạ 0,5 HP / 0,37 kW (6/9).
- Băng nhám 37 × 60–83 inch (Sherng Yuan) / 1.020–1.030 × 2.000mm (Woodmaster) (9/9 — hai nhóm không dùng chung khổ băng, đã nêu trong cách chọn + checklist).
- Tốc độ đưa phôi 5–30 m/phút ở đa số model có công bố, riêng WM-40RP-TB 0–18 m/phút (7/9); kích thước máy 1.655–2.250 × 1.600–2.518 × 1.980–2.360mm (5/9, theo thứ tự công bố); trọng lượng 1.970–3.700kg (5/9).
- **Đã loại khỏi bảng:** độ nén khí (chỉ 3/9 công bố: 2 Sherng Yuan 6 kg/cm² + WM-1000RK 0,6 MPa — giữ thông tin này trong FAQ khí nén); tổng công suất (5/9 nhưng không so sánh được: WM-40RP-TB công bố 27,87 kW cho mỗi cụm, WM-1000RP-B 45,44 kW đã gồm motor hút chân không 5,5 kW).

## Anomaly dữ kiện (flag, không đưa số sai vào nội dung)
- WM-40RP: FAQ trên trang SP ghi "công suất động cơ khoảng 5–7,5 kW" và "độ dài 1000mm", mâu thuẫn bảng thông số 15+11 kW — gói dùng bảng thông số, nên sửa FAQ trang SP.
- WM-40RP-TB: chiều rộng ghi "40–1000mm", tốc độ băng tải "0–18 m/ph", tổng công suất 27,87 kW lặp cho cả cụm mặt trên và mặt dưới — bảng ghi rõ tính theo mỗi cụm.
- WM-1000RK: tốc độ băng tải ghi "6–30/phút" thiếu đơn vị m — dải tốc độ bảng không dựa riêng vào model này.
- WM-1000RP-B: tên file ảnh đại diện chứa "wm-1300rp-b" dù model 1.000mm — một lý do chưa dùng ảnh model này; nên kiểm tra lại ảnh trang SP.
- Video nhúng hiện tại có chú thích "Máy chà nhám thùng 2 trục 6 tấc SY-2560RP" (kế thừa nền cũ, lấy từ trang SY-920RP) — chưa thay vì chưa kiểm chứng được video đúng dòng 9 tấc thuộc kênh công ty trong đợt này; cân nhắc thay khi thi công.
- Cả 9 model chính thức đều cấu hình 2 trục (WM-40RP-TB hai cụm, WM-1000RP-B mặt dưới): nội dung/FAQ cũ nhắc cấu hình 1/3 trục đã sửa theo lưới thật.

## Thi công CMS (ngoài CSV, khi Hải Triều duyệt)
- Chuyển WM-1000RP, WM-40RP-TB, WM-40RP, WM-1000RP-B từ danh mục thùng Woodmaster về `may-cha-nham-thung-9-tac-58`; WM-1000RK giữ nguyên tại 9 tấc; WM-1000RRK giữ chờ xác nhận.
- Dán ContentNew/SchemaNew, kiểm tra sau dán: TOC anchor nhảy đúng H2, FAQ 8/8, 0 inline style, CTA hotline mở popup.

## File gói
- `dm-may-cha-nham-thung-9-tac-58.csv` (1 dòng, 18 cột, UTF-8 không BOM) · `dm-may-cha-nham-thung-9-tac-58-preview.html` · `brief.md`
