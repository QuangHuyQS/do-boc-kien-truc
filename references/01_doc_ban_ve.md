# 01 – Đọc bản vẽ, lớp cấu tạo, công tác đầu mục

## 1. Bộ tờ cần có (kiểm đủ trước khi đo)

| Nhóm tờ | Lấy gì | Ghi chú |
|---|---|---|
| Ghi chú chung KT (xây, trát) | Phạm vi trát (mọi mặt? kể cả BTCT?), vữa, chiều dày, trát tới đâu khi có trần | Ghi chú dự án thắng thói quen chung |
| Bảng vật liệu hoàn thiện theo phòng | Phòng → mã sàn / trần / sơn tường / len (kèm **cao len**), khu bàn giao thô | Đây là bảng tra gốc cho mọi mã |
| Bảng lớp cấu tạo sàn, trần | Từng lớp: vật liệu, dày, có bả / không bả, số lớp sơn | Tách công tác từ đây (mục 3) |
| MB tường từng tầng | Đoạn tường, hatch vật liệu, độ dày, cửa | Revit: hatch / chữ nằm trong block |
| MB hoàn thiện sàn | Vùng hatch + tag mã sàn | Tag trên layer tag, không phải chữ chú thích |
| MB trần | Vùng hatch + tag mã trần + cos trần | Có tag mà không hatch → vẫn có trần |
| MB chống thấm | Vùng theo kiểu chống thấm, vị trí vòi sen | |
| Mặt đứng + bảng vật liệu mặt đứng | Mã sơn ngoài, ốp ngoài | Lô gia thường "như ngoài nhà" – hỏi |
| Chi tiết WC, phòng rác, cột hầm, kẻ vạch | Cao ốp, cao sơn cột, kích thước vạch | |
| Thống kê cửa / vách kính | Kích thước, số lượng, tag | Cửa thang máy thường không là family – hỏi chiều cao trừ |

Thiếu tờ nào → báo người dùng, không suy.

## 2. Bản vẽ Revit xuất DWG – bẫy thường gặp

- Mỗi cấu kiện là một block lồng; hatch, chữ tường nằm trong block → phải nổ / duyệt block, không chỉ đọc modelspace.
- Tên block / layer `FP_n` đổi theo từng file xuất → không dùng làm khóa cố định.
- Tờ cùng bộ có thể lệch gốc tọa độ → căn lại theo lưới trục trước khi ghép KT với KC.
- Một vùng hatch có thể chứa nhiều tag (nhiều mã) → chia theo phòng, không lấy mã đa số.
- Tag đặt trong ô nhỏ nhưng mũi chỉ dẫn trỏ chỗ khác → lấy điểm cuối chỉ dẫn.
- Độ dày vẽ ≠ độ dày danh định (vẽ 210 / 110, chú thích 180 / 100) → khối lượng theo danh định.

## 3. Tách lớp cấu tạo thành công tác đầu mục

Một mã hoàn thiện ≠ một dòng BOQ. Tách theo công tác có định mức riêng, cùng diện tích:

| Mã / cấu tạo | Dòng BOQ |
|---|---|
| Trần thạch cao khung chìm, bả matit, sơn 1 lót 2 màu | (1) Lắp dựng trần thạch cao (khung + tấm) · (2) Bả trần · (3) Sơn trần |
| Trần thạch cao chống ẩm, sơn (cấu tạo không ghi bả) | (1) Lắp dựng · (2) Bả `!!` hỏi giữ / bỏ · (3) Sơn |
| Trần BTCT không bả, sơn | Sơn trần không bả |
| Trần BTCT bả, sơn ngoại thất (lô gia) | Bả trần · Sơn ngoại thất (đừng áp mã sơn trong nhà) |
| Tường trong nhà: trát + bả + sơn | Trát · Bả tường · Sơn trên bả |
| Tường kỹ thuật / hầm: sơn không bả | Trát · Sơn không bả |
| Tường vây hầm: chống thấm + vữa bảo vệ + sơn | Vữa bảo vệ (dòng riêng) · Sơn không bả |
| Ngoài nhà / lô gia | Trát · Bả ngoài · Sơn ngoại thất |
| Ốp WC / phòng rác | Ốp (cao theo chi tiết) · Trát chỉ phần trên ốp |
| Len chân tường | Len theo mã, **m² = dài × cao len của mã** |
| Sàn gạch / gỗ / epoxy / hardener | 1 dòng / mã sàn; nẹp (md) nếu cấu tạo có |
| Chống thấm sàn kiểu n | Sàn · Vén tường · Vén vòi sen |

Người dùng có thể muốn gộp một số dòng; hỏi một lần, ghi lại quyết định.

## 4. Đếm mã đúng

- Đếm theo tag trên layer tag (vd `*-TAG`, Floor Tags), không đếm chữ trong bảng chú thích: chú thích ghi cả mã không dùng → mã không có tag = không có khối lượng.
- Mã có trong bảng vật liệu nhưng không tag ở đâu → hỏi, không tự gán.

## 5. Câu hỏi chốt trước khi chạy (kèm ảnh cắt bản vẽ)

- Chiều cao ốp WC / phòng rác, cao vén chống thấm, bán kính vùng vòi sen.
- Khu bàn giao thô (thường căn duplex, nhà trẻ): làm gì, bỏ gì.
- Hạng mục người dùng đã bóc tay (thang bộ, bể, cửa…) → bên nào giữ khi trùng.
- Vùng ngoài trời không tag: bóc hay không.
- Mã hoàn thiện lô gia để trống trên bảng.
