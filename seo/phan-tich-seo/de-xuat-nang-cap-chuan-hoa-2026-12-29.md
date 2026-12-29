# Đề xuất nâng cấp/chuẩn hóa kết hợp tồn đọng + audit đối thủ — 29/12/2026

Căn cứ: thống kê tồn đọng 29/12, audit đối thủ tuần 28/12 (3 đề xuất ưu tiên cao đã thực hiện, đăng, nghiệm thu khép 28/12; 3 đề xuất trung bình chưa làm), GSC 26/12 (CTR giảm khi vị trí cải thiện, AI tạo sinh khoảng 1/5 click tháng 12, CNC nesting CTR AI 0,60%, ép cong 0,92%), chuẩn cấu trúc A–K. Chỉ đề xuất, chưa triển khai. Không gồm việc anh đã để sau/parked.

Mẫu chung cần xử lý: trang sản phẩm mình khoảng 2.200 từ, 1–2 H2, có FAQ schema; trang mới Quốc Duy 3.700–4.600 từ, 6–8 H2, không FAQ schema. Chiến lược: giữ lợi thế FAQ schema, nâng độ sâu/H2 đúng trang bị chạm, không sao chép mẫu 4.000 từ cho mọi sản phẩm.

## Đợt A — Chuẩn hóa hàng loạt công sức thấp (đề xuất làm trước)

| Hạng mục | Tồn đọng + tín hiệu | Hành động | Chuẩn | Công sức | Chủ việc / anh chốt |
|---|---|---|---|---|---|
| A1. Khối B+D cho 11 gói nâng cấp nhẹ (chà nhám 02/04/08/09, bào 4 mặt, ép nóng/nguội, khoan bàn ghế, khoan liên kết, tiện CNC, dán cạnh rút trần) | Tồn lớn nhất; audit cho thấy đối thủ thắng độ sâu/H2, mình thiếu khối không-phù-hợp và nguồn dữ kiện ở 31/33 và 20/33 gói cũ | Áp mẫu B (best-for/không phù hợp/đánh đổi + bảng chọn nhanh) và D (nguồn dữ kiện, ngày cập nhật) vào 11 gói, chạy cổng, zip theo phiên | A–K, FAQ == schema, meta 150–160 | Thấp mỗi gói, làm theo phiên | Anh duyệt đợt/phiên, HAKU làm |
| A2. Nghiệm thu sâu ô cắt ván v2 + AI Nesting live | Đã live chưa nghiệm thu từng mục; AI Nesting CTR AI 0,60% | Kiểm meta/FAQ/schema/lưới/ảnh, ghi điểm lệch, đề xuất khối định nghĩa A bổ sung nếu thiếu | Cổng A–K | Thấp | HAKU tự làm khi anh đồng ý |
| A3. Sửa meta/title trang tự yếu theo mẫu audit | Meta 56/91 đã sửa 28/12; còn cao khung meta 14 model, trang sản phẩm meta placeholder | Quét meta ngoài 150–160 + placeholder trong phạm vi trang bị chạm, sửa theo lô nhỏ | Meta 150–160, title có mã máy khi là trang model | Thấp | Anh duyệt lô, sửa CMS |

## Đợt B — Cụm bị đối thủ chạm trực tiếp (đề xuất trung bình audit 28/12)

| Hạng mục | Tín hiệu đối thủ/GSC | Hành động | Chuẩn | Công sức | Anh chốt |
|---|---|---|---|---|---|
| B1. Ép hút chân không HT-V3600P (1 H2, meta 141) | Quốc Duy trang không khung 4.635 từ, 7 H2 | H2 phân biệt có khung/không khung bằng dữ kiện máy thật, meta 150–160, giữ FAQ schema | A/B/C/D, không khẳng định tính năng máy không có | Trung bình | Duyệt gói |
| B2. Cụm pallet (trang dây chuyền 1 H2, 10 URL pallet) | SEMAC dựng 2 trang công đoạn trong 1 tuần | H2 theo công đoạn cắt/phay ngàm/đóng đinh, internal link thành cụm, không tạo trang trùng | B/C, keyword master trước khi tạo trang định nghĩa | Trung bình | Duyệt phạm vi cụm |
| B3. Dán cạnh nhôm tổ ong | Quốc Duy trang riêng 3.911 từ; mình có dán cạnh nhôm PUR, danh mục dán cạnh GSC vị trí 5,39 CTR 1,13% | Ưu tiên khối H2 nhôm tổ ong trong trang hiện có; trang riêng chỉ khi chốt nhà nội dung | Content-home, A/B | Thấp–trung bình | Chốt nhà nội dung |

## Đợt C — GEO/CTR và từ khóa đầu (dữ kiện GSC 26/12)

| Hạng mục | Tín hiệu | Hành động | Anh chốt |
|---|---|---|---|
| C1. Khối định nghĩa A cho nesting, ép cong | CTR AI 0,60% và 0,92%, thấp nhất nhóm trích dẫn | Định nghĩa 40–60 từ + đoạn trích đứng độc lập đầu trang/H2, giữ đoạn đang thắng AI ở trang chủ/dán cạnh/tiện CNC/panel saw | Duyệt gói |
| C2. Trang showroom Đồng Nai + LocalBusiness + khối địa phương /san-pham/ | Đồng Nai vị trí 23–24, NAP lệch 4 phiên bản, chưa LocalBusiness | Sau chốt URL nhà + NAP duy nhất: trang showroom nội dung thật, schema, internal link | Chốt URL nhà + NAP |
| C3. Đọc sạch core update đầu tháng 1 | Lần 1 tạm thời, chưa kết luận | Anh xuất GSC nền 25/11–01/12 theo trang+truy vấn, HAKU phân tích tách nhiễu | Xuất đúng hẹn |

## Đợt D — Viết lại chuyên sâu và đóng gói còn thiếu

- Đóng gói CSV chép hình + CNC 5 trục, viết lại văn phong khoan CNC 6 mặt (điểm dấu hiệu AI 25,1) — chờ dữ kiện anh xác nhận.
- Viết lại A–K: bào 2 mặt, máy chế biến gỗ CNC, cưa rong, chà nhám 03/05 — anh duyệt thứ tự, làm từng gói pilot.
- HT-Master v4 đăng bản .com.vn sau chốt năm/thông số A5/ảnh bìa; bản holztek chờ DNS khôi phục theo quyết định của anh.
- Kỹ thuật chuẩn: siết cổng C/G, pilot thẻ E, kiểm CMS D/J — đợt riêng khi anh duyệt.

## What to skip

- Đua số trang phụ trợ/đóng gói theo Quốc Duy khi chưa có dữ kiện mình bán; sao chép mẫu 4.000 từ/8 H2 cho mọi sản phẩm; phản ứng loạt meta yếu của Long Phát; tạo trang nhôm tổ ong riêng trước chốt nhà nội dung; sửa nội dung ồ ạt vì dao động từ khóa đầu khi chưa chốt URL nhà/NAP.

## Lựa chọn anh duyệt

1. Duyệt Đợt A trước (A1 theo phiên + A2 + A3 theo lô).
2. Duyệt Đợt A + B1/B2, B3 chờ chốt nhà nội dung.
3. Ưu tiên Đợt C trước (chốt URL nhà/NAP rồi làm C1/C2).
