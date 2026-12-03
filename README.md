# do-boc-kien-truc

Skill Claude cho **đo bóc khối lượng kiến trúc / hoàn thiện** từ bản vẽ KT (DWG, thường xuất Revit) ra BOQ Excel, kèm tự kiểm và đối chiếu dự toán.

| Phần | File |
|---|---|
| Quy trình tổng (Claude đọc khi skill kích hoạt) | `SKILL.md` |
| 1. Đọc bản vẽ, lớp cấu tạo, công tác đầu mục | `references/01_doc_ban_ve.md` |
| 2. Đo bóc theo khu vực, vị trí | `references/02_do_boc.md` |
| 3. Tự kiểm, rà soát | `references/03_tu_kiem.md` |
| Trình bày BOQ (Biểu 3 + BOQ TỔNG) | `references/04_trinh_bay_boq.md` |
| Tính lại công thức Excel (LibreOffice) | `scripts/tinh_lai.py` |
| So 2 bản BOQ trước / sau khi sửa | `scripts/so_sanh_boq.py` |
| Đối chiếu dự toán G8 ↔ BOQ (thiếu đầu mục, lệch KL, lệch đơn vị) | `scripts/doi_chieu_du_toan.py` |

## Cài

Nối thư mục repo vào thư mục skill của Claude Code (Windows, PowerShell):

```powershell
New-Item -ItemType Junction -Path "$env:USERPROFILE\.claude\skills\do-boc-kien-truc" -Target "<đường dẫn repo>"
```

Cần: Python 3 + `openpyxl`; LibreOffice (tính lại công thức, đọc `.xls`).

## Dùng nhanh

```powershell
py -I scripts\tinh_lai.py BOQ.xlsx
py -I scripts\so_sanh_boq.py BOQ_cu.xlsx BOQ_moi.xlsx --tinh-lai
py -I scripts\doi_chieu_du_toan.py "DT Kien truc.xls" BOQ.xlsx --tinh-lai
```
