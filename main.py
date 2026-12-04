#!/usr/bin/env python3
"""Cerita Pendek Terbaik untuk Animasi AI — varian C: "Helm".

Menulis satu cerita pendek berbahasa Indonesia ke /output/entry.txt
(dan salinan ke entry.txt di repo root, dijaga try/except agar
lingkungan read-only tidak menggagalkan run). Deterministik:
tanpa jaringan, tanpa randomness.
"""

STORY = (
    "Setiap malam, Slamet menaruh helm merah penyok itu di bangku stasiun, menghadap rel. "
    "Helm itu tertinggal setahun lalu, dan ia, tukang parkir bertangan keriput, menunggunya diambil. "
    "Ia mengelap debunya, membetulkan tali pengikatnya, lalu menyelipkan koin-koin parkir ke dalamnya, "
    "menghitungnya pelan: 47.500 rupiah. "
    "\"Buat beli helm baru,\" gumamnya, \"kalau pemiliknya pulang.\" "
    "Suatu malam hujan, seorang pemuda berhenti di depan bangku. "
    "Ia menatap helm itu lama, mengusap goresan panjang di sisi kiri, lalu berkata, \"Itu helm ayah saya.\" "
    "Slamet mengulurkan helm itu dengan tangan gemetar. Pemuda itu membaliknya, dan koin-koin berjatuhan ke lantai. "
    "Bukan hanya koin Slamet. Di dasar helm, terlipat rapi, ada selembar kertas: "
    "\"Tabungan radio. Jangan diambil sebelum 500 ribu.\" "
    "Slamet tertawa, lalu menangis. Setahun ini, ia ternyata bukan menjaga helm orang hilang. "
    "Ia meneruskan tabungan sahabatnya. Malam itu ia membeli radio itu, menyalakannya, "
    "dan lagu lama itu mengalun untuk dua orang."
)


def main():
    text = STORY
    assert 1 <= len(text) <= 1000, f"story length {len(text)} out of range"
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    try:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        pass


if __name__ == "__main__":
    main()
