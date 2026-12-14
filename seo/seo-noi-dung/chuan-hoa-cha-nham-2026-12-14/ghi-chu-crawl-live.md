# Ghi chú crawl live lưới sản phẩm "MÁY CHÀ NHÁM" — daiphucvinh.com.vn

Ngày giờ crawl: **14/12/2026, 23:53–23:58 (Asia/Bangkok)**. Không sửa nội dung live, không đăng nhập, không gửi form.

## Phương pháp

1. Đọc `robots.txt` (200; chỉ `Disallow: /api/`, có khai báo sitemap) và tải `sitemap.xml` (200, 304.923 byte, 1.978 URL) để kiểm chứng slug thật của 12 danh mục — cả 12 slug trong brief đều tồn tại nguyên văn dạng `https://daiphucvinh.com.vn/san-pham/<slug>/`, không có 404.
2. Tải HTML từng trang danh mục bằng curl/Python `urllib` với User-Agent trình duyệt Chrome, tuần tự, giãn cách ~1,2 giây/request, timeout 60 giây. Lần này **không bị timeout** như lần fetch 14/12 trước đó: 24/24 request trang danh mục trả 200.
3. Phân trang dạng `?page=N` (link trong khối `page-nummber`): `he-thong-may-cha-nham-11` có 10 trang, `may-cha-nham-thung-woodmaster` / `may-cha-nham-choi-118` / `may-cha-nham-canh-62` mỗi danh mục 2 trang, 8 danh mục còn lại 1 trang. Đã tải đủ mọi trang phân trang.
4. "Lưới live" = thẻ sản phẩm trong grid (`col-sm-4 boxf` → link + mã model `code` + tên `name`), **không** tính link sản phẩm trong nội dung biên tập/bảng thông số và không tính link điều hướng dùng chung. Mỗi thẻ cho: tên hiển thị, URL, model (mã trên thẻ).
5. Với 14 sản phẩm chưa rõ khổ/bản chất từ tên (thùng tại Hà Nội, bộ 2 mặt trục bào, thùng 3 trục Shengshing, thùng 2 mặt tự động 417, phôi ngắn WM-400VRR, lau ván WM-1300STC, con tiện WM-1200S, phay bo WM-4S-M4B4, cạnh đĩa tròn, 2 mặt trên dưới 11719, sơn sấy UV, thùng 1900 WM-1900RP, chổi thùng phôi ngắn WM-630-S6BV, slug kiểm kê `wm-1300rp-b`), đã tải trang sản phẩm thật để lấy khổ/thông số; kết quả ghi trong cột Ghi chú của CSV. Slug kiểm kê `may-cha-nham-thung-2-truc-mat-duoi-1000mm-wm-1300rp-b.html` trả **410 Gone** — bản live là `...-wm-1000rp-b.html` (đang ở lưới woodmaster).

## Số sản phẩm lưới live từng danh mục (chốt được cả 12/12)

| Danh mục | Trang phân trang | SP trong lưới live | Trong đó có trong kiểm kê 149 | SP ngoài kiểm kê |
|---|---|---|---|---|
| he-thong-may-cha-nham-11 (chính) | 10 | 172 | 128 | 44 |
| may-cha-nham-thung-1300mm-59 | 1 | 18 | 12 | 6 |
| may-cha-nham-thung-woodmaster | 2 | 30 | 26 | 4 |
| may-cha-nham-son-trung-quoc-va-dai-loan | 1 | 15 | 14 | 1 |
| may-cha-nham-choi-118 | 2 | 31 | 27 | 4 |
| may-cha-nham-canh-62 | 2 | 29 | 20 | 9 |
| may-cha-nham-tron-114 | 1 | 11 | 8 | 3 |
| may-cha-nham-bang | 1 | 7 | 3 | 4 |
| may-cha-nham-bo-60 | 1 | 4 | 4 | 0 |
| may-cha-nham-thung-6-tac-57 | 1 | 9 | 5 | 4 |
| may-cha-nham-thung-9-tac-58 | 1 | 7 | 4 | 3 |
| may-chuot-go-83 | 1 | 16 | 0 | 16 |

Không có danh mục nào "chưa chốt được live".

Cấu trúc lưới quan sát được:

- Danh mục chính `he-thong-may-cha-nham-11` **gộp toàn bộ** sản phẩm của các danh mục con chà nhám (161 SP) + 11 SP chỉ nằm ở danh mục chính, chưa có danh mục con = 172. Không SP con nào thiếu ở danh mục chính.
- Mỗi sản phẩm thuộc **đúng 1 danh mục con** (không có SP nằm ở 2 danh mục con); 11 SP chỉ ở danh mục chính; 16 SP chuốt gỗ tách riêng, không nằm trong danh mục chính chà nhám.
- Hợp lưới 12 danh mục = **188 URL sản phẩm** phân biệt.

## Chênh lệch so với kiểm kê 149 SP

- **128/149** SP kiểm kê có mặt trong lưới live.
- **60 URL trong lưới live không có trong kiểm kê**: 44 SP chà nhám (phần lớn URL dạng mới `/<slug>` không có `/san-pham/` và không đuôi `.html` — kiểm kê 14/12 chỉ quét slug chứa "cha-nham" dạng cũ nên bỏ sót) + 16 SP chuốt gỗ (ngoài phạm vi kiểm kê). Ví dụ SP mới đáng chú ý: chổi thùng WM-1000-S6B / WM-1300-S6R / WM-1000-S6R / WM-1300S6H / WM-630-S6BV / WM-630-S4D, chổi 4 mặt 12 trục WM-S8B4 và 16 trục WM-S8B8, phay bo + chổi 4 mặt WM-4S-M4B4, bắn cát WM-16PC2, băng piano CNC WM-2500S2P, thùng plywood WM-1300RRH, thùng 1900 WM-1900RP, sơn WM-1000RSF / WM-700RSF.
- **21 SP kiểm kê không nằm trong lưới 12 danh mục live**: 1 slug đã 410 (thay bằng bản `wm-1000rp-b` ở trên) + 20 SP gồm 2 máy 2 mặt trên dưới 11719/11720, máy cạo cước 5 trục, sơn sấy UV cạnh, 2 dây chuyền, 12 máy khác họ có đầu chà nhám (phay/tiện/chép hình/dán cạnh), 2 băng tải nạp phôi.
- **4 SP từng ghi "mồ côi" thực ra đã có trong lưới live**: chổi 4 mặt 8 trục Salida 479 đang ở `may-cha-nham-choi-118`; cạnh cong GF-506NE 101 đang ở `may-cha-nham-canh-62`; thùng trục bào 3 trục 1300 (cả 2 URL: WM-52NRP và bản không model) và veneer WM-1300RRV đang ở `may-cha-nham-thung-woodmaster`. Nhận định "mồ côi" trước đây dựa trên bảng thông số/bản đồ từ khóa, không phải lưới CMS.
- Số SP lưới live lớn hơn nhiều số trong bảng thông số của báo cáo phân tích (ví dụ choi-118: lưới 31 so với bảng thông số 15; canh-62: 29 so với 10; woodmaster: 30 so với 16) — đúng cảnh báo trong báo cáo là bảng thông số chưa phủ hết lưới.
- Họ chổi thùng trên lưới live có **21 SP** (19 chốt thêm vào danh mục mới + 2 máy 4 trục chờ xác nhận), không phải 13 như kiểm kê — vì 8 SP chổi thùng ngoài kiểm kê. Tương tự chổi 4 mặt live có 8 SP (thêm 12/16 trục và phay bo WM-4S-M4B4), họ băng đích 13 SP.

## Quy ước phân loại đích đã áp dụng trong CSV

Theo cây Hải Triều duyệt 14/12/2026, nguyên văn các bullet trong brief. Hai điểm diễn giải cần lưu ý khi thi công:

1. **Khổ thùng 700/1000**: áp dụng đúng chữ "đưa vào danh mục chính/1300mm theo khổ gần nhất" — thùng thường khổ 700mm → `he-thong-may-cha-nham-11` (3 SP từ woodmaster), khổ 1000mm → `may-cha-nham-thung-1300mm-59`. Hệ quả: danh mục 1300mm đích nhận tới 37 SP và 2 SP đang ở lưới 9 tấc (WM-1000RK chuyển, WM-1000RRK chờ xác nhận vì tên ghi 9 tấc). Nếu Hải Triều muốn 700→6 tấc / 1000→9 tấc theo khổ gần nhất trong 3 danh mục khổ thì chỉ cần lọc các dòng có ghi chú "quy ước khổ 700/1000" để đổi đích.
2. **Khối veneer/piano/trục bào** → `may-cha-nham-thung-1300mm-59` mọi khổ (kể cả veneer/trục bào 700/1000), theo bullet đã duyệt và đề xuất sẵn trong kiểm kê. Máy sơn veneer SYC-1300RR-I giữ ở danh mục sơn lót vì bản chất sơn; băng piano giữ họ băng.

Hành động trong CSV: `thêm vào danh mục mới` = vào `may-cha-nham-choi-thung` (chưa tồn tại); `đưa lại vào lưới` = SP chỉ ở danh mục chính hoặc không nằm lưới 12 danh mục, nay gán danh mục con đúng; `chuyển` = đổi danh mục con; `giữ` = đã đúng; `chờ xác nhận` = chưa đủ căn cứ chốt (lý do trong Ghi chú).

## Tổng hợp CSV chuyển danh mục

File: `danh-sach-chuyen-danh-muc-cha-nham.csv` — **208 dòng** = 188 SP lưới live + 20 SP kiểm kê không nằm trong lưới live (đã loại slug 410 trùng sản phẩm). Cột: Tên sản phẩm, URL, Model, Danh mục CMS hiện tại (lưới live), Danh mục đích (cây đã duyệt), Hành động, Ghi chú.

| Hành động | Số SP |
|---|---|
| giữ | 117 |
| chuyển | 35 |
| thêm vào danh mục mới (may-cha-nham-choi-thung) | 19 |
| đưa lại vào lưới | 12 |
| chờ xác nhận | 25 |

Số SP theo danh mục đích: thung-1300mm-59: 37; canh-62: 25; choi-118: 23; choi-thung (mới): 21 (gồm 2 chờ xác nhận); son-trung-quoc-va-dai-loan ("Máy chà nhám sơn lót"): 19; may-chuot-go-83: 16; bang: 13; tron-114: 11; thung-6-tac-57: 10 (gồm 1 chờ xác nhận); bo-60: 5; thung-9-tac-58: 5 (gồm 1 chờ xác nhận); he-thong-may-cha-nham-11: 4 (gồm 1 chờ xác nhận); ngoài cây chà nhám: 19 (đều chờ xác nhận danh mục hiện tại ngoài cây).

Nhóm chờ xác nhận trong cây chà nhám (6 SP): 2 chổi thùng 4 trục WM-1300-S4R / WM-1000-S4R (ngoài dải 6/7/8/12 đã duyệt), phôi ngắn WM-400VRR, con tiện WM-1200S, thùng WM-1000RRK (tên 9 tấc/model 1000), trang thùng tại Hà Nội (không model/khổ). Ngoài ra máy lau ván WM-1300STC và dây chuyền chân ghế đang nằm trong lưới woodmaster/cạnh nhưng bản chất ngoài cây chà nhám.

## Chất lượng dữ liệu lưới live (ghi nhận, không sửa)

- Trùng mã model trên thẻ lưới: WM-123 ×2, WM-250S ×2 (băng nằm 2500 và 2400), SP-2130 ×2, CF-80B2 ×2, WM-C2 ×2, WM-48H ×2 (cạnh đứng và băng đứng), DCC-220 ×2, WM-EG1600 ×2 (bản URL mới và cũ), WM-1300-P2C2 ×2 (chổi 4 hàng trục và chổi thùng 6 hàng trục).
- URL bất thường: máy lau ván dùng `/sam-pham/` thay vì `/san-pham/`; một số slug mất dấu/dính chữ (`tu-ong`, `ia-tron`, `co-inh`).
- Tên thẻ lưới đôi khi khác tên trong kiểm kê (ví dụ WM-700-S6TB ghi 700mm/12 hàng trục trong khi slug là `2-mat-600mm-12-hang-truc`) — CSV dùng tên + model trên lưới live.
