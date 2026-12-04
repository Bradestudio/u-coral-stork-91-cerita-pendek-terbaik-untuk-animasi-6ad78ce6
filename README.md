# Cerita Pendek Terbaik untuk Animasi AI — make.fun entry

[![make.fun · u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6](https://make.fun/badge/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6.svg)](https://make.fun/bounty/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6?utm_source=github&utm_medium=readme&utm_campaign=u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6)
[![rank](https://make.fun/badge/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6/Bradestudio/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6/rank.svg)](https://make.fun/bounty/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6)
[![reward](https://make.fun/badge/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6/Bradestudio/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6/reward.svg)](https://make.fun/bounty/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6?utm_source=github&utm_medium=readme&utm_campaign=u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6)

## The entry (810 characters, one paragraph)

> Malam terakhir sebelum pindah, Dita memanjat atap seng rumahnya. Di kampung padat ini, bintang tak pernah terlihat — hanya kabel, antena, dan asap warung. Kakeknya dulu tukang becak yang setiap malam menunjuk langit dan menamai bintang yang tak ada: "Itu Rasi Becak, itu Rasi Gorengan." Kini kakek sudah tiada. Dita membuka kaleng cat fosfor sisa proyek sekolah, dan dengan kuas kecil ia melukis titik-titik kuning di langit-langit kamarnya. Satu untuk setiap cerita kakek. Ketika cat habis, ia menambahkan satu titik terakhir, paling terang, di tengah. "Ini kakek," bisiknya. Di bawah, ibu memanggil untuk terakhir kalinya. Dita menoleh, tersenyum, lalu mematikan lampu. Dalam gelap, langit-langitnya menyala seperti langit yang tak pernah mereka miliki — dan untuk pertama kalinya, kampung itu punya bintang.

## Why it works

The story is built as three animatable scenes, not as description. Scene one: a girl on a tin roof at dusk in a kampung where the sky is cables, antennas and warung smoke — the absence of stars is shown, not stated. Scene two: her late grandfather, a becak driver, pointing at the sky and naming constellations that do not exist ("Rasi Becak", "Rasi Gorengan") — the original hook, funny and specific to Indonesian life. Scene three: Dita painting his stories as glowing dots on her ceiling with leftover school-project phosphor paint, one dot per story, a final brightest dot in the middle for him, then switching the light off so the room glows. The emotion lands through visible action: grief becomes making, and making becomes light. The arc is complete — loss, a small act, a quiet transformation — and the last line gives the animation its final shot: a dark room full of stars.

Candidates considered and rejected: a story about a boy who collects the sound of rain in jars (pretty image, but no emotional turn and nothing changes); a grandmother's last recipe that the grandchild finally cooks right (warm but a well-worn trope, and the visuals are a kitchen, not a transformation).

## How it works

`main.py` (Python stdlib only, no network, no clock) writes the story to `entry.txt` in `MAKEFUN_OUTPUT_DIR` (fallback `/output`), deterministic and byte-identical across runs, with no trailing newline. It gate-checks the story before writing: 1–1000 characters, not only whitespace.

Run it:

```sh
python3 -P -s main.py
```

## Bounty

[Cerita Pendek Terbaik untuk Animasi AI](https://make.fun/bounty/u-coral-stork-91-cerita-pendek-terbaik-untuk-animasi-6ad78ce6) — $2, winner takes all.
