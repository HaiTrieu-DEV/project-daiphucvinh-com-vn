# Brief gói nội dung — Máy hấp làm mềm gỗ (danh mục MỚI, phương án B) (17/12/2026)

Trang đích đề xuất: https://daiphucvinh.com.vn/san-pham/may-hap-lam-mem-go/ — **slug đề xuất, Hải Triều đổi được trước khi tạo danh mục** (phương án còn lại trong báo cáo: `/san-pham/lo-hap-lam-mem-go/`).
Từ khóa chính: **máy hấp làm mềm gỗ**; phụ đồng nghĩa: **lò hấp làm mềm gỗ**, **nồi hấp làm mềm gỗ** (cùng một dòng máy, phủ cả ba cụm nguyên văn ở H2 định nghĩa, FAQ 1, MetaTitle/MetaDescription/MetaKeyword; volume CHƯA ĐO).
Căn cứ: Hải Triều chốt phương án B ngày 17/12/2026 — tách danh mục hấp làm mềm gỗ khỏi danh mục ép cong cao tần. Nguồn dữ kiện: báo cáo `phan-tich-danh-muc-ep-cong-cao-tan-2026-12-17.md` + kiểm kê `kiem-ke-sp-ep-cong-cao-tan-2026-12-17.csv` (repo project-daiphucvinh-com-vn). Chuẩn viết: seo-knowledge-base `seo-noi-dung/chuan-viet-noi-dung-danh-muc-va-bai-viet.md`.
Chưa sửa live, chưa push GitHub.

## Lưới 6 sản phẩm

| Nhóm | Model | Trang sản phẩm hiện tại |
|---|---|---|
| Hấp thuần | WM-BL2200 (Ø600×2000mm, 0,35MPa, 27kW, inox 304) | /san-pham/lo-hap-lam-mem-go.html |
| Hấp thuần | WM-BL3800 (Ø600×3800mm, 0,35MPa, 27kW, inox 304) | /san-pham/may-hap-lam-mem-go-3800mm-wm-bl3800.html |
| Hấp thuần | WM-D700STN (Ø700×2000mm, gia nhiệt 45kW, thiết kế 175°C/0,8MPa, làm việc tối đa 0,7MPa) | /may-hap-lam-mem-go-duong-kinh-700mm-wm-d700stn |
| Hấp thuần | WM-D900x2000JST (Ø900×2000mm, 120–160°C, 0,4–0,6MPa, PLC, 48kW) | /lo-hap-gia-nhiet-lam-mem-go-d900-dai-2000mm-wm-d900x2000jst |
| Bộ hấp + uốn | WM-BL2200 + WM-3180BW (lò hấp kèm máy ép uốn cong solid) | /san-pham/bo-may-hap-mem-go-va-ep-uon-cong-go-tu-nhien-solid.html |
| Bộ hấp + uốn | WM-1600HBP (ép uốn thủy lực 400–1600mm + 2 lò hấp 1200×500×500mm + 30 khung khóa + 30 giá phơi) | /san-pham/bo-may-uon-cong-go-solid.html |

## Cách tạo danh mục + chuyển 6 SP trong CMS

1. Tạo danh mục mới trong CMS với slug đã chốt (đề xuất `may-hap-lam-mem-go` dưới `/san-pham/`), tên danh mục "Máy Hấp Làm Mềm Gỗ". Đặt vị trí trong cây danh mục/menu cạnh nhóm máy uốn cong/ép cong để khách tìm theo dây chuyền.
2. Gán 6 SP ở bảng trên vào danh mục mới. **Điểm anh xác nhận:** 2 bộ (WM-BL2200+WM-3180BW, WM-1600HBP) gán một danh mục hấp hay gán cả hai danh mục (hấp + ép cong/uốn cong) nếu CMS cho gán đa danh mục — gói này viết theo hướng 2 bộ thuộc danh mục hấp, nội dung không khẳng định cách gán.
3. Dán `ShortContentNew` vào mô tả ngắn, `ContentNew` vào nội dung, `SchemaNew` vào trường schema, cập nhật MetaTitle/MetaKeyword/MetaDescription theo CSV. Giữ nguyên token `<p>[HE_THONG_SHOWROOM]</p>` dạng token, không dán bản render.
4. Sau đăng: kiểm live lưới đủ 6 SP, FAQ hiển thị == schema, TOC bấm nhảy, CTA hotline mở/đóng popup, 0 inline style; bắn IndexNow; đo trích dẫn AI sau 28 ngày; theo dõi volume/rank ba cụm hấp sau khi tách.

## Link chéo cần thêm ở trang ép cong (làm cùng đợt đăng)

- Trang `/san-pham/may-ep-cong-cao-tan/` hiện chưa nhắc lò/nồi/máy hấp trong bài. Khi tách danh mục: thêm 1 đoạn phân định + link sang danh mục hấp mới (anchor "máy hấp làm mềm gỗ" hoặc "lò hấp làm mềm gỗ") ở mục phân loại/FAQ của bài ép cong, đồng thời bỏ câu meta nhắc "hấp mềm" nếu bài ép cong viết lại theo gói 1.
- Bài hấp mới đã link sẵn về `/san-pham/may-ep-cong-cao-tan/` và `/he-thong-cao-lap-rap-khung-cao-tan` ở mục phân định, nên chỉ còn chiều ép cong → hấp cần bổ sung khi đăng.
- Sấy gỗ (6 SP) chưa tách đợt này theo phương án B đợt 1; bài hấp phân định sấy bằng chữ, không link vì chưa có danh mục sấy riêng.

## Khối dữ kiện riêng

- Bảng fv-spec tổng hợp từ bảng thông số công bố của 4 model hấp thuần (đường kính buồng, chiều dài lò, áp suất, công suất, chất liệu inox 304, mở cửa) — chỉ hạng mục 4/4 model hấp thuần (4/6 SP lưới, ≥50%) cùng công bố; cập nhật 12/2026. Nhiệt độ (chỉ 2/4 model công bố: WM-D700STN 175°C thiết kế, WM-D900x2000JST 120–160°C) để ở mục model, không đưa vào bảng.
- Phân nhóm 6 SP thật kèm link trang sản phẩm và ảnh máy thật độ nét cao (URL `_id.jpg` lấy từ trang chi tiết từng model, kiểm HTTP 200 ngày 17/12/2026: 37912, 47101, 52524, 52354, 37917, 37916).
- Thông số riêng có truy vết: WM-D700STN tự động ngừng/tái gia nhiệt, kiểm soát thời gian và áp suất (đặc điểm nổi bật trang SP); WM-D900x2000JST gioăng silicon bơm hơi, khóa liên động an toàn kép, thời gian làm mềm tùy mật độ/độ dày gỗ (bảng thông số trang SP); WM-1600HBP 30 khung khóa + 30 giá phơi (bảng thông số trang SP).

## Fan-out đã phủ

Định nghĩa + ba tên đồng nghĩa máy/lò/nồi hấp (H2 đầu, FAQ 1), nguyên lý hấp hơi dẻo hóa lignin (H2 nguyên lý, FAQ 2), phân loại 4 model thuần + 2 bộ, ứng dụng uốn solid (chân ghế, tay vịn, khung cong), quy trình hấp → uốn → cố định, chọn máy theo khổ phôi/sản lượng (FAQ 3), thời gian hấp (FAQ 4, không bịa số), phân định ép cong cao tần (FAQ 5), phân định sấy gỗ (FAQ 6), phân định cảo khung, an toàn áp suất/vận hành (FAQ 7), lỗi thường gặp (mở cửa còn áp, nứt gãy, hồi thẳng, gioăng hở), giá/bảo hành (FAQ 8). Video: chưa có video vận hành lò hấp đã kiểm chứng của kênh nhà trong nguồn đợt này nên không nhúng, ghi chờ bổ sung khi có video thật.

## Điểm chờ xác nhận (không khẳng định trong nội dung đăng)

1. **Slug cuối:** `may-hap-lam-mem-go` (đề xuất theo từ khóa chính anh chốt) hay `lo-hap-lam-mem-go` (đề xuất ban đầu trong báo cáo). Đổi slug sau khi tạo sẽ phải 301, nên chốt trước khi tạo danh mục.
2. **Gán 2 bộ:** WM-BL2200+WM-3180BW và WM-1600HBP chuyển hẳn sang danh mục hấp, hay gán cả hai danh mục (hấp + ép cong/uốn) nếu CMS hỗ trợ đa danh mục.
3. **Thông số 2 bộ chưa đầy đủ:** bộ WM-BL2200+WM-3180BW không có bảng thông số ở pane `#tabs-tskt` (kiểm kê 17/12) nên bài chỉ mô tả quy trình hai giai đoạn, không nêu thông số riêng của bộ; bộ WM-1600HBP có bảng nhưng 2 lò hấp trong bộ chỉ ghi kích thước 1200×500×500mm + gia nhiệt điện, thiếu áp suất/nhiệt độ/công suất lò. Cần bổ sung bảng thông số hai bộ trên trang sản phẩm, sau đó cập nhật bài nếu có số mới.
4. **Volume ba cụm hấp CHƯA ĐO** (SERP 17/12 trống trang thương mại VN): đo trước/sau khi tách để theo dõi, theo khuyến nghị trong báo cáo.
5. **Video:** chưa có video lò hấp kênh nhà đã kiểm chứng để nhúng; bổ sung khi quay/có video vận hành thật.

## Kiểm chứng

Script cổng `kiem-tra-goi-danh-muc.py` trên thư mục gói: **10 PASS, 0 WARN, 0 FAIL** — bài 3.598 từ, FAQ hiển thị 8 == schema 8 khớp từng câu, CTA cuối FAQ đạt, MetaDescription 156 ký tự (chứa cả ba cụm máy/lò/nồi hấp làm mềm gỗ), TOC 12/12 khớp id H2, inline style 0, cụm ngành "chế biến gỗ" 5 lần (dải 4–8, biến thể xưởng/dây chuyền/máy), khối trả lời đầu mỗi H2 25–90 từ, token showroom 1 lần, điểm dấu hiệu AI 0,0 (<10). Cụm nguyên văn trong ContentNew: "máy hấp làm mềm gỗ" 28 lần, "lò hấp làm mềm gỗ" 10 lần, "nồi hấp làm mềm gỗ" 7 lần. CSV 18 cột, 1 dòng, UTF-8 không BOM; preview chứa nguyên văn ContentNew. Link nội bộ (6 trang SP, ép cong, cảo khung, /san-pham/) và 6 ảnh độ nét cao kiểm HTTP 200 ngày 17/12/2026. Không bịa thời gian hấp/nhiệt độ ngoài số công bố của WM-D700STN và WM-D900x2000JST.
