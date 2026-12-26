# Sự cố web lỗi ~3 giờ ngày 23/12/2026 và từ khóa "máy chế biến gỗ" — điều tra 26/12/2026

> Hải Triều báo 26/12: ngày 23/12 web lỗi khoảng 3 giờ, từ khóa "máy chế biến gỗ" rớt từ top 2–3 xuống trang 3, vị trí 23–24. Chỉ kiểm chứng/đề xuất, không sửa live.

## 1. Hiện trạng site (kiểm 26/12/2026)

| URL | Mã | Thời gian tải (curl, 1 lần) | Canonical | Robots | Schema |
|---|---|---|---|---|---|
| `https://daiphucvinh.com.vn/` | 200 | 2,55s, 89KB | tự trỏ `/` | index,follow | Organization, WebSite/SearchAction, ContactPoint |
| `https://daiphucvinh.com.vn/san-pham/` | 200 | 2,43s, 98KB | tự trỏ `/san-pham/` | index,follow | Organization, WebSite, Table |
| `/robots.txt` | 200 | — | — | chỉ Disallow `/api/`, khai sitemap | — |
| `/sitemap.xml` | 200 | 1.987 URL | — | trang chủ priority 1.0 daily, `/san-pham/` 0.9 daily (không lastmod theo quy ước danh mục) | — |

- Title trang chủ: "ĐẠI PHÚC VINH CNC | Nhà Cung Cấp Máy Chế Biến Gỗ Tại Việt Nam"; title `/san-pham/`: "Máy Chế Biến Gỗ : Giải Pháp Toàn Diện Nâng Tầm Sản Xuất Nội Thất 2026" — **cả hai cùng nhắm từ khóa đầu**, chưa có một URL nhà duy nhất (điểm đã nêu trong phân tích GSC 1 năm: cần một URL nhà).
- Không thấy dấu hiệu chặn index, canonical sai hay lỗi hiện tại. Thời gian tải ~2,5s là chậm vừa, không phải nguyên nhân rớt hạng đột ngột.

## 2. SERP mẫu hôm nay (26/12, mẫu một lần)

- Tìm "máy chế biến gỗ" qua công cụ tìm kiếm của HAKU: top 5 mẫu là maygovietducmiennam.com, techmartvietnam.com.vn, kynghexanh.com, maychebiengotn.com, giacongclc.com — **không thấy daiphucvinh.com.vn trong 5 kết quả đầu của mẫu này**, cũng không thấy cụm Quốc Duy. Mẫu một lần, cá nhân hóa/vị trí unknown, vị trí TP.HCM unknown theo chuẩn §3A — không dùng mẫu này kết luận vị trí 23–24, chỉ ghi nhận không còn ở top đầu trong mẫu.
- `site:daiphucvinh.com.vn máy chế biến gỗ`: trang vẫn được index (bài Ngành máy chế biến gỗ phần 2/4, bài cưa lọng CNC AI xuất hiện) — **không bị gỡ khỏi chỉ mục toàn site**.

## 3. Dữ liệu GSC đã có — không thấy lõm ngày 23/12

Toàn site theo ngày (file 1 năm + cửa sổ 19–24/12, khớp nhau):

| Ngày | Click | Hiển thị | CTR | Vị trí |
|---|---|---|---|---|
| 19/12 | 52 | 2.292 | 2,27% | 5,7 |
| 20/12 | 64 | 2.774 | 2,31% | 5,9 |
| 21/12 | 104 | 3.330 | 3,12% | 5,8 |
| 22/12 | 75 | 3.699 | 2,03% | 5,4 |
| **23/12** | **97** | **3.147** | **3,08%** | **5,3** |
| 24/12 | 109 | 3.075 | 3,54% | 5,6 |

- **Ngày 23/12 không lõm**: click/hiển thị/vị trí đều trong dải bình thường của tuần, vị trí 5,3 còn tốt nhất cửa sổ. Nếu web lỗi 3 giờ, Google hoặc không crawl trúng khung lỗi ở quy mô lớn, hoặc lỗi không trả 5xx cho Googlebot (ví dụ lỗi phía giao diện/JS, lỗi một phần), hoặc khung lỗi rơi giờ thấp điểm.
- Truy vấn "máy chế biến gỗ": 12 tháng **175 click / 3.357 hiển thị / CTR 5,21% / vị trí 7,53**; cửa sổ 19–24/12 **7 click / 30 hiển thị / CTR 23,3% / vị trí 8,93** (mẫu nhỏ, truy vấn ẩn danh nhiều — bảng truy vấn chỉ ~23% click). **Vị trí trung bình GSC chưa từng ở top 2–3 trong dữ liệu này**; top 2–3 anh quan sát nhiều khả năng là vị trí theo địa phương/thiết bị/cá nhân hóa cụ thể, và cú rớt 23–24 cũng có thể thuộc cùng lát cắt đó, hoặc xảy ra 25–26/12 sau điểm dữ liệu cuối 24/12.
- Trang chủ 19–24/12: 51 click/521 hiển thị/vị trí 6,44; `/san-pham/`: 7/209/6,16 — cả hai còn nhận hiển thị bình thường tới 24/12. File xuất không có cặp truy vấn×trang nên chưa xác định URL nào đang xếp hạng cho truy vấn này (`unknown`, cần xuất lọc theo truy vấn trong GSC).

## 4. Đánh giá cơ chế

- **Lỗi 3 giờ thường không tự gây rớt bền**: Googlebot gặp 5xx/timeout sẽ thử lại, giữ bản index cũ; chỉ khi lỗi kéo dài nhiều ngày, hoặc trả 404/410, hoặc trang trắng/noindex trong lúc crawl, trang mới bị gỡ tạm và rớt sâu. Rớt tạm thời sau sự cố ngắn thường hồi trong vài ngày tới ~2 tuần sau khi Google crawl lại thành công.
- Bằng chứng hiện có **không ủng hộ** kịch bản "lỗi 3 giờ ngày 23 làm rớt toàn cục": GSC ngày 23–24 bình thường, trang còn index, canonical/robots sạch. Ba giả thuyết còn lại, theo thứ tự khả dĩ:
  1. **Biến động lát cắt địa phương/thiết bị + core update tháng 12** (rollout kết thúc 18/12, cửa sổ đọc đầu 19–24/12 vị trí toàn site cải thiện nhưng CTR giảm) — từ khóa đầu vốn tranh chấp/fluctuating với cụm Quốc Duy, hai URL nhà cùng nhắm một truy vấn làm tín hiệu loãng, dễ dao động mạnh theo lát cắt.
  2. **Cú rớt xảy ra 25–26/12**, sau dữ liệu GSC hiện có, trùng lúc C1/C2 đăng + 301 (25/12) — thay đổi internal link/sitemap cùng tuần có thể làm Google đánh giá lại, nhưng C1/C2 không nhắm truy vấn này nên tác động trực tiếp thấp.
  3. **Googlebot crawl trúng khung lỗi** ở một số URL chủ lực (trang chủ/`/san-pham/`) dù số toàn site không lõm — cần log hosting/GSC Crawl stats để xác nhận, hiện `unknown`.
- Phân biệt: panel saw v2 đăng 23/12 và WM-0820AI 21/12 không liên quan truy vấn đầu; không sửa nội dung ồ ạt lúc này vì dễ biến dao động tạm thành thay đổi thật khó truy vết.

## 5. Kế hoạch phục hồi và theo dõi

**Việc ngay (anh):**
1. Kiểm log hosting khung lỗi 23/12: giờ bắt đầu/kết thúc, mã lỗi trả ra (5xx/404/trắng), Googlebot có crawl trúng không; xem GSC → Cài đặt → Thống kê thu thập dữ liệu ngày 23–24/12 và Kiểm tra URL cho trang chủ + `/san-pham/` (trạng thái index, lần crawl cuối, canonical Google chọn).
2. Trong GSC, lọc truy vấn "máy chế biến gỗ" → tab Trang để chốt URL nào đang xếp hạng; xuất cửa sổ 19–26/12 khi có dữ liệu 25–26 để thấy cú rớt có vào GSC không.
3. Request index URL nhà sau khi chốt (đề xuất `/san-pham/` vì title khớp truy vấn, trang chủ giữ vai thương hiệu) — một lần, không spam.
4. Chốt một URL nhà cho từ khóa đầu và tăng internal link anchor "máy chế biến gỗ" trỏ về URL đó từ bài C2 top-10, C1 và các danh mục lớn (≤1 anchor/trang theo chuẩn), đồng thời giảm trùng lặp title trang chủ nếu anh đồng ý — việc này giải quyết gốc dao động, làm sau khi có dữ liệu lọc truy vấn.

**Theo dõi 7–14 ngày (HAKU, chỉ số):** vị trí/CTR truy vấn trong GSC theo ngày, click/hiển thị URL nhà, mẫu SERP cùng điều kiện mỗi 2–3 ngày (ghi rõ mẫu), trạng thái index. Ngưỡng leo thang: sau 14 ngày vị trí GSC vẫn >15 hoặc hiển thị truy vấn giảm >50% so nền 19–24/12 → mở đợt can thiệp nội dung/internal link sâu + rà backlink URL nhà; nếu hồi về ≤10 trong 7 ngày → dao động tạm, chỉ giữ việc chốt URL nhà.

**Phòng ngừa:** bật uptime monitor ngoài (kiểm trang chủ + `/san-pham/` mỗi 5 phút, cảnh báo Zalo/email khi lỗi >10 phút), giữ log lỗi ít nhất 30 ngày, trang lỗi bảo trì trả 503 + Retry-After thay vì 404/trắng khi bảo trì có kế hoạch, và quy trình báo HAKU ngay khi sự cố >1 giờ để ghi mốc tách nhiễu SEO.

## Việc của anh (tóm tắt)

Log hosting + Crawl stats/URL Inspection hai URL, xuất GSC lọc truy vấn "máy chế biến gỗ" theo trang, chốt URL nhà, bật uptime monitor. Phần còn lại HAKU theo dõi và báo khi chạm ngưỡng.
