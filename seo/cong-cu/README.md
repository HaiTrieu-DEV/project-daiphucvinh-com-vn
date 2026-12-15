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
  hiện chỉ cổng khối trả lời đầu H2 dùng mức này.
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

Lưu ý: cổng khối trả lời áp cho mọi H2, kể cả H2 tiêu đề đầu (đoạn intro sau
nó thường dài hơn 90 từ) và H2 FAQ (đoạn `fv-faq-sub` giới thiệu thường ngắn
hơn 25 từ), nên gói chuẩn hiện tại thường có WARN ở hai vị trí này. WARN
không chặn đăng; nếu muốn miễn hai vị trí đó thì cần chốt lại chuẩn rồi mới
sửa script, không tự nới cổng.

> Chốt của Hải Triều 15/12/2026: giữ nguyên cổng khối trả lời áp literal cho mọi H2, kể cả H2 tiêu đề bài và H2 "Câu hỏi thường gặp" — WARN ở hai loại H2 này là chấp nhận được, không miễn trừ.

> Bài học 15/12/2026: Hải Triều bắt lỗi 5/10 gói chà nhám thiếu CTA cuối FAQ dù script cổng báo xanh — cổng cũ không kiểm khối này. Từ đó thêm cổng "CTA cuối FAQ" mức FAIL ở trên để lỗi không lặp lại; chuẩn viết tương ứng ở mục 9 của `chuan-viet-noi-dung-danh-muc-va-bai-viet.md` (repo trung tâm).
