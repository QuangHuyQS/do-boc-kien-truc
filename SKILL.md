---
name: do-boc-kien-truc
description: Đo bóc khối lượng phần kiến trúc / hoàn thiện từ bộ bản vẽ KT (DWG, thường xuất từ Revit) ra BOQ Excel – tường xây, trát, ốp, bả, sơn, len chân tường, hoàn thiện sàn, trần thạch cao, chống thấm, sơn hầm / kẻ vạch, cửa, vách kính, lan can – rồi tự rà soát và đối chiếu dự toán. Dùng skill này mỗi khi người dùng nói "đo bóc kiến trúc", "bóc khối lượng hoàn thiện", "bóc tường trát sơn bả", "bóc sàn trần", "trần thạch cao đã có bả sơn chưa", "check BOQ kiến trúc", "so BOQ với dự toán kiến trúc", "đọc bảng vật liệu hoàn thiện / lớp cấu tạo", hoặc đưa bản vẽ KT và hỏi khối lượng – kể cả khi không nói chữ "skill" hay "kiến trúc".
---

# Đo bóc kiến trúc

Skill này gom cách làm đã kiểm chứng trên dự án nhà cao tầng (2 hầm + khối đế + tháp căn hộ, bản vẽ KT xuất từ Revit) thành quy trình 3 phần:

1. **Đọc bản vẽ** – hiểu lớp cấu tạo, lập danh mục công tác đầu mục *trước khi đo*.
2. **Đo bóc** – từng khu vực / vị trí theo luật đã chốt, có diễn giải truy được tới bản vẽ.
3. **Tự kiểm** – rà soát trước khi báo số, đối chiếu dự toán.

Người dùng là kỹ sư QS Việt Nam. Trả lời tiếng Việt có dấu, ngắn, số liệu chạy thật.

## Nguyên tắc nền (vì sao làm vậy)

- **Không tự điền số.** Thiếu cao độ, chiều cao ốp, chiều cao len, mã vật liệu… thì đọc trên bản vẽ (bảng vật liệu, chi tiết, mặt cắt). Không thấy thì báo và ghi `!!`, không lấy "mặc định thường gặp". Một con số đoán sai nhân qua 20 tầng thành sai hàng nghìn m².
- **Bản vẽ trước, số sau.** Trước khi báo "thiếu / sai" phải soi ít nhất một ca thật bằng ảnh cắt từ bản vẽ; số đo thô không đủ.
- **Kết quả cũ chỉ để đối chiếu**, không phải đáp án.
- **Luật chung, không gắn tên dự án.** Khi người dùng chốt một quy ước, ghi lại thành luật (ngày, nguyên văn, hệ quả) để áp cho dự án sau.
- **Không đụng file gốc.** Làm trên bản chép; file Excel / DWG người dùng đang mở thì ghi ra bản tạm, chờ họ đóng rồi mới chép đè (giữ bản trước trong `tmp/`).

## Phần 1 – Đọc bản vẽ, lớp cấu tạo, công tác đầu mục

Đọc `references/01_doc_ban_ve.md` trước khi đo. Tóm tắt:

1. **Lập danh mục tờ**: ghi chú chung (trát, xây), bảng vật liệu hoàn thiện theo phòng (sàn / trần / tường / len), bảng lớp cấu tạo sàn và trần, MB tường, MB hoàn thiện sàn, MB trần, MB chống thấm, mặt đứng + bảng vật liệu mặt đứng, chi tiết WC / phòng rác / cột hầm / kẻ vạch, thống kê cửa – vách kính.
2. **Đọc bảng vật liệu theo phòng** thành bảng tra: phòng → mã sàn, mã trần, mã sơn tường, mã len (kèm chiều cao), ghi chú đặc biệt (bàn giao thô, không bả…).
3. **Tách lớp cấu tạo thành công tác**: một mã hoàn thiện thường gồm nhiều công tác định mức khác nhau. Ví dụ trần thạch cao = lắp dựng trần (khung + tấm) + bả + sơn – ba dòng BOQ, cùng diện tích. Xem bảng tách ở reference.
4. **Đếm mã theo tag thật**, không theo bảng chú thích: chú thích liệt kê cả mã không dùng.
5. **Chốt câu hỏi trước khi chạy**: chiều cao ốp, cao vén chống thấm, khu bàn giao thô, hạng mục người dùng bóc tay riêng (thang bộ, bể…) để tránh trùng. Hỏi kèm ảnh cắt từ bản vẽ.

## Phần 2 – Đo bóc theo khu vực, vị trí

Đọc `references/02_do_boc.md` cho luật chi tiết từng loại. Khung chung:

- **Đơn vị nhóm tầng**: đo từng tầng khác nhau; tầng điển hình đo 1 lần × số tầng (SL ghi rõ "KL tính n tầng").
- **Tường xây (m³)** = dài (gồm đoạn qua ô cửa) × dày danh định × cao (HT − dầm / sàn trên) − ô cửa; tách theo vật liệu + độ dày theo hatch.
- **Trát (m²)** mọi mặt theo ghi chú chung; có trần thạch cao thì tới cos trần + 0,1 m; đã ốp thì chỉ trát phần trên ốp; má cửa chỉ trát.
- **Bả / sơn tường** theo mã sơn của phòng, tới cos trần, trừ ô cửa; ngoài nhà và lô gia theo bảng mặt đứng.
- **Sàn, trần** = diện tích vùng hatch theo tag; vùng ngoài trời không tag không bóc; dải lẹm < 30 mm hoặc mảnh < 1 m² gộp vào vùng kề.
- **Len chân tường (m²)** = (chu vi phòng − rộng cửa đi − cạnh hở lô gia) × **cao len theo mã trên bảng vật liệu** (vd SK cao 100 → 0,1 m; SK cao 200 → 0,2 m). Không mặc định một chiều cao chung.
- **Chống thấm** = sàn theo vùng hatch tờ chống thấm + vén tường (chu vi − cửa) × cao vén; khu vòi sen vén cao hơn.
- **Hầm**: sơn cột (theo chi tiết, × chu vi), kẻ vạch ô đỗ (vạch chung 2 ô tính 1 lần), sơn chân tường phản quang.
- **Hạng mục phụ bóc tay** (cửa, vách kính, lan can, bể, thang bộ): đưa vào BOQ giữ nguyên số nguồn; phần tự động trùng thì bỏ bên tự động.

Trình bày kết quả theo `references/04_trinh_bay_boq.md` (Biểu 3 diễn giải + BOQ TỔNG chia dòng theo tầng).

## Phần 3 – Tự kiểm, rà soát

Đọc `references/03_tu_kiem.md`. Tối thiểu trước khi báo số:

1. **Tính lại công thức** (file openpyxl không có giá trị cache): `py -I scripts/tinh_lai.py <file.xlsx>` (LibreOffice headless) rồi mới đọc số.
2. **So trước / sau mỗi lần sửa**: `py -I scripts/so_sanh_boq.py <cu.xlsx> <moi.xlsx>` – chỉ những dòng định sửa được đổi.
3. **Đủ đầu mục theo lớp cấu tạo**: mỗi lớp trong bảng cấu tạo phải có dòng BOQ (hoặc ghi rõ đang gộp).
4. **Vùng chưa mã / tag không hatch / hatch không tag**: liệt kê, soi ảnh, hỏi.
5. **Tầng điển hình so tầng lệch**: tầng lệch > 10% so điển hình phải có lý do trên bản vẽ.
6. **Trùng**: ốp ↔ trát, bóc tự động ↔ hạng mục phụ bóc tay, mặt bù ↔ mặt có sẵn.
7. **Đối chiếu dự toán**: `py -I scripts/doi_chieu_du_toan.py <du_toan.xls> <boq.xlsx>` – đầu mục dự toán có mà BOQ không có, lệch khối lượng, lệch đơn vị (vd len md ↔ m²).

## Cách báo kết quả

- Bảng ngắn: mã, nội dung, khối lượng, trạng thái. Chỗ chưa chắc ghi `!!` và nêu câu hỏi cần chốt.
- Nói rõ đã soát bằng gì (tính lại, so bản trước, soi ảnh) và chưa soát gì.
- Kết thúc bằng đúng một câu hỏi khi cần người dùng quyết.
