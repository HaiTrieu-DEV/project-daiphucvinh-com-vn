# Báo cáo chuẩn hóa vai trò các website Đại Phúc Vinh — 24/12/2026

> Phạm vi: daiphucvinh.com.vn, daiphucvinh.com, holztek.com.vn, woodmaster.com.vn,
> irontek.com.vn, fuvico.com.vn. math4share.com ngoài phạm vi (không liên quan FUVICO).
> Phương pháp: kiểm live chỉ đọc tối 24/12/2026 (sitemap/robots/HTML thô, mẫu 6 trang/site),
> đối chiếu audit cụm 20/11, HOLZTEK 02/12 + 10/12, Woodmaster 16/12, PASF 22/11,
> content homes 21/11. Không sửa live, không công cụ tốn credits (chi phí 0).
> Chuẩn áp dụng: bằng chứng/chi phí/thực thể chốt 20/12; cấu trúc A–K + mục 2.5 chốt 22/12;
> quy trình ứng phó core update chốt 21/12 (December 2026 core update hoàn tất 18/12,
> đọc tác động từ 26/12). Số không đo được ghi `unknown`; mẫu trang nhỏ có caveat,
> không suy ra toàn site. Bằng chứng chi tiết ở phụ lục kèm zip.

## 1. Entity mapping (bắt buộc theo chuẩn 20/12)

| Thực thể | Domain | Ghi chú |
|---|---|---|
| Đại Phúc Vinh (nhà mình) | daiphucvinh.com.vn, daiphucvinh.com, holztek.com.vn, woodmaster.com.vn, irontek.com.vn, fuvico.com.vn | 6 site, một thực thể; site nhà không phải đối thủ của nhau |
| Quốc Duy (đối thủ) | quocduy.com.vn, semac.com.vn, cncnestingline.com, cabinetmaster.com.vn | Một đối thủ duy nhất, chiến lược vệ tinh theo phân khúc |
| KINGWOODMAC (đối thủ) | kingwoodmac.com | Mạnh gỗ tự nhiên |
| Long Phát CNC (đối thủ) | longphatcnc.com | Tư vấn giải pháp xưởng nội thất/xuất khẩu |

Hệ quả: chuẩn hóa vai trò trong nhà là để 6 domain cộng hưởng như một thực thể,
không phải để chúng "thắng" lẫn nhau. Đối thủ thật sự nhân bản cùng sản phẩm lên
nhiều domain với lời văn viết lại; lợi thế của mình phải là kỷ luật lãnh thổ +
dữ kiện riêng (ảnh bàn giao thật, thông số truy vết, case hiện trường mục 2.5).

## 2. Hiện trạng live 24/12/2026 (số đo hôm nay, tách khỏi số cũ)

| Site | Sitemap hôm nay | lastmod | FAQ schema vs hiển thị (mẫu) | JSON-LD mẫu | robots bot AI | llms.txt |
|---|---:|---|---|---|---|---|
| daiphucvinh.com.vn | 1.987 URL, 0 trùng, 0 `?page=` | 1.854/1.987 (93,3%), max 24/12/2026 | Khớp 24/24 câu | Parse OK 20/20, đúng loại | Không khai báo → citation + training đều được phép | 404 |
| daiphucvinh.com | 1.936 entry / 1.894 duy nhất, 42 trùng, 79 `?page=`, thiếu trang chủ | 0 | SP mẫu 0/5 và 0/4 câu hiển thị | Parse OK nhưng mỏng (chủ yếu Organization) | Như trên | 404 |
| holztek.com.vn | 591 URL, 1 trùng | 0 | SP 3/3 ẩn (2/2 mẫu); danh mục có FAQ hiển thị 5 câu nhưng 0 schema | Chủ + danh mục 0 block | Như trên | 404 |
| woodmaster.com.vn | 1.443 URL, 1 trùng, 17 URL đã 301 vẫn trong sitemap | 0 | Danh mục/bài khớp 7/7, 5/5, 6/6; SP 3/3 ẩn (2/2 mẫu) | Chủ 0 block | Như trên | 404 |
| irontek.com.vn | 257 URL, 1 trùng, 4 `?page=` | 0 | SP mẫu 4/4 ẩn | Parse OK, chủ/danh mục chỉ WebSite+Organization | Như trên | 404 |
| fuvico.com.vn | 113 URL (trang chủ khai 2 lần, một bản thừa `/`) | 0 | Bài mẫu không FAQ schema | NewsArticle parse OK | Như trên | 404 |

Lỗi nền chung còn nguyên so với audit 20/11 ở nhóm vệ tinh: FAQ schema không hiển thị
trên trang sản phẩm (bệnh F1), sitemap 0 lastmod + changefreq/priority đồng loạt,
HTTP không redirect sang HTTPS (daiphucvinh.com, holztek, irontek, fuvico phục vụ
song song http 200), HTTP www trả 404 (holztek, woodmaster, irontek) và www fuvico
không kết nối được tại thời điểm kiểm (chưa rõ DNS/chứng chỉ/tạm thời — `unknown`).
Chỉ .com.vn đã chữa xong ba bệnh này. Tốc độ trang chủ curl 1 mẫu: 1,17–1,75 s
(không phải Core Web Vitals; CWV toàn cụm `unknown` trong lần kiểm này).

Điểm sáng hôm nay: woodmaster danh mục/bài viết FAQ khớp hiển thị và sitemap giảm
1.529 → 1.443 URL với 17 danh mục cây cũ đã 301 về slug gốc (đang consolidate thật);
holztek danh mục đã có nội dung FAQ hiển thị (chỉ thiếu gắn schema); .com.vn giữ
chuẩn A–K đang vận hành (panel saw v2 live ĐẠT 23/12).

## 3. Đánh giá từng site theo chuẩn SEO/AEO Google hiện hành

Chuẩn đối chiếu: answer block 40–60 từ đầu H2 + đoạn trích đứng độc lập, fan-out,
FAQ hiển thị == schema, lastmod thật, E-E-A-T/dữ kiện riêng, entity nhất quán.
December 2026 core update nhấn mạnh hiểu truy vấn dài/phức tạp và cá nhân hóa —
trang thắng là trang trả lời đa điều kiện bằng dữ kiện riêng, đúng hướng A–K.

### 3.1. daiphucvinh.com.vn — soái hạm, đang đúng chuẩn nhất cụm
- Mạnh: sitemap sạch + lastmod thật, FAQ khớp, JSON-LD đúng loại, nội dung A–K,
  ảnh bàn giao thật, giữ từ khóa đầu "máy chế biến gỗ" (dao động #1/#2 với Quốc Duy,
  baseline Hà Nội 20/11; TP.HCM `unknown`).
- Yếu: lastmod chi tiết phần lớn cũ (85,8% >12 tháng tại audit 21/12, nhiều trang
  nội dung mới hơn lastmod — hàng đợi freshness đã có); /san-pham/ thiếu canonical
  ở kiểm tra trước; Merchant Center 447/447 disapproved (vấn đề mô hình báo giá,
  không phải SEO thuần).
- Vai trò giữ nguyên: hub toàn ngành + chủ nhà từ khóa đầu/cụm cốt lõi.

### 3.2. daiphucvinh.com — tài sản lớn, lãnh thổ chưa rõ nhất
- Mạnh: 1.894 URL duy nhất, từng giữ #1 "máy chế biến gỗ hà nội" và "máy ghép gỗ"
  (baseline 20/11), alt ảnh gần sạch theo audit cũ.
- Yếu: sitemap tệ nhất cụm (trùng, `?page=`, thiếu trang chủ, 0 lastmod), FAQ SP ẩn,
  HTTP song song, danh mục mẫu title/meta 15 ký tự trùng nhau, bài không Article schema.
- Chồng lấn đo hôm nay với .com.vn: 375 slug đoạn cuối trùng, 106 mã model trùng,
  cả hai trang chủ cùng nhắm "máy chế biến gỗ", cùng danh mục ghép gỗ + CNC nesting,
  laser còn 4 URL dù laser đã chốt về irontek.
- Vai trò đề xuất (giữ hướng audit 20/11, cần anh chốt chính thức): trạm tri thức &
  giải pháp CNC/AI — định nghĩa, dây chuyền, tư vấn theo tình huống xưởng, từ khóa dài;
  không tranh danh mục sản phẩm/từ khóa đầu với .com.vn.

### 3.3. holztek.com.vn — đúng ngách ván công nghiệp, kỹ thuật chưa theo kịp nội dung
- Mạnh: lãnh thổ sạch nhất nhóm gỗ (0 URL gỗ tự nhiên/tiện/hấp/sấy/ghép), dán cạnh
  130 URL, nesting 42, khoan 86; từng #4 từ khóa đầu ngành (20/11).
- Yếu: danh mục 0 JSON-LD (0/35 tại 10/12, mẫu hôm nay vẫn 0), FAQ lệch hai chiều,
  nhiều hệ URL song song (slug gốc 290 + /san-pham/*.html 228 + cây cũ 70, sản phẩm
  cây cũ canonical tự thân), trang chủ tự giới thiệu CNC 3D 5 trục/trung tâm đứng
  trước ván công nghiệp — lệch định vị ngay ở meta.
- Vai trò giữ nguyên theo D1–D4 đã duyệt 10/12: chủ nhà ván công nghiệp (cắt ván/
  panel saw, nesting, khoan 6 mặt, dán cạnh) khi cập nhật xong; hiện tại cắt ván/
  panel saw tạm ở .com.vn theo chốt 21/12 vì Holztek chưa cập nhật — giữ nguyên
  trạng thái tạm này, không chuyển vội.

### 3.4. woodmaster.com.vn — lõi gỗ tự nhiên mạnh, lấn ván công nghiệp đáng kể
- Mạnh: chà nhám 187 URL, bào 102, tiện 21, ghép/ép/hấp/sấy đủ; FAQ danh mục/bài khớp;
  đang consolidate cây URL.
- Yếu: lấn vai trò đo được — dán cạnh 60 URL, panel saw/cắt ván 32, nesting 30,
  laser 5 (trùng irontek); hai cây URL song song, sitemap còn URL đã 301 + slug lỗi
  dính chữ; FAQ SP ẩn; khuyến nghị C (phased natural-wood-first) + 4 tiền đề vẫn chờ chốt.
- Vai trò giữ nguyên: pháo đài gỗ tự nhiên đấu KINGWOODMAC; phần ván công nghiệp
  trên woodmaster cần quyết định giữ một nút đại diện hay nhường holztek (tiền đề 2
  của khuyến nghị C).

### 3.5. irontek.com.vn — ngách sạch, quy mô nhỏ, chưa khai thác hết
- Mạnh: 148/257 URL laser, cây danh mục kim loại rõ (cắt laser, chấn/dập, hàn laser,
  uốn ống, chà nhám kim loại); đối thủ gỗ không hiện diện ở laser kim loại.
- Yếu: gần như đứng yên từ 20/11 (255 → 257 URL), FAQ SP ẩn, `?page=` còn nguyên,
  title sản phẩm còn đuôi "Thiết Bị Chế Biến Gỗ", slug cắt cụt `he-thong-may-han-lase`,
  nội dung định nghĩa/giáo dục laser còn mỏng (tin tức 4 URL).
- Vai trò giữ nguyên: chủ nhà duy nhất laser/kim loại toàn cụm.

### 3.6. fuvico.com.vn — legacy nhưng đang xuất bản, chồng chủ đề site chính
- Hiện trạng: 113 URL, không catalog sản phẩm; tin tức cập nhật tới 10/2025, bài
  2025–2026 cùng chủ đề .com.vn (AI nesting, CNC 5 trục, panel saw, khoan 6 mặt);
  title trang chủ cùng tuyên bố "hàng đầu máy chế biến gỗ" với .com.vn.
- Đánh giá: đây không còn là site chết để bỏ mặc — nó đang là một kênh tin tức/
  thương hiệu thứ hai cạnh tranh chủ đề trong nhà mà chưa có vai trò được chốt.
- Vai trò đề xuất: kênh thương hiệu/tin tức tập đoàn (sự kiện, triển lãm, tuyển dụng,
  hoạt động cộng đồng) + hồ sơ năng lực; không đăng bài kỹ thuật/từ khóa sản phẩm
  trùng chủ nhà của site khác. Phương án thay thế: đóng băng có kiểm soát hoặc
  chuyển hướng chọn lọc — cần anh chốt (mục 6).

## 4. Ba rủi ro trùng lặp/cannibalization lớn nhất

1. **daiphucvinh.com ↔ daiphucvinh.com.vn** — 375 slug trùng đoạn cuối, 106 mã model
   trùng, cùng từ khóa đầu, cùng danh mục ghép gỗ/nesting. Tín hiệu chia đôi ngay
   trong nhà; "máy ghép gỗ" đã chốt về .com.vn từ 21/11 nhưng .com vẫn giữ danh mục
   và từng giữ #1 — chuyển tín hiệu phải mềm, không phá trang đang xếp hạng.
2. **woodmaster lấn ván công nghiệp + laser** — 60 dán cạnh + 32 panel saw + 30 nesting
   + 5 laser URL nằm trên site gỗ tự nhiên, trùng lãnh thổ holztek/irontek/.com.vn;
   kèm hai cây URL song song trong chính woodmaster.
3. **fuvico xuất bản cùng chủ đề site chính** — bài AI nesting/5 trục/panel saw trên
   fuvico tranh cùng truy vấn với trang chủ nhà .com.vn/holztek, trong khi fuvico
   không có catalog để chuyển đổi; cộng tuyên bố định vị trùng ở trang chủ.

Rủi ro nền đi kèm: FAQ schema ẩn trên sản phẩm 4 site vệ tinh (rủi ro chính sách
structured data + mất rich result), sitemap 0 lastmod khiến Google/AI khó nhận diện
độ tươi thật — đặc biệt bất lợi khi core update tháng 1/2027 nhấn mạnh freshness.

## 5. Bảng vai trò chuẩn hóa (đề xuất chốt thành chuẩn cụm)

| Site | Định vị một dòng | Content home (từ khóa/nhóm thuộc về) | Đối tượng | Loại nội dung chính | KHÔNG làm |
|---|---|---|---|---|---|
| daiphucvinh.com.vn | Soái hạm toàn ngành, hub chuyển đổi | "máy chế biến gỗ", "bán máy chế biến gỗ", "máy chế biến gỗ đa năng" (PASF), máy ghép gỗ, cụm CNC cốt lõi, cắt ván/panel saw (tạm, tới khi Holztek cập nhật), SEO địa phương/showroom | Xưởng gỗ mọi quy mô, khách mua máy | Danh mục A–K, top-list, bàn giao hiện trường 2.5, tin ngành | Không đầu tư nội dung laser; không tranh ngách riêng của vệ tinh khi vệ tinh đã cập nhật |
| daiphucvinh.com | Trạm tri thức & giải pháp CNC/AI | Nhóm "giải pháp/dây chuyền/tư vấn", định nghĩa công nghệ, từ khóa dài theo tình huống xưởng | Khách nghiên cứu trước khi mua, xưởng nâng cấp dây chuyền | Bài định nghĩa/giáo dục, giải pháp theo ứng dụng, so sánh công nghệ | Không tranh danh mục sản phẩm + từ khóa đầu với .com.vn; không laser |
| holztek.com.vn | Thương hiệu máy ván công nghiệp | "máy cnc gỗ", "máy gỗ công nghiệp" (PASF), panel saw/cắt ván, nesting ván, khoan 6 mặt, dán cạnh, ép phủ ván; CNC 3D 5 trục giữ danh mục thương hiệu (chốt 02/12) | Xưởng nội thất ván công nghiệp | Danh mục theo dòng chảy sản xuất ván, guide ván công nghiệp | Không guide gỗ tự nhiên/3D cong mới; không laser cắt/khắc |
| woodmaster.com.vn | Pháo đài gỗ tự nhiên | "máy chế biến gỗ tự nhiên" (PASF), xẻ/bào/ghép thanh/ép cao tần/hấp/sấy/chà nhám/tiện/sơn gỗ tự nhiên | Xưởng gỗ tự nhiên, hàng xuất khẩu | Danh mục quy trình gỗ tự nhiên, guide xưởng gỗ thịt | Không mở rộng dán cạnh/panel saw/nesting ván; không laser |
| irontek.com.vn | Chủ nhà laser & kim loại | Máy cắt laser fiber, hàn laser, cắt ống, chấn/uốn, chà nhám kim loại | Xưởng cơ khí/kim loại | Danh mục laser/kim loại, định nghĩa công nghệ laser | Không nội dung máy gỗ |
| fuvico.com.vn | Kênh thương hiệu/tin tức tập đoàn (đề xuất) | Sự kiện, triển lãm, tuyển dụng, cộng đồng, hồ sơ năng lực | Đối tác, ứng viên, báo chí, khách kiểm chứng uy tín | Tin tập đoàn, sự kiện, tuyển dụng | Không bài kỹ thuật/từ khóa sản phẩm trùng chủ nhà site khác |

Đối chiếu chốt đã có: laser → irontek (giữ), máy ghép gỗ → .com.vn (giữ, chuyển tín
hiệu mềm), cắt ván/panel saw tạm .com.vn (giữ tới khi Holztek cập nhật xong theo
D1–D4), PASF 22/11 (giữ nguyên cả 5 dòng đã gán), CNC 3D 5 trục ở holztek giữ danh
mục thương hiệu nhưng guide/head content ở .com.vn chờ Q1 (giữ). Điểm đề xuất mới:
vai trò chính thức cho daiphucvinh.com và fuvico.com.vn (hai site chưa có chốt vai
trò), và nguyên tắc bổ trợ mục 6 thành chuẩn cụm.

## 6. Nguyên tắc bổ trợ giữa các site

1. **Một cụm từ khóa — một chủ nhà** (CR-01 mở rộng toàn cụm): site khác chỉ viết góc
   khác thật (ứng dụng/tình huống khác) và link về trang chủ nhà; không nhân bản
   danh mục/sản phẩm nguyên văn. Sản phẩm xuất hiện ở hai site phải khác góc nội dung
   và khai rõ canonical/chủ nhà theo từng nhóm đã chốt.
2. **Link chéo có hướng**: vệ tinh → hub (.com.vn) cho truy vấn mua hàng/từ khóa đầu;
   hub → vệ tinh cho truy vấn ngách sâu; fuvico → site chủ nhà khi nhắc sản phẩm.
   Anchor text mô tả đúng lãnh thổ đích, không dùng anchor từ khóa đầu trỏ về vệ tinh.
3. **Chuẩn kỹ thuật một lần cho cả cụm** (template/CMS dùng chung): FAQ hiển thị ==
   schema + cổng chặn lưu khi lệch; JSON-LD xuất bằng JSON-encode; sitemap Index +
   lastmod thật, không `?page=`/URL redirect/trùng; HTTP→HTTPS và www→apex 301 mọi
   site; alt ảnh bắt buộc khi đăng.
4. **Chuẩn nội dung A–K + 2.5 áp cho mọi site khi viết mới/nâng cấp**, không chỉ
   .com.vn: answer block, fan-out, bảng fv-spec truy vết, FAQ 8 == schema, ảnh bàn
   giao thật, meta 150–160. Site vệ tinh nâng cấp theo đợt ưu tiên, không sửa hàng loạt
   trong cửa sổ đo core update.
5. **Bot AI**: hiện cả 6 site mặc định cho phép cả citation bots lẫn training bots,
   không llms.txt. Đề xuất chuẩn cụm: cho phép citation bots (OAI-SearchBot,
   Claude-SearchBot, PerplexityBot, ChatGPT-User) để được trích dẫn AEO; training bots
   (GPTBot, ClaudeBot, CCBot, Google-Extended, Bytespider) là quyết định chính sách
   của anh — ghi rõ trong robots từng site thay vì để mặc định. llms.txt chỉ làm khi
   có nội dung chọn lọc thật, không làm cho có.
6. **Đo lường**: GSC là thước chính từng site (hiện mới có .com.vn); không đo thứ hạng
   một mẫu rồi kết luận; TP.HCM vẫn `unknown`. Không làm baseline 5 domain (anh đã
   từ chối 20/11) — báo cáo này là chuẩn hóa vai trò, không phải baseline.

## 7. Lộ trình ưu tiên

**Làm ngay, không cần chốt lớn** (kỹ thuật nền, không đổi lãnh thổ):
- Sửa redirect HTTP→HTTPS + www cho .com/holztek/irontek/fuvico; kiểm tra www fuvico.
- Làm sạch sitemap vệ tinh: bỏ URL trùng/`?page=`/đã 301, bổ sung trang chủ cho .com,
  thêm lastmod thật từ UpdatedAt; bỏ changefreq/priority đồng loạt.
- Gắn FAQPage schema cho danh mục holztek đã có FAQ hiển thị; cổng FAQ==schema trong CMS.
- Sửa title lệch vai trò rẻ tiền: đuôi "Thiết Bị Chế Biến Gỗ" trên irontek, slug
  `he-thong-may-han-lase`, 2 slug dính chữ woodmaster, meta >200 ký tự mẫu irontek/fuvico.
- Khai robots bot AI theo chính sách anh chốt ở mục 8 (sau khi chốt mới áp).

**Cần Hải Triều chốt** (bảng quyết định mục 8) trước khi làm phần lãnh thổ.

**Để sau / what-to-skip**:
- Không chuyển cắt ván/panel saw sang holztek trước khi Holztek cập nhật theo D1–D4.
- Không phá trang .com đang xếp hạng "máy ghép gỗ" bằng redirect/canonical đột ngột.
- Không viết lại hàng loạt 535 path trùng cũ (số 20/11) trong một đợt; xử lý theo
  nhóm từ khóa có traffic thật từ GSC.
- Không llms.txt hình thức, không schema trang trí, không đổi lastmod khi không sửa thật.
- "Thanh lý máy chế biến gỗ cũ" vẫn treo theo quyết định thu mua máy cũ của anh.

**What-won't-copy**: tuổi domain/kho nội dung tích lũy/quan hệ link riêng của Quốc Duy;
cách nhân bản sản phẩm nhiều domain của đối thủ; số liệu thứ hạng một mẫu của bất kỳ
bên nào.

## 8. Bảng quyết định cần Hải Triều chốt

| # | Quyết định | Phương án | Khuyến nghị |
|---|---|---|---|
| 1 | Vai trò chính thức daiphucvinh.com | A. Trạm tri thức & giải pháp CNC/AI (mục 5) · B. Giữ catalog song song .com.vn · C. Thu hẹp dần về .com.vn | A |
| 2 | Vai trò fuvico.com.vn | A. Kênh thương hiệu/tin tức tập đoàn · B. Đóng băng có kiểm soát · C. Chuyển hướng chọn lọc về .com.vn | A |
| 3 | Chính sách bot AI toàn cụm | A. Cho citation, chặn training · B. Cho cả hai · C. Chặn cả hai | A (AEO cần citation; training là quyền của anh) |
| 4 | HOLZTEK Q1/Q2 còn treo từ 02/12 (chủ nhà nesting/khoan/dán cạnh/panel saw + hệ URL sản phẩm duy nhất) | Chốt theo đề xuất audit 02/12 hay điều chỉnh | Chốt để mở đường chuyển lãnh thổ ván công nghiệp |
| 5 | Woodmaster khuyến nghị C + 4 tiền đề (cây chuẩn, trục ván công nghiệp, nút xuất xứ, họ máy thiếu) | A/B/C như đề xuất 16/12 | C |
| 6 | Thứ tự chuẩn hóa kỹ thuật vệ tinh | irontek (nhỏ, dứt điểm) → holztek → woodmaster → .com, hay thứ tự khác | Theo khuyến nghị |
| 7 | GSC cho 5 site còn lại (đo lường chuẩn cụm) | Cấp quyền đọc từng site khi anh sẵn sàng | Có, theo nhịp của anh; không vội |

Các chốt cũ giữ nguyên không cần chốt lại: laser → irontek, máy ghép gỗ → .com.vn,
cắt ván tạm .com.vn, PASF, D1–D4 holztek, A–K + 2.5, chuẩn bằng chứng 20/12.

## 9. Giới hạn bằng chứng

Mẫu trang 6/site không suy ra tỉ lệ toàn site; thứ hạng/traffic/index thật của 5 site
vệ tinh `unknown` (chưa có GSC); CWV `unknown`; mức trùng nguyên văn từng cặp trang
giữa các site `unknown` (mới đo slug/model); www fuvico lỗi kết nối chưa rõ nguyên nhân.
Đọc tác động December core update từ 26/12 theo quy trình đã chốt, tách biến các trang
vừa đăng (panel saw 23/12, đợt 1, C2 nếu đăng quanh mốc này).
