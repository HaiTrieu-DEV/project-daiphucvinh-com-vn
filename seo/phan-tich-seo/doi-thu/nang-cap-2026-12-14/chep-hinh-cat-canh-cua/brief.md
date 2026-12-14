# BRIEF GÓI 5 — chep-hinh-cat-canh-cua (ưu tiên trung bình #5)

Kế hoạch gốc: `~/workspace/project-daiphucvinh-com-vn/seo/phan-tich-seo/doi-thu/bao-cao-tuan-2026-12-14.md`
Phần 3 mục 5, Hải Triều duyệt 14/12/2026. Không sửa live, không sửa plan v5/báo cáo tuần.

## Trang đích + URL live đã crawl

- Crawl live 14/12/2026 khoảng 08:52–08:58 (Asia/Bangkok): sitemap daiphucvinh.com.vn
  (1.978 URL) + 30 trang của mình (4 danh mục tubi/chép hình, 17 sản phẩm chép hình,
  9 trang cắt 4 cạnh) + 4 trang Quốc Duy đối chiếu. Tất cả HTTP 200.
  Bảng đầy đủ URL/title/meta/H1/H2/FAQ schema: `bao-cao-ra-soat.md` mục 1.
- Trang đích viết mẫu: https://daiphucvinh.com.vn/may-cnc-cat-4-canh-canh-cua-tu-dong-4-cum-cat-ht-d3100s4
  (HT-D3100S4 Holztek — sản phẩm thật, thông số lấy nguyên từ trang live).
- Độ lệch live/plan: danh mục may-phay-tuapi-chep-hinh-cnc-68 meta live 158 khớp plan v5,
  trạng thái plan ghi đã làm mới 04/12/2026; live hiện 4 H2, FAQ schema 5 câu (chuẩn danh mục 8 câu).

## Kết luận khoảng trống 2 từ khóa

1. **"chép hình trong" — CHƯA CÓ trang đích.** Sitemap mình 0 URL chep-hinh-trong/ngoai,
   30 trang liên quan 0 lần xuất hiện cụm này. Cụm Quốc Duy có 14 URL chep-hinh-trong
   (snapshot 14/12/2026), 3 trang mới 26/11/2026. Chưa xác minh được mình có máy chép hình
   trong thật (WM-500AC/WM-350T2-CNC/TDV2-1520 không tự mô tả biên dạng trong) →
   **dừng ở đề xuất + điều kiện dữ kiện, không viết bài mẫu cho từ khóa này.**
2. **"máy CNC cắt 4 cạnh cửa" — ĐÃ CÓ trang đích nhưng mỏng.** 6 trang sản phẩm cắt 4 cạnh
   cánh cửa (HT-D3100S4/S, HT-D2800S, WM-24EC ×2 URL, 1 trang không mã rõ). Trang chủ lực
   HT-D3100S4 chỉ 1 H2, FAQ 3 câu, meta 147 ký tự. Đối thủ quocduy.com.vn/may-cnc-cat-4-canh/
   (11/12/2026): 3 H2, meta 126, không FAQ schema. → Đã viết bài mẫu nâng cấp HT-D3100S4,
   không tạo bài định nghĩa tách riêng để tránh trùng ý định tìm kiếm.

## Việc đã làm

- `bao-cao-ra-soat.md`: rà soát 34 URL, đánh giá 2 từ khóa, đề xuất cụ thể, dữ kiện chờ xác nhận.
- `bai-dinh-nghia-mau.html`: nội dung nâng cấp trang HT-D3100S4 (semantic HTML trong div.dDescP,
  không inline style, bảng fv-spec, khối FAQ + SchemaLD FAQPage ở cuối file, meta đề xuất ở comment đầu file).
  Mọi thông số/model lấy từ trang sản phẩm live của mình crawl 14/12/2026
  (HT-D3100S4, HT-D3100S, HT-D2800S, WM-24EC); chỗ chưa công bố ghi rõ "chưa công bố".
- `preview.html`: bản xem trước nội bộ của bài mẫu.
- Không xuất CSV plan v5 cho danh mục -68 trong gói này: nội dung bổ sung (phân loại trong/ngoài,
  FAQ 5→8) phụ thuộc quyết định dữ kiện chép hình trong; xuất CSV 1 dòng 18 cột khi đã chốt hướng,
  tránh sửa danh mục hai lần. Lý do ghi ở `bao-cao-ra-soat.md` mục 5.2.

## Số liệu tự kiểm chứng (script, 14/12/2026)

- Bài mẫu: 1.023 từ hiển thị (trang đích live hiện ~2.211 từ tổng trang gồm menu/footer/FAQ cũ;
  khối nội dung mẫu thay phần mô tả + FAQ, không tính menu/footer).
- Khối trả lời trực tiếp đầu mỗi H2: 58 / 58 / 58 / 48 / 54 / 49 từ — đều trong chuẩn 40–60 từ.
- FAQ hiển thị 7 câu == FAQPage schema 7 câu, khớp tuyệt đối từng câu hỏi/câu trả lời (so bằng script).
  Live hiện tại: FAQ hiển thị 3 câu == schema 3 câu.
- MetaDescription: live 147 ký tự → đề xuất 156 ký tự (chuẩn 150–160), chứa đúng cụm
  "Máy CNC cắt 4 cạnh cửa".
- Inline style trong bài mẫu: 0.

## Dữ kiện còn chờ Hải Triều xác nhận

1. Mình có máy chép hình trong (biên dạng trong, phôi nhỏ) thật không? Nếu có: model + thông số
   thật/URL sản phẩm. Nếu máy hiện có (WM-500AC, WM-350T2-CNC…) làm được biên dạng trong:
   xác nhận phạm vi ứng dụng. Nếu không có: có làm nội dung giáo dục định nghĩa trong/ngoài
   trong danh mục -68 (không gắn model) hay bỏ qua từ khóa này?
2. Hai URL cùng model WM-24EC (may-cat-4-canh-canh-cua-tu-dong-11619.html và
   may-cat-4-canh-canh-cua-tu-dong.html): giữ trang nào, trang còn lại redirect/canonical?
3. HT-D2800S chưa công bố tốc độ chu trình — có số thật để bổ sung bảng so sánh không?
4. Giá HT-D3100S4 đang "Liên hệ" — giữ nguyên trong FAQ hay công bố khoảng giá?

## Checklist thao tác CMS cho Hải Triều (khi duyệt bài mẫu)

- [ ] Mở trang HT-D3100S4 trong CMS, dán khối `div.dDescP` trong `bai-dinh-nghia-mau.html`
      vào phần mô tả chi tiết (giữ khối thông số/ảnh/video CMS đang tách riêng nếu có;
      tránh trùng bảng thông số nếu template tự render).
- [ ] Thay khối FAQ hiện tại (3 câu) bằng khối FAQ 7 câu trong bài mẫu;
      thay SchemaLD FAQPage bằng script ở cuối file bài mẫu.
- [ ] Cập nhật MetaDescription thành bản 156 ký tự ở comment đầu file bài mẫu; giữ nguyên title.
- [ ] Thêm liên kết nội bộ: HT-D3100S, HT-D2800S, WM-24EC → HT-D3100S4 và ngược lại
      (bảng so sánh trong bài mẫu hiện chưa gắn link, gắn khi dán).
- [ ] Sau khi đăng: báo HAKU kiểm chứng live (FAQ hiển thị == schema, meta, H2).
- [ ] Quyết định 4 mục dữ kiện ở trên để mở đợt chép hình trong + CSV danh mục -68.
