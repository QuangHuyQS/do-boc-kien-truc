# -*- coding: utf-8 -*-
"""Tinh lai cong thuc file Excel bang LibreOffice headless (file openpyxl khong co gia tri cache).

    py -I tinh_lai.py <file.xlsx|xls> [thu_muc_ra]

Ra: <thu_muc_ra>/<ten>.xlsx da tinh lai (mac dinh thu muc tam). Khong sua file goc.
In duong dan file ra.
"""
import os, sys, shutil, subprocess, tempfile

sys.stdout.reconfigure(encoding='utf-8')
LO_CANDIDATES = [
    r'C:\Program Files\LibreOffice\program\soffice.exe',
    r'C:\Program Files (x86)\LibreOffice\program\soffice.exe',
    shutil.which('soffice') or '', shutil.which('libreoffice') or '',
]


def tinh_lai(src, out_dir=None):
    lo = next((p for p in LO_CANDIDATES if p and os.path.exists(p)), None)
    if not lo:
        sys.exit('Khong thay LibreOffice (soffice). Cai LibreOffice hoac mo file bang Excel roi luu.')
    out_dir = out_dir or tempfile.mkdtemp(prefix='tinh_lai_')
    os.makedirs(out_dir, exist_ok=True)
    # chep sang thu muc tam truoc: khong dung file goc, tranh khoa file dang mo
    tmp_in = os.path.join(tempfile.mkdtemp(prefix='tl_in_'), os.path.basename(src))
    shutil.copyfile(src, tmp_in)
    subprocess.run([lo, '--headless', '--calc', '--convert-to', 'xlsx', '--outdir', out_dir, tmp_in],
                   check=True, capture_output=True, timeout=1800)
    out = os.path.join(out_dir, os.path.splitext(os.path.basename(src))[0] + '.xlsx')
    if not os.path.exists(out):
        sys.exit('LibreOffice khong ra file: ' + out)
    return out


if __name__ == '__main__':
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    print(tinh_lai(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None))
