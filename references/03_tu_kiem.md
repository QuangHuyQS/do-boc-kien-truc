# 03 – Tự kiểm, rà soát

Mục tiêu: không báo con số nào chưa qua ít nhất một lần kiểm. Ghi rõ trong câu trả lời đã kiểm bằng gì.

## 1. Đọc số đúng cách

- File sinh bằng openpyxl chỉ có công thức, không có giá trị → đọc `data_only` ra rỗng. Tính lại trước: `py -I scripts/tinh_lai.py <file.xlsx>` (LibreOffice headless, ra bản tính lại trong thư mục tạm) rồi đọc.
- Python in tiếng Việt: chạy `py -I` thì biến môi trường bị bỏ qua → trong script dùng `sys.stdout.reconfigure(encoding='utf-8')`.

## 2. So trước / sau mỗi lần sửa

`py -I scripts/so_sanh_boq.py <cu.xlsx> <moi.xlsx>`: liệt kê đầu mục THÊM / MẤT / ĐỔI khối lượng. Chỉ những dòng định sửa được đổi; dòng khác đổi → dừng, tìm nguyên nhân.

## 3. Đủ đầu mục

- Mỗi lớp trong bảng cấu tạo (bả, sơn, khung, tấm, chống thấm…) có dòng BOQ, hoặc ghi rõ đang gộp vào dòng nào.
- Mỗi mã có tag trên MB có đầu mục; mã chỉ có trong chú thích → không cần.
- Đối chiếu bảng vật liệu theo phòng: mỗi loại phòng đều có sàn, trần, tường, len (hoặc lý do không có).

## 4. Vùng / mặt bất thường (liệt kê + ảnh + hỏi)

- Vùng sàn / trần chưa mã, tag không hatch, hatch không tag, vùng 2 mã.
- Mặt trát không có mã sơn (thường là bàn giao thô – xác nhận).
- Ô cửa không cao độ (vách kính h = 0) → chưa trừ.
- Rộng lỗ > dài mặt.

## 5. So tầng

- Diện tích / khối lượng từng mã theo tầng; tầng lệch > 10% so tầng điển hình phải giải thích được trên bản vẽ (thêm căn, shop, sảnh, lô gia…). Không giải thích được → soi ảnh.

## 6. Trùng

- Ốp ↔ trát (WC dưới cao ốp), lát ↔ láng.
- Mặt bù ↔ mặt engine (kiểm mọi cạnh của polyline).
- Tự động ↔ hạng mục phụ bóc tay (đáy / nắp bể, phòng thang, bậc thang).
- Vạch kẻ chung 2 ô.

## 7. Đối chiếu dự toán

`py -I scripts/doi_chieu_du_toan.py <du_toan.xls|xlsx> <boq.xlsx>` (sheet "Giá tổng hợp" G8 hoặc chỉ định `--sheet`):
- Công tác dự toán không khớp BOQ theo tên + khối lượng → xem dự toán có mà BOQ thiếu, hay dự toán tách / gộp khác BOQ, hay dự toán lấy bản BOQ cũ.
- Đơn vị lệch cùng khối lượng (vd len md trong BOQ, mã định mức m² trong dự toán) → sai gấp nhiều lần; đổi BOQ về đơn vị định mức (len m² = md × cao theo mã).
- Dòng BOQ không có trong dự toán.

## 8. Soi ảnh ca thật

Trước khi báo một kiểu lỗi: cắt ảnh vùng đó trên bản vẽ gốc (MCP AutoCAD trên bản chép, hoặc render DXF) đè kết quả đo bóc; ít nhất 1 ca / kiểu lỗi.

## 9. Ghi lại

- Quy ước người dùng chốt → sổ quyết định (ngày, nguyên văn, hệ quả).
- Lỗi tool / bài học → sổ bài học.
- Nhật ký dự án: sửa gì, số trước / sau, file bản trước để ở đâu.
