# Brief gói nâng cấp trang Máy CNC AI Nesting — 23/12/2026

Hải Triều duyệt 23/12/2026 nâng cấp trang AI Nesting theo chuẩn cấu trúc A–K
(chuẩn hợp nhất `seo-repo/seo-noi-dung/chuan-viet-noi-dung-danh-muc-va-bai-viet.md`,
checklist 29 mục). Gói gồm CSV 18 cột, preview HTML và brief này. Chưa sửa live,
chưa push GitHub.

## Cách dán — trang landing slug gốc, không phải danh mục

Trang `https://daiphucvinh.com.vn/may-cnc-ai-nesting` là landing ở slug gốc, có
lưới 7 sản phẩm và H1 do template xuất, không nằm dưới `/san-pham/` như danh mục
panel saw. CSV giữ format 18 cột của gói danh mục để qua script cổng; khi dán vào
CMS, đối chiếu trường như sau và **anh xác nhận lại tên trường thật trên màn hình
quản trị của landing** trước khi dán:

| Cột CSV | Dán vào đâu |
|---|---|
| MetaTitle | Trường SEO title / tiêu đề trang của landing (thay title kèm "2025 - 2026" hiện tại) |
| MetaKeyword | Trường meta keywords của landing |
| MetaDescription | Trường meta description (157 ký tự, thay bản 141 ký tự) |
| ShortContentNew | Trường mô tả ngắn / trích đoạn của landing nếu CMS có; không có trường này thì bỏ qua, không dán vào nội dung chính |
| ContentNew | Trường nội dung chính của landing, thay toàn bộ khối `<div class="dDescP">` cũ; giữ nguyên lưới 7 sản phẩm và H1 do template xuất, không dán trùng lưới vào nội dung |
| SchemaNew | Trường schema / FAQ schema riêng của landing nếu CMS có; không dán vào ContentNew. Nếu CMS tự sinh FAQPage từ khối FAQ hiển thị thì không dán SchemaNew để tránh trùng schema |
| Các cột còn lại | Cột quản trị gói, không dán lên web |

Token `[HE_THONG_SHOWROOM]` giữ nguyên dạng token trong ContentNew (bản live đang
hiển thị khối showroom đã render). Khối "Tham khảo các dòng máy khác" ở cuối trang
live không đưa vào gói vì chưa xác minh đó là token `[THAM_KHAO_PRODUCT]` hay
template tự xuất; anh xác nhận khi dán để tránh trùng khối.

## Hiện trạng live 23/12/2026 (crawl HTML gốc)

- HTTP 200, title và H1: "Máy CNC AI Nesting | Máy chế biến gỗ công nghệ cao,
  tối ưu ván 2025 - 2026"; meta description 141 ký tự (dưới chuẩn 150–160).
- Nội dung chính khoảng 2.968 từ, 9 H2, FAQ hiển thị 5 câu khớp FAQPage schema
  5 câu, không có mục lục TOC, có CTA cuối FAQ, 1 video YouTube
  `STJQgI45Wl0` (WM-0630AI-R, kênh Đại Phúc Vinh CNC Quy Nhơn, kiểm chứng oEmbed).
- Lưới 7 model Woodmaster: WM-0630AI-R2D, WM-0625AI-R, WM-0830AI-LS,
  WM-0820AI-RT2D, WM-0820AI-RT, WM-0630AI-R, WM-250AI-CL. Giá Liên hệ toàn bộ,
  bảo hành 12 tháng công bố trên từng trang sản phẩm.
- Vấn đề nội dung chính: bản live trộn hai intent khác nhau. Lưới máy thật là
  máy lọng phôi gỗ tự nhiên có camera quét khuyết tật, laser vẽ đường và phân
  loại màu; nhưng văn bản viết như máy nesting ván MDF, HDF cho tủ bếp, tủ áo,
  kèm claim không truy vết được về trang sản phẩm: tiết kiệm thêm 10–15% vật
  liệu, tăng năng suất 30–50%, chính xác phân loại 98%, dự báo bảo trì bằng AI,
  linh kiện OSAI/Syntec/Yaskawa/Hiteco/EUROVAC, phần mềm Woodmaster/Holztek,
  "phân phối độc quyền", Holztek mạnh về AI Laser Nesting. Gói mới bỏ toàn bộ
  claim này khỏi nội dung đăng, đưa vào điểm chờ xác nhận bên dưới.
- Bản live còn nhắc "Top 6 dòng máy nền tảng" MK4, HT-R4, Pro-1A, HT-R4F,
  Pro-R4F, Pro-R1V9F là máy nesting ván, không thuộc lưới 7 model của trang;
  gói mới thay bằng phân loại đúng 7 model và link về danh mục nesting ván.

## Đối thủ và what-to-skip

Audit tuần 21/12/2026
(`project-daiphucvinh-com-vn/seo/phan-tich-seo/doi-thu/bao-cao-tuan-2026-12-21.md`):
KINGWOODMAC đăng bài công nghệ CNC AI Nesting ngày 15/12/2026, khoảng 3.669 từ,
19 H2, meta 152 ký tự, không FAQ/Product schema, passage shape dạng giải thích
công nghệ gồm nhận diện phôi, phát hiện khuyết tật, tối ưu đường cắt theo meta.
Trang của mình khi đó khoảng 4.766 từ toàn trang, 9 H2, meta 141, có FAQ schema.

What-to-skip theo chuẩn bằng chứng và mục 3.6 chuẩn nội dung: không sao chép cấu
trúc 19 H2 của KINGWOODMAC, không đua độ dài, không nhận claim nhận diện phôi
hay tối ưu đường cắt vượt quá dữ kiện máy thật của mình. Chỉ học passage shape:
khối định nghĩa đứng độc lập, đoạn đầu H2 trả lời trực tiếp, bảng best-for và
FAQ khớp schema. Thứ hạng, lưu lượng và hiệu quả trích dẫn AI hiện là `unknown`,
không suy đoán từ độ dài hay số H2.

## Đề xuất A–K: áp / không áp cho trang này

| Mục | Áp? | Cách áp trong gói |
|---|---|---|
| A Định nghĩa + phân định | Có | Khối định nghĩa trước TOC phân định AI Nesting phôi tự nhiên với nesting ván MDF/MFC và CNC router thường; H2 đầu mở rộng phân định, link danh mục nesting ván |
| B Best-for/không phù hợp + đa điều kiện | Có | Bảng so sánh 6 lựa chọn đủ 5 cột chuẩn gồm không phù hợp khi và đánh đổi chính; bảng chọn nhanh 7 tổ hợp điều kiện, mỗi hàng đủ điều kiện, lựa chọn, lý do, loại trừ |
| C Báo giá/hao mòn/bàn giao + phân bổ FAQ | Có | H2 báo giá gồm yếu tố cấu hình, hao mòn mũi cắt/thấu kính/camera, giao lắp nghiệm thu; không giá số, không chu kỳ thay dao bịa. FAQ 8 phân bổ: 1 định nghĩa/phân định, 1 camera quét, 1 chọn 1–2 bàn, 1 laser khác router, 1 mặt bằng/điện, 1 báo giá, 1 giao lắp/bảo hành, 1 lỗi vùng loại trừ |
| D E-E-A-T/nguồn dữ kiện/case | Một phần | Khối nguồn dữ kiện + ngày kiểm chứng 23/12/2026; 3 ảnh bàn giao thật máy phay lọng AI tại Đồng Nai, không nêu tên khách, không gọi case study vì thiếu trường quy mô/kết quả. Tác giả/ngày hiển thị chờ kiểm chứng CMS |
| E Bảng/bước trích xuất | Phần không cần pilot | Câu dẫn bảng nêu phạm vi và nguồn; bảng không gộp ô; chưa dùng `ol`/`figure`/`dl` |
| F Chuyển giao video + khuôn lỗi | Có | Video `STJQgI45Wl0` giữ từ bản live, caption đúng tên video WM-0630AI-R; bảng đối chiếu nhận/loại bên dưới. Bốn H3 lỗi theo khuôn dấu hiệu, nguyên nhân, cách tránh |
| G Cổng kiểm chứng trước khi viết | Có | Bảng đối chiếu lưới, bảng, FAQ, meta, caption bên dưới, kiểm kê live 23/12/2026 |
| H Outline bài công nghệ/tách trang | Một phần | Trang này là landing công nghệ kèm lưới máy nên áp tinh thần khung 2.3 gồm định nghĩa, nguyên lý, giới hạn, phù hợp/không phù hợp, hiểu lầm, bằng chứng máy thật; không tách trang hẹp mới |
| I Outline trang sản phẩm chủ lực | Không | Ngoài phạm vi gói landing; thông số 3 model WM-0630AI-R2D, WM-0820AI-RT, WM-0820AI-RT2D truy vết riêng ở phân loại và bảng thông số |
| J Schema ngoài FAQPage | Không | Chờ kiểm chứng CMS xuất schema; giữ FAQPage khớp hiển thị, cách dán SchemaNew ghi ở mục Cách dán |
| K Trần độ dài theo intent | Có | Khoảng dự kiến landing công nghệ kèm lưới 7 model: 3.800–4.500 từ; bản gói 4.478 từ |

## Bảng đối chiếu G (lưới – bảng – FAQ – meta – caption)

Kiểm kê live 23/12/2026, thông số lấy từ HTML gốc `#tabs-desc1`/`#tabs-tskt`
của từng trang sản phẩm:

| Model | Chức năng | Khổ làm việc | Dày phôi tối đa | Tốc độ | Tổng công suất |
|---|---|---|---|---|---|
| WM-0625AI-R | Lọng router 1 bàn | 650 x 2.500mm | 100mm | Cắt 0–5m/phút, mũi 5–8mm | 22kW |
| WM-0630AI-R | Lọng router 1 bàn | 650 x 3.000mm | 100mm | Cắt 0–5m/phút, mũi 5–8mm | 22kW |
| WM-0630AI-R2D | Lọng 2 bàn kép, 1 quét + 2 cắt | 3.000 x 650 x 100mm | Theo khổ làm việc 100mm | Cắt 10m/phút, mũi 6–8mm | 45kW |
| WM-0820AI-RT | Phay lọng router 1 bàn | 800 x 2.000mm | 30mm | Cắt 0–10m/phút, trục 12kW, 24.000 vòng/phút | 17kW, 3 pha 380V |
| WM-0820AI-RT2D | Phay lọng router 2 bàn | 800 x 2.000mm x 2 bàn | 30mm | Cắt 0–10m/phút, 2 trục 12kW | 36kW, 3 pha 380V |
| WM-0830AI-LS | Laser vẽ đường lọng | 800 x 3.000mm | 60mm | Khắc 0–30m/phút, laser 150W | 4kW |
| WM-250AI-CL | Phân loại phôi theo màu | Phôi 100–1.500 x 25–250mm, băng tải 3.000 x 400mm | 5–50mm | Băng tải 0–50m/phút, 4 bộ đẩy | Không công bố trong bảng thông số |

- Bảng so sánh và bảng chọn nhanh chỉ dùng giới hạn trên; điểm loại trừ cứng
  nhất là nhóm 0820 phôi tối đa 30mm và laser chỉ vẽ đường, không cắt hoàn thiện.
- Bảng `fv-spec` tổng hợp 6 model cắt/vẽ, loại WM-250AI-CL vì khác chức năng;
  mọi hạng mục đều có trên trang sản phẩm của các model thuộc phạm vi bảng.
- FAQ 8 khớp SchemaNew từng câu hỏi và đáp án; không câu nào mâu thuẫn bảng.
- Meta 157 ký tự hứa đúng nội dung lưới có: quét khuyết tật, lọng router
  1–2 bàn, laser vẽ đường, phân loại màu, 7 model Woodmaster.
- Caption: 3 ảnh sản phẩm khớp model WM-0630AI-R2D, WM-0820AI-RT,
  WM-0820AI-RT2D, URL độ nét cao dạng gạch dưới; 3 ảnh bàn giao khớp album
  nguồn, caption ghi dòng máy và địa phương Đồng Nai, không khẳng định model
  vì tiêu đề album và ảnh không đọc được mã model.
- Fan-out đã phủ trong cùng bài: AI Nesting là gì, khác nesting ván và router
  thường, camera quét khuyết tật gì, chọn 1 hay 2 bàn, laser khác router,
  mặt bằng và điện, giá phụ thuộc gì, giao lắp bảo hành, vùng loại trừ thủ công.
  Câu hỏi đa điều kiện trong bảng chọn nhanh xây từ tổ hợp điều kiện đo được
  của lưới máy; chưa có dữ liệu câu hỏi khách hàng thật đã bỏ PII cho trang này
  nên không khẳng định đó là nguyên văn câu hỏi khách.

## Bảng đối chiếu F (tư liệu video)

| Nội dung video `STJQgI45Wl0` | Xử lý |
|---|---|
| Máy CNC AI Nesting lọng router WM-0630AI-R vận hành | Nhận: nhúng iframe cổ điển 560 x 315 ở H2 nguyên lý, caption đúng tên video kiểm chứng qua oEmbed, kênh Đại Phúc Vinh CNC Quy Nhơn |
| Số liệu sản lượng, tỷ lệ tiết kiệm vật liệu trong video hoặc bản live | Loại: không trích số phần trăm nào vào bài vì chưa có nguồn đo truy vết được |
| Video trên trang WM-0820AI-RT và WM-0820AI-RT2D | Loại: video nhúng ở hai trang này là video laser WM-0830AI-LS, sai nhãn model nên không dùng trong gói |

## Thay đổi so bản live

1. Title bỏ mốc "2025 - 2026", meta 141 lên 157 ký tự, đồng bộ intent phôi tự nhiên.
2. Thêm khối định nghĩa + phân định trước TOC và TOC anchor 12 mục.
3. Viết lại nguyên lý theo dữ kiện thật: camera quét vỏ cây, mắt gỗ, vết nứt;
   AI xếp bản vẽ; router cắt hoặc laser vẽ; vùng loại trừ thủ công.
4. Phân loại đúng 7 model theo chức năng và độ dày phôi, kèm 3 ảnh sản phẩm
   độ nét cao của WM-0630AI-R2D, WM-0820AI-RT, WM-0820AI-RT2D.
5. Thêm ma trận best-for/không-phù-hợp và bảng chọn đa điều kiện 7 tổ hợp.
6. Thêm bảng thông số `fv-spec` 6 model cắt/vẽ và checklist kỹ sư.
7. Thêm yếu tố báo giá, hao mòn, bàn giao; bốn lỗi khuôn dấu hiệu, nguyên
   nhân, cách tránh; CTA giữa bài và CTA cuối FAQ đúng hộp chuẩn.
8. Thêm 3 ảnh bàn giao thật tại Đồng Nai và khối nguồn dữ kiện.
9. FAQ 5 lên 8 câu khớp schema; bỏ claim phần trăm, linh kiện và độc quyền
   chưa truy vết khỏi nội dung đăng.

## Điểm chờ Hải Triều xác nhận

1. Trường dán thật của landing trong CMS theo bảng Cách dán, gồm CMS có tự sinh
   FAQPage hay phải dán SchemaNew, và khối "Tham khảo các dòng máy khác" là
   token hay template tự xuất.
2. Claim bị bỏ có dữ kiện xác nhận để đưa lại không: tiết kiệm vật liệu
   10–15%, năng suất 30–50%, chính xác phân loại 98%, dự báo bảo trì, linh kiện
   OSAI/Syntec/Yaskawa/Hiteco/EUROVAC, phần mềm Woodmaster/Holztek, phân phối
   độc quyền Woodmaster và Holztek. Chưa xác nhận thì giữ ngoài bài như gói này.
3. Model cụ thể trong album bàn giao máy phay lọng AI tại Đồng Nai
   (`3_3064.jpg`, `3_3065.jpg`, `3_3067.jpg`): caption hiện ghi dòng máy và địa
   phương, anh xác nhận mã model và quyền nêu địa phương thì bổ sung caption.
4. Intent trang: gói này chốt landing AI Nesting là nhà nội dung cho lọng phôi
   tự nhiên quét khuyết tật, nesting ván MDF/MFC thuộc danh mục
   `/san-pham/may-cnc-nesting/`. Nếu anh muốn trang giữ cả intent nesting ván
   thì cần quyết định lại từ khóa chính và lưới sản phẩm trước khi dán.
5. H1 template có đổi theo MetaTitle mới khi dán không, hay H1 là trường riêng
   cần sửa cùng lúc để bỏ mốc "2025 - 2026".

## Kiểm chứng

Script `kiem-tra-goi-danh-muc.py` trên thư mục gói ngày 23/12/2026:
**18 PASS, 0 WARN, 0 FAIL**. FAQ hiển thị 8 == schema 8, meta 157 ký tự,
TOC 12/12, cụm ngành "chế biến gỗ" 5 lần, điểm dấu hiệu AI 0,0, 0 inline style,
token showroom 1 lần, bài 4.478 từ. Toàn bộ 12 link và ảnh trong ContentNew
kiểm HTTP 200 ngày 23/12/2026 gồm danh mục nesting ván, 3 trang model, 3 ảnh
sản phẩm độ nét cao, 3 ảnh bàn giao và video YouTube. Ba ảnh bàn giao đã tải về
nhìn duyệt: máy phay lọng AI Woodmaster tại nhà xưởng, cụm quét ghi
AI-WoodCutter, ảnh thứ ba thấy hai máy đặt cạnh nhau.
