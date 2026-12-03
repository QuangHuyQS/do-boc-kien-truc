# -*- coding: utf-8 -*-
"""So 2 ban BOQ (truoc / sau khi sua): dau muc THEM / MAT / DOI khoi luong.

    py -I so_sanh_boq.py <cu.xlsx> <moi.xlsx> [--sheet "BOQ TỔNG"] [--tinh-lai]

Cot mac dinh (mau BOQ TONG): A = Ma, B = STT, C = Noi dung, D = DV, E = Khoi luong.
Dau muc = dong co Ma, co DV, co STT. --tinh-lai: tinh lai cong thuc bang LibreOffice truoc khi doc.
"""
import argparse, os, sys
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import openpyxl


def doc(p, sheet):
    ws = openpyxl.load_workbook(p, read_only=True, data_only=True)[sheet]
    d = {}
    for r in ws.iter_rows(min_row=2, values_only=True):
        r = list(r) + [None] * 5
        if r[0] and r[3] and r[1] is not None and (r[4] is None or isinstance(r[4], (int, float))):
            d[str(r[0])] = (r[3], r[4], str(r[2] or '')[:80])
    return d


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('cu'); ap.add_argument('moi')
    ap.add_argument('--sheet', default='BOQ TỔNG')
    ap.add_argument('--tinh-lai', action='store_true')
    ap.add_argument('--sai-so', type=float, default=0.0005)
    a = ap.parse_args()
    cu, moi = a.cu, a.moi
    if a.tinh_lai:
        from tinh_lai import tinh_lai
        cu, moi = tinh_lai(cu), tinh_lai(moi)
    A, B = doc(cu, a.sheet), doc(moi, a.sheet)
    if all(v[1] is None for v in B.values()):
        print('!! Khoi luong rong – file chua tinh lai, chay voi --tinh-lai')
    print('Dau muc: cu %d, moi %d' % (len(A), len(B)))
    n = 0
    for k, (dv, kl, ten) in B.items():
        if k not in A:
            print('THEM', k, dv, kl, '|', ten); n += 1
        else:
            x, y = A[k][1] or 0, kl or 0
            if A[k][0] != dv:
                print('DOI DV', k, A[k][0], '->', dv); n += 1
            if abs(float(x) - float(y)) > a.sai_so:
                print('DOI KL', k, x, '->', y, '(%+.3f)' % (float(y) - float(x)), '|', ten); n += 1
    for k in A:
        if k not in B:
            print('MAT', k, A[k][1], '|', A[k][2]); n += 1
    print('Tong thay doi:', n)


if __name__ == '__main__':
    main()
