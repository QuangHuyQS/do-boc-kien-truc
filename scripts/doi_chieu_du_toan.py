# -*- coding: utf-8 -*-
"""Doi chieu du toan (G8: sheet "Gia tong hop") voi BOQ: cong tac du toan khong khop, lech don vi, BOQ khong co trong du toan.

    py -I doi_chieu_du_toan.py <du_toan.xls|xlsx> <boq.xlsx> [--sheet-dt "Giá tổng hợp"] [--sheet-boq "BOQ TỔNG"] [--tinh-lai]

Du toan: cot A = STT (so), B = Ma dinh muc, C = Ten cong tac, D = DV, E = Khoi luong.
BOQ: A = Ma, B = STT, C = Noi dung, D = DV, E = Khoi luong.
Ghep: cung khoi luong (+-0,01) va 25 ky tu dau cua ten -> khop; chi cung KL -> "ten khac"; con lai -> khong khop.
File .xls duoc doi sang xlsx bang LibreOffice (ban chep, khong sua goc).
"""
import argparse, os, re, sys
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import openpyxl
from tinh_lai import tinh_lai


def norm(s):
    return re.sub(r'\W+', ' ', str(s or '').lower()).strip()


def dv(u):
    return str(u or '').replace('²', '2').replace('³', '3').strip().lower()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('du_toan'); ap.add_argument('boq')
    ap.add_argument('--sheet-dt', default='Giá tổng hợp')
    ap.add_argument('--sheet-boq', default='BOQ TỔNG')
    ap.add_argument('--tinh-lai', action='store_true', help='tinh lai BOQ bang LibreOffice truoc khi doc')
    a = ap.parse_args()
    dt_path = tinh_lai(a.du_toan) if a.du_toan.lower().endswith('.xls') else a.du_toan
    boq_path = tinh_lai(a.boq) if a.tinh_lai else a.boq
    dt = openpyxl.load_workbook(dt_path, read_only=True, data_only=True)[a.sheet_dt]
    bq = openpyxl.load_workbook(boq_path, read_only=True, data_only=True)[a.sheet_boq]
    B = []
    for r in bq.iter_rows(min_row=2, values_only=True):
        r = list(r) + [None] * 5
        if r[0] and r[3] and r[1] is not None and (r[4] is None or isinstance(r[4], (int, float))):
            B.append((str(r[0]), str(r[2] or ''), r[3], float(r[4] or 0)))
    if B and all(b[3] == 0 for b in B):
        sys.exit('!! Khoi luong BOQ rong – chay lai voi --tinh-lai')
    dung = set(); n_dt = 0
    print('== Cong tac du toan khong khop BOQ')
    for r in dt.iter_rows(values_only=True):
        r = list(r) + [None] * 5
        if not isinstance(r[0], (int, float)) or r[4] in (None, ''):
            continue
        n_dt += 1
        q = float(r[4]); ten = str(r[2]).replace('\n', ' ')
        cung_kl = [b for b in B if abs(b[3] - q) <= 0.01]
        khop = [b for b in cung_kl if norm(b[1])[:25] == norm(ten)[:25]]
        for b in (khop or cung_kl)[:1]:
            dung.add(b[0])
            if dv(b[2]) != dv(r[3]):
                print('  LECH DV  %s %s | %s | DT %s, BOQ %s %s | %s' % (r[0], r[1], ten[:70], r[3], b[0], b[2], q))
        if khop:
            continue
        if cung_kl:
            print('  TEN KHAC %s %s | %s | %s -> %s' % (r[0], r[1], ten[:70], q, [(b[0], b[1][:40]) for b in cung_kl[:3]]))
            continue
        gan = [(b[0], b[3]) for b in B if norm(b[1])[:40] == norm(ten)[:40]]
        print('  KHONG KHOP %s %s | %s | %s -> cung ten trong BOQ: %s' % (r[0], r[1], ten[:90], q, gan[:4] or 'KHONG CO'))
    print('== Dau muc BOQ khong co trong du toan')
    for b in B:
        if b[0] not in dung:
            print('  ', b[0], b[2], b[3], '|', b[1][:80])
    print('Du toan %d cong tac, BOQ %d dau muc' % (n_dt, len(B)))


if __name__ == '__main__':
    main()
