#!/usr/bin/env python3
"""Entry generator: Cerita Pendek Terbaik untuk Animasi AI.

The story is "Langit-langit Bintang" — one short story in Indonesian,
810 characters, one paragraph. A girl called Dita, on her family's last
night in a crowded kampung where real stars are never visible, paints
her late grandfather's invented constellations on her bedroom ceiling
with leftover glow-in-the-dark paint, one dot per story he told her,
and a final brightest dot in the middle for him. When she switches the
light off, the ceiling glows: the kampung finally has stars.

Why it works for this bounty: every beat is a concrete, animatable
image (tin roof at dusk, cables and warung smoke where stars should be,
a small brush, yellow dots appearing one by one, a dark room suddenly
glowing), the emotion is carried by visible action rather than
adjectives, and the arc is complete — a loss, a small act of making,
and a quiet transformation. The grandfather naming constellations that
do not exist ("Rasi Becak", "Rasi Gorengan") is the original hook no
other entry can share, and the ending lands because the painted sky is
both the memory and the gift.

Writes the exact entry text to entry.txt in MAKEFUN_OUTPUT_DIR
(fallback /output). Stdlib only, no network, no clock, no local
module imports, no Pillow, no fonts.
"""

import os

ENTRY = (
    "Malam terakhir sebelum pindah, Dita memanjat atap seng rumahnya. "
    "Di kampung padat ini, bintang tak pernah terlihat \u2014 hanya kabel, "
    "antena, dan asap warung. Kakeknya dulu tukang becak yang setiap "
    "malam menunjuk langit dan menamai bintang yang tak ada: "
    "\u201cItu Rasi Becak, itu Rasi Gorengan.\u201d Kini kakek sudah tiada. "
    "Dita membuka kaleng cat fosfor sisa proyek sekolah, dan dengan kuas "
    "kecil ia melukis titik-titik kuning di langit-langit kamarnya. "
    "Satu untuk setiap cerita kakek. Ketika cat habis, ia menambahkan "
    "satu titik terakhir, paling terang, di tengah. \u201cIni kakek,\u201d "
    "bisiknya. Di bawah, ibu memanggil untuk terakhir kalinya. Dita "
    "menoleh, tersenyum, lalu mematikan lampu. Dalam gelap, "
    "langit-langitnya menyala seperti langit yang tak pernah mereka "
    "miliki \u2014 dan untuk pertama kalinya, kampung itu punya bintang."
)

# Output path: honour the harness-provided directory when present, so
# the kit runner and the grading sandbox both receive entry.txt in
# the directory they read; fall back to /output for a local run.
OUTPUT_FILE = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")


def main():
    # Gate: entry must be UTF-8 text of 1-1000 characters, not only
    # whitespace. Length is checked before any file is written so a
    # bad entry fails loudly instead of producing bad output. The
    # story is one paragraph with no line breaks: the gate counts
    # characters, and a single paragraph keeps the text intact.
    if not 1 <= len(ENTRY) <= 1000:
        raise SystemExit("entry length out of gate: %d chars" % len(ENTRY))
    if not ENTRY.strip():
        raise SystemExit("entry must not be only whitespace")
    os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
