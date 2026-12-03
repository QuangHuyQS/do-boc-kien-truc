# 02 – Đo bóc theo khu vực, vị trí

Mỗi dòng chi tiết phải truy được: tầng → căn / khu → phòng / đoạn / mặt / vùng (ID), kèm dài, rộng, cao, hệ số. Mọi số lấy từ bản vẽ hoặc bảng thông số có ghi nguồn; số tạm thì `!!`.

## 1. Nhóm tầng

- Tầng khác nhau đo riêng; tầng điển hình đo 1 tầng đại diện, SL = số tầng ("Tầng 5,6,8… (KL tính 8 tầng)").
- Tầng lệch nhẹ so điển hình (thêm / bớt căn, lô gia) đo riêng, không nhân.

## 2. Tường xây (m³)

- Dài = tim đoạn, gồm đoạn chạy qua ô cửa; dày = danh định theo chú thích; cao = cao tầng − dầm / sàn trên (lấy theo KC).
- Trừ ô cửa (dòng "trừ ô cửa", hệ số −1).
- Tách đầu mục theo vật liệu (hatch) + độ dày. Tường BT đổ cùng (gangform) → đầu mục riêng, có thể chuyển sang BOQ KC.

## 3. Trát

- Phạm vi theo ghi chú chung (thường mọi mặt tường, cột, vách BTCT trong + ngoài).
- Cao: có trần thạch cao → tới cos trần + 0,1 m; không trần → hết chiều cao tường.
- WC đã ốp → chỉ trát phần trên ốp (từ cao ốp tới cos trần + 0,1).
- Sảnh thang máy: trát hết mặt, trừ giao với cửa (cửa thang máy không phải family → hỏi chiều cao trừ).
- Má cửa: chỉ trát; rộng = dày tường; cửa đi = rộng + 2 cao; cửa sổ = 2 (rộng + cao).
- Mặt cột / vách giữa phòng, cửa sổ góc, cạnh hở lô gia, mặt trong dầm biên lô gia: hay bị sót → bù theo chu vi phòng, nhưng **kiểm mặt đã có** trên cả polyline (không chỉ đoạn đầu) để không bù trùng.

## 4. Bả / sơn tường

- Mã sơn theo phòng (bảng vật liệu). Cao tới cos trần, không trần hết H tường, trừ ô cửa.
- Sơn trên bả = diện tích bả (dòng tham chiếu).
- Ngoài nhà + lô gia: theo bảng mặt đứng; tách màu nếu người dùng cần.
- Khu bàn giao thô: chỉ trát.

## 5. Hoàn thiện sàn

- Diện tích vùng hatch theo tag; vùng nhiều tag chia theo phòng.
- Vùng không tag ngoài trời (cỏ, sân) → không bóc. Vùng không tag trong nhà → liệt kê, hỏi.
- Dải lẹm mép tường < 30 mm hoặc mảnh < 1 m² → gộp vào vùng có mã kề (chung cạnh dài nhất ≤ 60 mm; không kề → gần nhất ≤ 1 m).
- Đường dốc hầm tách mã riêng (hardener tạo nhám). Bệ máy (khung không hatch có tag) → đầu mục riêng, trừ khỏi vùng chứa.
- Đã lát gạch thì không thêm đầu mục láng.

## 6. Trần

- Diện tích vùng hatch theo tag trần, ghi cos trần.
- Tag có mà không vẽ hatch (hay gặp ở lô gia) → bù theo hình phòng chứa tag.
- Trần thạch cao: tách 3 dòng lắp / bả / sơn (01 mục 3).
- Trần nắp bể, phòng thang thường đã có ở hạng mục phụ → kiểm trùng.

## 7. Len chân tường

- Mã len theo mã sàn chiếm diện tích lớn nhất của phòng.
- Dài = chu vi phòng − rộng cửa đi − cạnh hở lô gia. Không len WC, phòng rác (đã ốp), hầm (có sơn chân tường riêng), khu bàn giao thô.
- **Khối lượng m² = dài × cao len đọc trên bảng vật liệu theo từng mã** (cột "len chân tường": "SK-x: …, cao 100" → 0,1 m; "cao 200" → 0,2 m). Không có số → `!!` hỏi. Giữ cả cột dài (md) và cao trong diễn giải để soát.

## 8. Chống thấm

- Sàn = vùng hatch tờ chống thấm theo kiểu.
- Vén tường = (chu vi − cửa − cạnh hở) × cao vén (hỏi; thường 0,3 m).
- Vòi sen: mặt tường WC trong bán kính quanh block vòi sen × (cao vén sen − cao vén thường).
- Ghi rõ phần chưa gồm: vách hầm, hố pit, lòng bể, cổ ống, mạch ngừng.

## 9. Hầm

- Sơn chân tường phản quang khu đỗ xe: dài mặt × cao (theo bảng; dải 900–1100 → hỏi); không gồm mặt cột.
- Cột khu đỗ xe (khối BTCT rời, cạnh dài nhỏ): sơn theo chi tiết (vd xám 1,1 m + cam 0,2 m) × chu vi; số cột; ốp góc cao su theo tấm.
- Kẻ vạch ô đỗ: theo diện tích hatch vạch; 2 ô kề có 2 vạch sát nhau → tính 1; ô xe máy theo dấu góc tại nút lưới.

## 10. Hạng mục phụ, cửa, vách kính

- File bóc tay của người dùng: đưa vào BOQ giữ nguyên số và đơn vị nguồn; đơn vị lạ ("?") → hỏi.
- Trùng với phần tự động → hỏi bên nào giữ (thường bỏ bên tự động).
