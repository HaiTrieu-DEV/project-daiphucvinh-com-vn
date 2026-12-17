# Công cụ SEO — cổng kiểm tra gói danh mục

`kiem-tra-goi-danh-muc.py` kiểm tra gói danh mục (CSV 1 dòng dữ liệu, 18 cột
đúng format plan v5, UTF-8 không BOM) trước khi đăng CMS. Chỉ dùng thư viện
chuẩn Python 3, không cần cài thêm gì.

## Cách chạy

```bash
# Một gói
python3 kiem-tra-goi-danh-muc.py duong-dan/goi-danh-muc.csv

# Nhiều gói
python3 kiem-tra-goi-danh-muc.py goi-1.csv goi-2.csv

# Cả thư mục: tự tìm đệ quy CSV gói danh mục (header 18 cột có
# ContentNew/SchemaNew, đúng 1 dòng dữ liệu); CSV khác (danh sách chuyển,
# CSV kế hoạch nhiều dòng cùng format plan v5) được liệt kê "BỎ QUA" kèm
# lý do. File chỉ định trực tiếp thì luôn bị kiểm chặt, kể cả khi nhiều dòng.
python3 kiem-tra-goi-danh-muc.py ~/workspace/your_files/chuan-hoa-cha-nham-2026-12-14/
```

## Tham số

| Tham số | Mặc định | Ý nghĩa |
|---|---|---|
| `--tu-khoa-nganh` | `chế biến gỗ` | Cụm từ khóa ngành đếm trong văn bản hiển thị của `ContentNew` (bỏ thẻ HTML, không phân biệt hoa thường) |
| `--nguong-toi-thieu` | `4` | Số lần xuất hiện tối thiểu của cụm trên; dưới ngưỡng là FAIL |
| `--nguong-diem-ai` | `10` | Ngưỡng điểm cổng "Dấu hiệu văn phong AI" để WARN; cổng này không bao giờ FAIL |

Ví dụ đổi ngành/ngưỡng:

```bash
python3 kiem-tra-goi-danh-muc.py --tu-khoa-nganh "gia công kim loại" --nguong-toi-thieu 3 goi.csv
```

## Các cổng kiểm và mức PASS / WARN / FAIL

Mỗi cổng in một dòng `[PASS|WARN|FAIL] Tên cổng: chi tiết`, cuối mỗi gói có
dòng tổng kết, cuối báo cáo có tổng kết toàn bộ. Mã thoát: `0` nếu không có
FAIL nào, `1` nếu có FAIL, `2` nếu lỗi tham số/đường dẫn hoặc không tìm thấy
gói nào.

- **PASS** — đạt chuẩn.
- **WARN** — cảnh báo, không chặn đăng (mã thoát vẫn 0), nhưng phải đọc:
  cổng khối trả lời đầu H2 và cổng dấu hiệu văn phong AI dùng mức này.
- **FAIL** — vi phạm chuẩn hiện hành, phải sửa trước khi đăng.

| Cổng | Chuẩn | Mức khi vi phạm |
|---|---|---|
| Định dạng file | UTF-8 không BOM, đúng 18 cột, đúng 1 dòng dữ liệu, đủ cột `MetaDescription`/`ContentNew`/`SchemaNew` | FAIL |
| FAQ hiển thị == SchemaNew | Số `fv-faq-item` trong `ContentNew` bằng số `Question` trong JSON FAQPage ở `SchemaNew` và câu hỏi khớp từng câu (bỏ thẻ HTML, chuẩn hóa khoảng trắng). Nếu không trích được câu hỏi hiển thị thì chỉ so số lượng và báo cáo ghi rõ mức kiểm đó | FAIL |
| CTA cuối FAQ | Có thẻ `div.fv-faq-cta` thật nằm sau `fv-faq-item` cuối trong `ContentNew` (theo thứ tự DOM; CTA giữa bài không tính, CSS `.fv-faq-cta` trong `<style>` không tính) và trong khối đó có link Fancybox hotline nguyên mẫu: thuộc tính `data-fancybox`, `data-modal="true"`, `data-src="#trueModal"`, `href="javascript:;"`, `rel` chứa `nofollow`. Thiếu khối, sai vị trí hoặc link thiếu/sai thuộc tính đều FAIL kèm chi tiết | FAIL |
| MetaDescription | 150–160 ký tự | FAIL |
| TOC anchor | Mọi `href="#x"` có `id="x"` trên H2, id H2 không trùng. H2 tiêu đề đầu không mang id là đúng chuẩn, không báo lỗi | FAIL |
| Inline style | `style=` xuất hiện 0 lần trong `ContentNew` | FAIL |
| Từ khóa ngành | Cụm `--tu-khoa-nganh` xuất hiện ít nhất `--nguong-toi-thieu` lần trong văn bản hiển thị `ContentNew` | FAIL |
| Khối trả lời đầu H2 | Đoạn văn đầu tiên sau mỗi H2 (bỏ qua khối TOC `fv-toc`/bảng nếu đứng trước) dài 25–90 từ; H2 bị cảnh báo được liệt kê kèm số từ | WARN |
| Token showroom | `[HE_THONG_SHOWROOM]` xuất hiện đúng 1 lần trong `ContentNew` (gói không theo chuẩn token này vẫn tính FAIL theo chuẩn hiện hành) | FAIL |
| Dấu hiệu văn phong AI | Đếm trên văn bản hiển thị `ContentNew`: từ/cụm sáo tiếng Việt (danh sách ở mục 8A chuẩn viết repo trung tâm; "hành trình" trần là thuật ngữ kỹ thuật nên không tính), mẫu đối lập phủ định "không chỉ…mà còn"/"không phải…mà là", gán nguồn mơ hồ ("chuyên gia cho rằng", "báo cáo ngành"…), quan hệ mơ hồ ("có liên quan đến", "gắn liền với"), mật độ in đậm `<strong>`/`<b>` trên 1.000 từ, số dấu gạch dài —, placeholder `[…]` còn sót (token CMS dạng `[CHU_HOA_GACH_DUOI]` không tính), dấu vết chatbot/miễn trừ nguồn ("hy vọng bài viết", `utm_source=chatgpt`…). Điểm tổng = từ sáo/1.000 từ×2 + đối lập×2 + gán nguồn×2 + quan hệ×1 + phần in đậm vượt 10/1.000 từ + phần gạch dài vượt 4 lần×0,5 + placeholder×5 + dấu vết chatbot×5. Báo cáo liệt kê từng chỉ số và cụm nào xuất hiện mấy lần | WARN khi điểm ≥ `--nguong-diem-ai` (mặc định 10); không bao giờ FAIL — theo nguyên tắc của Wikipedia:Signs of AI writing, danh sách mô tả chứ không phải quy tắc, một dấu hiệu đơn lẻ không kết luận |

Lưu ý: cổng khối trả lời áp cho mọi H2, kể cả H2 tiêu đề đầu (đoạn intro sau
nó thường dài hơn 90 từ) và H2 FAQ (đoạn `fv-faq-sub` giới thiệu thường ngắn
hơn 25 từ), nên gói chuẩn hiện tại thường có WARN ở hai vị trí này. WARN
không chặn đăng; nếu muốn miễn hai vị trí đó thì cần chốt lại chuẩn rồi mới
sửa script, không tự nới cổng.

> Chốt của Hải Triều 15/12/2026: giữ nguyên cổng khối trả lời áp literal cho mọi H2, kể cả H2 tiêu đề bài và H2 "Câu hỏi thường gặp" — WARN ở hai loại H2 này là chấp nhận được, không miễn trừ.

> Bài học 15/12/2026: Hải Triều bắt lỗi 5/10 gói chà nhám thiếu CTA cuối FAQ dù script cổng báo xanh — cổng cũ không kiểm khối này. Từ đó thêm cổng "CTA cuối FAQ" mức FAIL ở trên để lỗi không lặp lại; chuẩn viết tương ứng ở mục 9 của `chuan-viet-noi-dung-danh-muc-va-bai-viet.md` (repo trung tâm).

> Chốt 15/12/2026: thêm cổng "Dấu hiệu văn phong AI" mức WARN theo Wikipedia:Signs of AI writing (chuẩn viết mục 8A + checklist dòng 19). Baseline đo cùng ngày trên 18 gói chờ đăng (10 chà nhám + 8 dòng bổ sung từ khóa ngành): từ sáo gần như bằng 0, đối lập phủ định/gán nguồn mơ hồ/quan hệ mơ hồ đều 0; điểm chủ yếu đến từ mật độ gạch dài và in đậm; 3/18 gói vượt ngưỡng 10. WARN không chặn đăng — đọc các vị trí được liệt kê và sửa chỗ thật sự sáo, không thay từ máy móc để qua cổng.

## Lưu ý crawl trang sản phẩm daiphucvinh.com.vn (bài học 17/12/2026)

Đợt kiểm kê cảo/ghép khung cao tần 17/12/2026 ghi "thiếu toàn bộ bảng thông
số" cho máy chữ A (WM-1325HF) và FC-1325AH, thiếu hãng/model/giá cho
WM-2000HF và WM-120CHF — trong khi trang chi tiết có đủ. Nguyên nhân đã tái
hiện: bản trích text (browser.open/readability) **bỏ hẳn hai pane tab**
`#tabs-desc1` (khối `.product-info` hãng/model/giá + "Đặc điểm nổi bật") và
`#tabs-tskt` (bảng "Thông số kỹ thuật"), chỉ giữ H1, ảnh và FAQ. Kiểm chứng:
browser.open trang FC-1325AH ngày 17/12/2026 trả 126 dòng không có một dòng
thông số nào, trong khi HTML gốc (curl) có bảng 8 dòng đầy đủ.

Dấu hiệu nhận biết cấu trúc này trong HTML gốc:

- Nav tab `li.tab-link` với `data-toggle="tab"`: "Thông tin nổi bật" trỏ
  `#sync1` (thật ra là carousel ảnh `div.owl-carousel#sync1`, không phải pane
  đặc điểm), "Chi tiết sản phẩm" trỏ `#tabs-desc1`, "Thông số kỹ thuật" trỏ
  `#tabs-tskt`, kèm `#tabs-pic`/`#tabs-video` khi có ảnh/video.
- Các pane là `div.dDescP.clearfix` đứng nối tiếp sau gallery, **không có**
  class `tab-pane`/`active`/`fade` và không ẩn bằng inline style — toàn bộ
  render phía server, JS chỉ chuyển tab khi xem. Không cần render JS để lấy
  dữ liệu; chỉ cần đọc HTML gốc.
- `#tabs-desc1` chứa `ul.product-info` (Thương hiệu/Mã sản phẩm/Tình
  trạng/Bảo hành/Giá bán), sau đó là mục "* Đặc điểm nổi bật" nếu model có
  (chỉ 3/12 model khung cao tần có), rồi tiêu đề "Thông số kỹ thuật".
- `#tabs-tskt` chứa `table.table.table-bordered.table-striped` 2 cột
  (nhãn bắt đầu bằng "- "), kết thúc bằng dòng miễn trừ "* CÁC THÔNG SỐ KỸ
  THUẬT CÓ THỂ ĐƯỢC ĐIỀU CHỈNH...". Nhãn trong bảng thường mã hóa HTML entity
  (`&agrave;`...) nên tìm kiếm chuỗi thô trên HTML sẽ trượt — phải unescape
  trước khi grep.

Cách trích đúng:

1. Tải HTML gốc bằng curl/requests, không dựa vào bản trích text của
   browser.open cho thông số sản phẩm.
2. Cắt đoạn từ `id="tabs-desc1"` đến `id="tabs-tskt"` lấy `.product-info` +
   đặc điểm nổi bật; cắt từ `id="tabs-tskt"` đến `id="tabs-pic"` lấy bảng
   thông số; unescape entity rồi mới đọc/grep.
3. Kiểm chứng chéo: số dòng bảng > 0 và có đủ hãng/model/giá; nếu bản trích
   text nói "không có thông số" mà HTML gốc có `#tabs-tskt` thì kết luận
   thiếu là sai — ghi rõ nguồn trích (HTML gốc vs bản trích text) trong kiểm
   kê. FAQ trên trang SP không phải nguồn thông số chuẩn (có FAQ sai bản
   chất/mâu thuẫn bảng); bảng thông số + đặc điểm nổi bật mới là chuẩn.

## Quy ước sitemap daiphucvinh.com.vn (Hải Triều cập nhật 17/12/2026)
- URL có `changefreq` + `priority` = **danh mục** (gồm trang chủ + danh mục gốc + `/san-pham/<slug>/`).
- URL có `lastmod` = **chi tiết sản phẩm và tin tức**.
- Kiểm chứng 17/12/2026: 1.983 URL — 132 danh mục (113 `/san-pham/` + 19 gốc), 1.851 chi tiết/tin, không URL nào có cả hai nhóm thẻ. Dùng quy ước này để phân loại URL khi crawl/kiểm kê thay vì suy từ slug.
