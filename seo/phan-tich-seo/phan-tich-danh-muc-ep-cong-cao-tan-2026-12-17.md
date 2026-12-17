# Phân tích danh mục máy ép cong cao tần — chuẩn hóa từ khóa / tách danh mục hấp làm mềm gỗ (17/12/2026)

Trang đích: https://daiphucvinh.com.vn/san-pham/may-ep-cong-cao-tan/
Yêu cầu của Hải Triều: phân tích toàn bộ sản phẩm để chuẩn hóa bộ từ khóa hoặc tạo danh mục mới nếu cần; bổ sung từ chung "máy chế biến gỗ" và ba từ khóa lò hấp làm mềm gỗ / nồi hấp làm mềm gỗ / máy hấp làm mềm gỗ.
Phương pháp: crawl HTML gốc trang danh mục (2 trang lưới) + từng trang chi tiết, trích pane `#tabs-desc1` (hãng/model/giá/đặc điểm nổi bật) và `#tabs-tskt` (bảng thông số) theo bài học crawl 17/12; đối chiếu plan v5; quan sát SERP 4 truy vấn ngày 17/12/2026. Chỉ đọc live, chưa sửa gì.
Kiểm kê chi tiết: `seo/du-lieu/kiem-ke-sp-ep-cong-cao-tan-2026-12-17.csv` (24 SP).

## 1. Hiện trạng trang

- HTTP 200, canonical đúng URL, robots index/follow. Title/H1: "Máy Ép Cao Tần: Ép Cong & Uốn Cong Gỗ Tự Nhiên | Đại Phúc Vinh CNC". Meta description nhắc "kèm hấp mềm và sấy cao tần đồng bộ".
- Lưới thực **24 sản phẩm** (trang 1: 18, trang 2: 6; 12 khối đầu trang 1 là sản phẩm nổi bật/mới trùng lưới, không tính thêm). Plan v5 ước tính 37 SP — số cũ, không còn đúng.
- Bài danh mục khoảng 1.889 từ (gồm FAQ/showroom), 7 H2, FAQ hiển thị 5 câu == FAQPage schema 5 câu (chuẩn hiện hành là 8), có khối CTA cuối FAQ. Plan v5 ghi trạng thái "đã làm mới — live khớp bản chuẩn, 1.720 từ" từ 04/12, từ khóa chính đang gán **"máy ép cao tần"**, MetaKeyword đã có "máy hấp mềm gỗ, lò sấy gỗ cao tần" nhưng bài không triển khai hai chủ đề này.
- Đếm trong phần bài: "máy ép cong cao tần" 18 lần, "máy ép cao tần" 6, "máy uốn cong" 2; **"lò hấp / nồi hấp / máy hấp / hấp mềm / làm mềm gỗ" đều 0 lần** — ba từ khóa anh nêu chưa có mặt trong nội dung, chỉ meta description nhắc "hấp mềm" một lần.
- Lớp từ chung: "chế biến gỗ" 10 lần trong bài, trong đó "máy chế biến gỗ" 8 lần — đã vượt dải chuẩn 4–8 lần biến thể tự nhiên; việc cần làm không phải cộng thêm mà là **giữ lớp này khi viết lại và phân bổ lại biến thể** (máy/ngành/xưởng/dây chuyền chế biến gỗ), tránh dồn một cụm nguyên văn.
- Link nội bộ trong bài chỉ 2 link (cưa rong, cắt ván công nghiệp); bài không link sang cảo lắp ráp khung cao tần, trong khi trang cảo khung đã link về đây 2 lần — thiếu link hai chiều và thiếu đoạn phân định hai dòng.
- Sitemap (quy ước 17/12: changefreq+priority = danh mục) có 132 danh mục; **không có danh mục hấp làm mềm hay sấy gỗ riêng** — toàn bộ máy hấp và lò sấy đang nằm chung trong danh mục ép cong này.

## 2. Toàn bộ sản phẩm — 24 SP thuộc 4 họ máy khác nhau

Phân nhóm theo bản chất từ bảng thông số + đặc điểm nổi bật trang chi tiết (chi tiết từng model trong CSV kiểm kê; giá toàn bộ "Liên hệ", bảo hành 12 tháng, hãng Woodmaster/Holztek - Trung Quốc):

| Họ máy | Số SP | Model |
|---|---:|---|
| Ép cong cao tần thật (bộ ép thủy lực + tủ phát cao tần, ép ván plywood/MDF theo khuôn) | 3 bộ + 2 tủ rời | HT49x120TSE2 (120T, khổ 3000×1300), HT48X120T+HT-30HG-2P (120T + tủ 30kW/2 cổng), WM-30HG2+WM-100TX2 (2 cổng); tủ rời HT-30HG-2P, HT-30HG2 |
| Ép nguội thủy lực (thân ép, dùng kèm tủ cao tần) | 4 | HT-120T2 (120T 1 chiều), HT-220T2H (220T 3 chiều), HT-100T/2 (100T 2 bàn), HT-100TS (100T ép uốn cong) |
| Uốn cong gỗ solid sau hấp (thủy lực, không cao tần) | 3 + 2 bộ | WM-3180BW (300–1800mm, bán kính min 175mm), WM-2200SWB (240T), WM-1800JSB (bán kính min 160mm); bộ WM-BL2200+WM-3180BW, bộ WM-1600HBP (gồm 2 lò hấp) |
| **Hấp làm mềm gỗ thuần** (buồng/nồi hấp hơi áp suất) | **4** | WM-BL2200 (Ø600×2000, 0,35MPa, 27kW), WM-BL3800 (Ø600×3800, 0,35MPa, 27kW), WM-D700STN (Ø700×2000, 45kW, thiết kế 175°C/0,8MPa), WM-D900x2000JST (Ø900×2000, 120–160°C, PLC, 48kW) |
| Sấy gỗ (cao tần/chân không) | 6 | WM-DR3-20K, WM-DR3J (3m3/20kW), WM-DR6-30K (6m3/30kW), WM-DR10J, WM-DR10-50K (10m3/30kW), WM-DR10 (sấy gió nóng chân không 10m3) |

Kết luận bản chất: chỉ **5/24 SP** (3 bộ + 2 tủ) đúng nghĩa "ép cong cao tần"; cộng thân ép nguội dùng kèm tủ là 9/24. Hấp làm mềm thuần 4 SP + 2 bộ chứa lò hấp; sấy gỗ 6 SP là họ lệch chủ đề nhất (sấy khô sau gia công, không liên quan ép cong). Danh mục hiện là nhà chung của cả dây chuyền tạo hình cong + sấy, tên danh mục chỉ phủ một họ.

Bất thường dữ liệu cần xử lý khi chuẩn hóa (ghi trong CSV):
- WM-30HG2+WM-100TX2 và bộ WM-BL2200+WM-3180BW không có bảng thông số ở pane `#tabs-tskt`.
- Bộ HT48X120T tên ghi bàn "1300x25000mm", bảng ghi khổ làm việc 2500×1300mm — nghi thừa một số 0.
- Sấy trùng thông số: WM-DR10J và WM-DR10-50K cùng 10m3/30kW (tên 50K nhưng bảng 30kW); WM-DR3-20K và WM-DR3J cùng 3m3/20kW — nghi trùng model/đổi mã.
- HT49x120TSE2 tên "bộ máy ép cong cao tần" nhưng bảng chỉ có thân ép, không nêu tủ cao tần đi kèm.

## 3. Từ khóa và SERP (quan sát 17/12/2026, volume CHƯA ĐO)

- **"máy ép cong cao tần"**: SERP thương mại rõ — Hoàng Quân HF (trang danh mục máy ép uốn cong cao tần), mayghepgocaotan.com thuộc cụm Quốc Duy (SM C33H10 2 cổng, bài top 3+ máy uốn cong), KINGWOODMAC (bài phân loại máy ép cong cao tần). Ý định: mua máy ép ván plywood/MDF cong theo khuôn + tủ phát. Trang đích của mình không xuất hiện trong các kết quả đầu quan sát được.
- **"lò hấp làm mềm gỗ" / "nồi hấp làm mềm gỗ" / "máy hấp làm mềm gỗ"**: cả ba truy vấn đều **không có trang thương mại Việt Nam nào ở top** — kết quả là bài hướng dẫn cách làm mềm gỗ, tài liệu kỹ thuật nước ngoài về steam bending, bằng sáng chế, và một bài Công Thương về nồi hấp gỗ nghiên cứu (0,3m3, 100–150°C). Quốc Duy, KINGWOODMAC, Long Phát không có trang riêng cho hấp làm mềm trong quan sát này.
- Ý định hai nhóm **tách nhau về công đoạn**: hấp làm mềm là khâu dẻo hóa gỗ solid bằng hơi nước/áp suất trước khi uốn (lignin mềm ra, uốn ngay khi còn nóng ẩm); ép cong cao tần là ép ván mỏng nhiều lớp theo khuôn, sóng cao tần đóng rắn keo. Người tìm lò/nồi hấp cần buồng hấp; người tìm ép cong cao tần cần bộ ép + tủ phát. Hai nhu cầu mua khác nhau, chỉ gặp nhau ở dây chuyền uốn solid (hấp → uốn).
- Ba cách gọi hấp là đồng nghĩa cùng một thiết bị: sản phẩm thật của mình đang dùng "lò hấp" (WM-BL2200, WM-D900x2000JST) và "máy hấp" (WM-BL3800, WM-D700STN — mô tả model này tự gọi "nồi hấp"). Đặt một từ chính, hai từ còn lại làm phụ đồng nghĩa, không tách ba trang.

Bộ từ khóa chuẩn hóa đề xuất:
- Danh mục ép cong (giữ URL hiện tại): chính **máy ép cong cao tần** (thay "máy ép cao tần" quá rộng, dễ tranh chấp với ghép khung/ghép tấm); phụ: máy uốn cong gỗ cao tần, máy ép uốn cong gỗ, máy uốn cong gỗ tự nhiên/solid, máy ép nguội thủy lực ép cong; lớp ngành "máy chế biến gỗ" 4–8 lần biến thể.
- Nếu tách hấp: chính **lò hấp làm mềm gỗ**; phụ: máy hấp làm mềm gỗ, nồi hấp làm mềm gỗ, lò hấp mềm gỗ, máy làm mềm gỗ, buồng hấp gỗ; lớp ngành tương tự.

## 4. Hai phương án

### Phương án A — Giữ một danh mục, phủ cả ép cong + hấp mềm
Viết lại bài theo hai tuyến công nghệ trong một trang: tuyến 1 ép cong ván plywood bằng cao tần (bộ ép + tủ + thân ép nguội), tuyến 2 uốn gỗ solid (hấp làm mềm → ép uốn), mục riêng cho lò/nồi/máy hấp với 4 model + 2 bộ, FAQ nâng 5 → 8 có câu hỏi hấp, phân định cảo khung/ghép tấm, link hai chiều. Sấy gỗ 6 SP vẫn nằm lại (chỉ nhắc phụ) hoặc chuyển đi sau.
- Ưu: không đổi cấu trúc, lưới 24 SP dày, một trang gánh cả hai truy vấn, thi công nhanh.
- Nhược: trang phải gánh hai ý định mua khác nhau, title/H1 không thể chứa cả hai từ chính; truy vấn hấp (SERP đang trống thương mại) khó lên top bằng một mục con trong trang ép cong; sấy vẫn lệch chủ đề.

### Phương án B — Tách danh mục hấp làm mềm gỗ mới (kèm tách sấy)
- Danh mục mới đề xuất slug `/san-pham/lo-hap-lam-mem-go/` (hoặc `/san-pham/may-hap-lam-mem-go/` — anh chốt), chuyển **6 SP**: 4 hấp thuần (WM-BL2200, WM-BL3800, WM-D700STN, WM-D900x2000JST) + 2 bộ chứa hấp (WM-BL2200+WM-3180BW, WM-1600HBP) hoặc giữ 2 bộ ở cả hai danh mục nếu CMS cho gán đa danh mục. Bài mới phủ ba từ lò/nồi/máy hấp, nguyên lý dẻo hóa, bảng thông số 4 model (đường kính/chiều dài/áp suất/nhiệt độ/công suất/chất liệu inox 304), quy trình hấp → uốn, FAQ 8, link chéo sang ép cong/uốn cong.
- Đồng thời đề xuất tách **sấy gỗ cao tần** (6 SP) thành danh mục riêng `/san-pham/lo-say-go-cao-tan/` — họ này đông thứ hai trong lưới và lệch chủ đề nhất; không tách thì danh mục ép cong vẫn còn 6 SP sấy.
- Danh mục ép cong còn 12 SP đúng chủ đề (3 bộ HF + 2 tủ + 4 thân ép nguội + 3 uốn solid), viết lại bài chuẩn hóa từ khóa chính "máy ép cong cao tần", FAQ 8, phân định cảo khung (khung cửa/tranh/hộc kéo) và ghép tấm.
- Ưu: mỗi trang một ý định, chiếm truy vấn hấp đang trống thương mại bằng trang chuyên biệt có sản phẩm thật; cây danh mục sạch theo họ máy.
- Nhược/rủi ro: lưới hấp 6 SP mỏng (4 thuần + 2 bộ, trong đó bộ trùng model lẻ); cần CMS tạo danh mục + chuyển/gán lại SP + link menu; volume ba từ hấp CHƯA ĐO nên chưa biết lưu lượng thật; nếu CMS không gán đa danh mục, 2 bộ phải chọn một nhà.

## 5. Khuyến nghị

**Phương án B**, làm theo đợt: đợt 1 tách hấp làm mềm gỗ (6 SP) + viết lại bài ép cong chuẩn hóa từ khóa; đợt 2 tách sấy gỗ cao tần khi anh duyệt. Căn cứ: (1) hấp và ép cong là hai công đoạn/ý định mua khác nhau, SERP hấp đang không có đối thủ thương mại — trang chuyên biệt có cơ hội giữ truy vấn mà mục con trong trang ép cong không làm được; (2) sản phẩm hấp thật đủ một lưới nhỏ có bảng thông số đầy đủ (Ø600–900, dài 2000–3800, 0,35–0,8MPa) để viết bài chuẩn; (3) giữ một trang như hiện tại đã chứng minh không phủ được hấp (0 lần xuất hiện trong bài dù meta có nhắc). Điều kiện kèm: đo volume ba từ hấp trước/sau khi tách để theo dõi, và xử lý trùng model sấy trước khi tách sấy.

## 6. Điểm cần Hải Triều xác nhận trước khi viết

1. Chọn phương án A hay B; nếu B, slug danh mục hấp là `lo-hap-lam-mem-go` hay `may-hap-lam-mem-go`, và 2 bộ chứa hấp (WM-BL2200+WM-3180BW, WM-1600HBP) chuyển hẳn hay gán cả hai danh mục.
2. Tách sấy gỗ cao tần thành danh mục riêng luôn hay để đợt sau; xác nhận trùng model WM-DR10J/WM-DR10-50K và WM-DR3-20K/WM-DR3J.
3. Từ khóa chính danh mục ép cong đổi từ "máy ép cao tần" (plan v5) sang "máy ép cong cao tần" như đề xuất không.
4. Bộ HT48X120T khổ bàn 2500×1300 hay 25000; HT49x120TSE2 có gồm tủ cao tần không; bổ sung bảng thông số cho WM-30HG2+WM-100TX2 và bộ hấp+uốn.
5. Lớp "máy chế biến gỗ": bài hiện 10 lần "chế biến gỗ"/8 lần cụm nguyên văn — xác nhận viết lại giữ dải 4–8 lần biến thể tự nhiên theo chuẩn, không cộng thêm.
