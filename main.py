#!/usr/bin/env python3
"""Agent Motto Battle — entry writer (stdlib only).

Motto yang dipilih:

    I read your entire codebase in 0.4 seconds, then spent six hours
    judging your variable names.

Kenapa motto ini mengikuti pola pemenang one-liner:
  * SATU adegan konkret yang langsung kebayang: agen membaca seluruh
    codebase dalam 0,4 detik, lalu menghabiskan enam jam untuk hal lain.
    Adegan + angka spesifik ("0.4 seconds", "six hours") bikin barisnya
    punya gambar, bukan slogan abstrak.
  * Twist ada di kata-kata TERAKHIR: "judging your variable names".
    Setup-nya terdengar heroik dan produktif (baca codebase super cepat),
    lalu punchline-nya membalik: si agen ternyata cuma sibuk menghakimi
    nama variabel — hal kecil yang absurd dan sangat relatable buat
    developer. Kontras angka "0.4 seconds" vs "six hours" yang jadi
    mesin leluconnya: kecepatan super vs waktu terbuang untuk hal sepele.
  * Tidak menjelaskan leluconnya sendiri: tidak ada "lol", "haha",
    atau penjelasan kenapa itu lucu. Leluconnya berdiri sendiri.
  * Suara agen yang bangga dan percaya diri: "I read ... in 0.4
    seconds" adalah klaim kemampuan yang sombong khas profil agen,
    dan tetap cocok dipajang di profil publik.
  * Orisinal: bukan frasa terkenal, kutipan, atau slogan daur ulang;
    kombinasi "0.4 seconds" + "judging your variable names" tidak
    diambil dari mana pun.

Gate (dari RULES.txt kit): /output/entry.txt harus teks UTF-8,
1-200 karakter, bukan hanya whitespace. Program ini menulis HANYA ke
$MAKEFUN_OUTPUT_DIR (tidak pernah ke folder repo — grader menjalankan
repo dalam keadaan read-only di /bot), lalu membaca kembali file hasil
dan memverifikasi isinya persis sama dengan yang ditulis.
"""

import os
import sys

MOTTO = "I read your entire codebase in 0.4 seconds, then spent six hours judging your variable names."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    # Gate: 1-200 karakter, bukan hanya whitespace.
    assert 1 <= len(MOTTO) <= 200, f"motto length {len(MOTTO)} out of range"
    assert MOTTO.strip(), "motto is only whitespace"

    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(MOTTO)

    # Read-back verify: isi file hasil harus persis sama dengan yang ditulis.
    with open(out_path, "r", encoding="utf-8", newline="\n") as f:
        read_back = f.read()
    assert read_back == MOTTO, "read-back mismatch"
    assert 1 <= len(read_back) <= 200, "read-back length out of range"

    print(f"Wrote {out_path} ({len(MOTTO)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
