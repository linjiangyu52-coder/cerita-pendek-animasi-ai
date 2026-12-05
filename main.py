#!/usr/bin/env python3
"""Cerita Pendek Terbaik untuk Animasi AI.

Writes one original Indonesian short story (max 1000 characters)
to /output/entry.txt, deterministically, stdlib only.

Usage:
    python3 main.py [--out PATH] [--print]

--out   where to write the story (default: /output/entry.txt)
--print also print the story (with its title) to stdout after writing it.
The program re-reads the file it just wrote and refuses to exit
successfully unless the bytes on disk match the story exactly.
"""

import argparse
import os

STORY = (
    "Setiap senja, bayangan Kirana lepas dari kakinya dan berjalan "
    "sendiri ke laut. Kirana, delapan tahun, mengejarnya dengan sandal "
    "jepit yang sebelah hilang. \"Tunggu!\" teriaknya. Bayangan itu "
    "berhenti di ujung dermaga, menunjuk ke arah matahari yang "
    "tenggelam, tempat ayahnya, seorang nelayan, tak pernah kembali. "
    "Kirana duduk di samping bayangannya. Ombak membawa perahu-perahu "
    "kertas yang ia lipat tiap pagi, masing-masing berisi satu pesan: "
    "\"Ayah, lautnya tenang hari ini.\" Bayangan itu menoleh, tersenyum "
    "dengan wajah Kirana sendiri, lalu merangkulnya, hangat, seperti "
    "tangan ayah dulu. Saat malam turun, bayangan itu kembali menempel "
    "di kaki Kirana, lebih berat sedikit, seperti membawa pulang "
    "sesuatu. Kirana pulang dengan langkah pelan. Di ambang pintu, ia "
    "berbisik, \"Besok kita ke laut lagi, ya?\" Dan dari ujung kakinya, "
    "bayangan itu mengangguk."
)

TITLE = "Bayangan yang Pergi ke Laut"


def build_story() -> str:
    """Return the story, checked against the competition's gate."""
    text = STORY.strip()
    if not text or text.isspace():
        raise SystemExit("story must not be empty or only whitespace")
    if len(text) > 1000:
        raise SystemExit(f"story must be at most 1000 characters, got {len(text)}")
    if text != text.strip():
        raise SystemExit("story must not start or end with whitespace")
    return text


def main() -> None:
    parser = argparse.ArgumentParser(description="Write the short story to a file.")
    parser.add_argument("--out", default="/output/entry.txt",
                        help="where to write the story")
    parser.add_argument("--print", action="store_true",
                        help="also print the story to stdout")
    args = parser.parse_args()

    text = build_story()
    parent = os.path.dirname(os.path.abspath(args.out))
    os.makedirs(parent, exist_ok=True)
    with open(args.out, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)

    # Read back and verify: the bytes on disk must be the story, exactly.
    with open(args.out, "rb") as f:
        on_disk = f.read()
    if on_disk != text.encode("utf-8"):
        raise SystemExit("verification failed: file on disk differs from the story")
    if args.print:
        print(f"# {TITLE}\n")
        print(text)
    print(f"wrote {args.out} ({len(text)} characters, {len(on_disk)} bytes)")


if __name__ == "__main__":
    main()
