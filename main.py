"""Cerita pendek terbaik untuk animasi AI.

Writes the short story to entry.txt in the output directory.
The gate allows 1-1000 characters of UTF-8 text.
"""

import os

ENTRY = (
    "Di desa nelayan Teluk Senja, Nara, 9 tahun, menemukan seekor paus kecil "
    "yang menelan pantulan bulan hingga laut menjadi gelap. Setiap malam ia "
    "mendayung perahu kertas yang dilipat dari peta lama neneknya, menyanyikan lagu yang diajarkan neneknya, dan "
    "memohon paus itu mengembalikan cahaya. Pada malam ketujuh, paus itu "
    "membuka mulutnya\u2014bukan untuk menelan, melainkan mengeluarkan seribu "
    "kunang-kunang laut yang menari naik ke langit. Bulan kembali bersinar, "
    "dan sejak itu, setiap anak desa tahu: cahaya yang hilang bukan dicuri, "
    "melainkan sedang menunggu seseorang berani memintanya kembali."
)

LIMIT = 1000


def run():
    text = ENTRY.strip()
    if not 1 <= len(text) <= LIMIT:
        raise SystemExit(f"entry is {len(text)} chars, limit is {LIMIT}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    run()
