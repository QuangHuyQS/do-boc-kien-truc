# 04 – Trình bày BOQ

## Sheet

| Sheet | Nội dung |
|---|---|
| BOQ TỔNG | Mã · STT · Nội dung · ĐV · Khối lượng · Ghi chú (mã cấu tạo) · Ghi chú nội bộ (cột ẩn được) |
| Biểu 3 | Diễn giải: Mã ID · STT · Nội dung · ĐV · SL (số tầng nhóm) · Dài · Rộng · Cao · Hệ số · KL = ROUND(PRODUCT(SL:Hệ số),3) · Ghi chú · Căn · Mã hạng mục |
| THONG_SO | Tham số dùng chung (cao ốp, cao vén, số tầng nhóm…) có nguồn – sửa ở đây Biểu 3 tự tính lại |
| Sheet chi tiết | TUONG, MAT, CUA, SAN, TRAN, LEN, CHONGTHAM… – mỗi dòng một đoạn / mặt / vùng có ID |

## Quy tắc

- Biểu 3 gập 3 mức: đầu mục (SUBTOTAL) > nhóm tầng > căn / khu > dòng chi tiết. Dài / rộng / cao là công thức link sheet chi tiết.
- BOQ TỔNG: mỗi đầu mục = SUBTOTAL các dòng con theo tầng ("Tầng … (KL tính n tầng)", chữ tím), KL dòng con INDEX / MATCH sang Biểu 3.
- Dòng tham chiếu (bả = lắp trần, sơn = bả): một dòng "= khối lượng mục X", giữ cả dòng con theo tầng.
- BOQ sạch: tên hạng mục không có `!!`, tham chiếu ô, "(anh chốt…)", diễn giải dài → chuyển sang cột Ghi chú nội bộ (`!!` tô cam).
- Số: phân nghìn `.`, thập phân `,`; hiện đúng số chữ số lẻ thực có (tối đa 3).
- Không dòng trống, không đầu mục khối lượng 0.
- Mỗi lần xuất lại: giữ bản trước trong `tmp/`, ghi nhật ký số trước / sau.
