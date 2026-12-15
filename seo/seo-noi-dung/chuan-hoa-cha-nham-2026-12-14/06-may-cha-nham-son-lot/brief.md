# Brief gói 06 — Máy chà nhám sơn lót (may-cha-nham-son-trung-quoc-va-dai-loan)

Ngày lập: 14/12/2026; **rà soát theo chốt quy ước khổ 15/12/2026**. **Không sửa live, không sửa plan v5, không sửa CSV chuyển/brief tổng hợp, không push GitHub.**

## Rà soát chốt 15/12/2026 (700 → 7 tấc, 1000 → 9 tấc; S4R vào chổi thùng; giữ TOC anchor)
- **Lưới không đổi: 19 SP.** Máy sơn phân loại theo họ/công đoạn sơn, không theo quy ước khổ máy thùng: **máy sơn khổ 700mm vẫn ở danh mục sơn lót, không chuyển sang thùng 7 tấc**; máy sơn khổ 1.000mm cũng không chuyển sang thùng 9 tấc. Đã ghi rõ điều này trong mục phân loại (H3 ba model Woodmaster) và checklist kỹ sư để tránh nhầm khi thi công.
- Link chéo sang `may-cha-nham-thung-9-tac-58` giữ nguyên (slug không đổi), bổ sung chú thích khổ làm việc 910–1.000mm cho khớp lưới 9 SP mới của gói 05.
- **Bổ sung TOC anchor `fv-toc`** khớp 12/12 H2 mục chính (trừ H2 tiêu đề bài) theo chốt giữ TOC anchor cả 9 gói.
- Sửa lỗi ký tự thừa "@@" sau "máy chà nhám sơn lót" trong ContentNew/SchemaNew (kể cả H2 thông số, H2 FAQ và câu hỏi FAQ) — schema sinh lại khớp FAQ hiển thị 1:1.
- CSV ghi lại UTF-8 **không BOM**; preview đồng bộ CSV.

## Đổi tên hiển thị (điểm cốt lõi của gói)
- Tên hiển thị mới: **"Máy chà nhám sơn lót"**, **giữ nguyên URL** `may-cha-nham-son-trung-quoc-va-dai-loan` (không đổi slug, không cần 301 cho chính danh mục này).
- Từ khóa chính mới: **"máy chà nhám sơn lót"** (thay "máy chà nhám sơn trung quốc và đài loan uy tín hàng đầu" của plan v5).
- Đồng bộ toàn bộ: H2 tiêu đề bài, các H2/H3, MetaTitle, MetaDescription, ShortContentNew, nội dung, FAQ/CTA/showroom đều dùng "máy chà nhám sơn lót". Từ khóa phụ **giữ yếu tố Trung Quốc/Đài Loan** vì đúng dữ kiện SP: dòng Woodmaster (Trung Quốc) + Sherng Yuan/ShengShing (Đài Loan) — giữ ở MetaKeyword, mục phân loại và FAQ so sánh xuất xứ.
- Việc CMS ngoài CSV: đổi tên hiển thị danh mục trong admin (menu/breadcrumb/H1 template sẽ theo tên mới), kiểm tra các link nội bộ anchor text cũ "máy chà nhám sơn…" cập nhật dần sang "sơn lót" khi chạm tới.

## Nền đã dùng (live thắng)
- Nội dung nền dòng sơn plan v5 (live khớp bản chuẩn 04/12/2026) — giữ, đổi tên đồng bộ, bổ sung khối 3 model Woodmaster chuyển về.
- Lưới đích crawl live 14/12/2026 23:53: **19 SP** = 15 lưới live hiện tại + 3 máy sơn Woodmaster (WM-25RRS 630mm, WM-40RRS 1.000mm, WM-52RRS 1.300mm) chuyển từ danh mục thùng thương hiệu + WM-1000RSF đưa lại vào lưới. Chốt 15/12 không làm thay đổi lưới này.
- Bảng thông số tính trên 19 SP (fetch trang SP thật 14–15/12/2026, hạng mục phủ ≥50%: 8 hạng mục; khổ 610–1.300mm).
- Chuẩn trình bày `CHUAN-TRINH-BAY.md` + skill `ckeditor_safe_category_publishing`: CSV 18 cột 1 dòng UTF-8 không BOM, FAQ **8 == 8**, MetaDescription **157 ký tự**, ContentNew **4.113 từ** (sau đợt bổ sung phủ từ khóa ngành 15/12/2026) (gồm TOC anchor), 0 inline style, TOC anchor 12/12, preview đồng bộ CSV. Ảnh mới WM-52RRS: URL nét cao `_`, HTTP 200, đã nhìn duyệt ảnh máy thật, bọc link SP + chú thích.

## Thay đổi chính
1. Đổi tên + từ khóa như trên; MetaTitle/MetaDescription/ShortContent viết lại theo tên mới.
2. Thêm H3 ba model sơn lót Woodmaster chuyển về + ảnh WM-52RRS; ghi rõ máy sơn 700mm/1.000mm thuộc họ sơn, không theo quy ước khổ thùng 7 tấc/9 tấc.
3. Bảng thông số tính lại trên 19 SP (khổ 610–1.300mm; thêm kích thước máy).
4. FAQ 5 → 8 (hệ sơn PU/NC, chọn khổ cho cánh tủ, thay băng nhám); schema khớp 1:1, không còn ký tự "@@".

## Điểm chờ xác nhận / bất thường dữ kiện
- WM-1300RRS trang SP ghi tốc độ đưa phôi "5-26kw" (lỗi đơn vị, phải là m/phút) — dải tốc độ bảng lấy từ các model còn lại; nên sửa trang SP.
- SP-2130 trùng model trên 2 trang SP trong danh mục (bản tải nặng và bản ShengShing) — giữ cả hai theo lưới live, ghi nhận xử lý dữ liệu sau.
- Máy sơn veneer SYC-1300RR-I giữ ở danh mục sơn lót (bản chất sơn), không chuyển sang khối veneer của gói 03 — đúng ghi chú crawl live.
- 301 Woodmaster: đề xuất dùng chung ở brief gói 03; link nội bộ ngữ cảnh máy sơn Woodmaster trỏ thẳng về danh mục này.

## File gói
- `dm-may-cha-nham-son-lot.csv` (1 dòng, 18 cột, UTF-8 không BOM) · `dm-may-cha-nham-son-lot-preview.html` · `brief.md`

- Cập nhật 15/12/2026 (gói 10): bổ sung link chéo danh mục máy chà nhám thùng 7 tấc mới (`/san-pham/may-cha-nham-thung-7-tac/`) vào chỗ liệt kê/phân loại khổ liên quan; CSV + preview đã đồng bộ, FAQ/meta/TOC giữ nguyên chuẩn.

## Bổ sung phủ từ khóa ngành "chế biến gỗ" (15/12/2026, theo nhận xét Hải Triều)
- **Đếm trước/sau (chỉ ContentNew hiển thị, không tính SchemaNew/ShortContent/meta):** trước **2 lần / 4.083 từ** → sau **6 lần / 4.113 từ**. Góc riêng giữ đúng công đoạn chà nhám sau sơn lót, bề mặt hoàn thiện, xưởng/nhà máy đồ gỗ nội thất và dây chuyền sơn; không gán ứng dụng ngoài sơn lót.
- **Vị trí 6 lần:** (1) mở đầu — "hệ thống máy chế biến gỗ của các xưởng đồ gỗ nội thất" (giữ nguyên link nội bộ sẵn có `/san-pham/` anchor "máy chế biến gỗ", chỉ mượt câu; đây là link nội bộ duy nhất với anchor này, không thêm link/anchor `#` mới); (2) Ứng Dụng Thực Tế — "Nhà máy chế biến gỗ xuất khẩu bố trí máy chà sơn cố định trong dây chuyền sơn, giữa buồng phun lót và buồng phun phủ…"; (3) So Sánh Với Chà Lót Thủ Công (lợi ích) — "ở nhiều xưởng chế biến gỗ là kết hợp cả hai: máy đảm nhận bề mặt chính…"; (4) Vì Sao Mua Tại Đại Phúc Vinh CNC (giữ nguyên) — "ngành máy chế biến gỗ từ năm 2008"; (5) FAQ 2 Trung Quốc/Đài Loan — "chạy nhiều ca liên tục trong dây chuyền chế biến gỗ, yêu cầu bề mặt hoàn thiện xuất khẩu…" (đã sửa đồng bộ SchemaNew); (6) kết/CTA cuối FAQ — "cấu hình phù hợp cho dây chuyền sơn tại xưởng/nhà máy chế biến gỗ của anh/chị".
- **Giữ nguyên chuẩn:** FAQ 8 == 8 (hiển thị khớp SchemaNew), MetaDescription 157 ký tự, TOC anchor khớp H2, 0 inline style, khối trả lời đầu mỗi H2, thông số/bảng 19 SP không đổi, CSV 18 cột 1 dòng UTF-8 không BOM, preview chứa nguyên văn ContentNew. Không sửa live/plan/GitHub/gói khác.
