# DONE — Entry 2 `news-image-20261206`

Status: **selesai** (target malam 6 Des 2026). Entry 2 menurunkan Entry 1
(commit `fc9a0ae`) dan lolos gerbang 300px yang gagal di Entry 1.

## Ringkasan hasil

| Metrik | Entry 1 (`fc9a0ae`) | Entry 2 (commit inti `95f1509`) |
|---|---|---|
| Cerita terverifikasi | 24 (3 lead + 9 mid + 12 brief) | **34 (4 lead + 9 mid + 21 brief)** |
| Kartu bergambar | 0 (teks saja) | **13 ilustrasi flat orisinal** (4 lead + 9 mid) |
| Peta dunia + pin nomor | tidak ada | ada, 13 pin (1–13) |
| Strip angka besar | tidak ada | ada, 5 angka |
| Timeline UTC | tidak ada | ada, 6 peristiwa |
| Chip wilayah + tag status | status saja | **chip wilayah + CONFIRMED/REPORTED/CLAIM/SCHEDULED** |
| Kotak DATE CHECK | tidak ada | ada, menyebut Reko Diq (Sabtu) & Waltz (Jumat) dibuang |
| Uji 300px | mid h-margin **0px = FAIL**; brief tidak cocok regex | **PASS semua** (date 81,5 / lead 94,2 / mid 73,2 / brief 68,0 std; margin min 1px) |
| Entrypoint dari cwd `/` | belum diuji di sesi ini | exit 0, output identik (sha256 `b782b41c…`) |

## Daftar 34 cerita, tanggal, dan sumber

Semua bertanggal **Minggu 6 Desember 2026** (zona waktu lokal masing-masing
atau UTC). Rincian lengkap ada di `SOURCES.md`.

### Lead (4)
1. **Hormuz — IRGC klaim 5 tanker terbakar** — 6 Des 01:59 UTC, klaim IRGC via The Times of Israel / Al Jazeera — **CLAIM**.
2. **Deadline Eisenkot 23:59 IST, blok 27 kursi** — 6 Des (deadline 23:59 IST), The Jerusalem Post / Al Jazeera — **CONFIRMED**.
3. **Gambia menghitung kelereng suara, Barrow** — 6 Des (hari hitung hasil), AP / The Guardian — **REPORTED**.
4. **Banjir Azores, 5 luka** — 6 Des 03:40 UTC, Al Jazeera / AFP — **CONFIRMED**.

### Mid (9)
5. **DRC: pemberontak mendekati Uvira** — 6 Des 02:02 UTC, Al Jazeera — **REPORTED**.
6. **MI6: AI memperkuat kebohongan Rusia** — 6 Des 00:00 GMT, Sky News / Reuters — **REPORTED**.
7. **Tianwen-2 sampel asteroid** — 6 Des 09:31 CST, CCTV — **CONFIRMED**.
8. **Serangan hiu NSW, jenazah ditemukan** — 6 Des 13:05 AEDT, The Guardian — **CONFIRMED**.
9. **Setahun serangan Bondi** — 6 Des 13:47 AEDT, JPost / Reuters — **REPORTED**.
10. **Prancis memangkas visa Rusia** — 6 Des 03:31 Paris, Al Jazeera / AFP — **CONFIRMED**.
11. **FM Iran–Saudi bertemu di Doha** — 6 Des 04:59 SGT, The Straits Times / TOI — **REPORTED**.
12. **Final F1 Abu Dhabi, Hadjar pole** — balapan 6 Des 13:00 UTC, F1 / Arab News — **SCHEDULED**.
13. **AI membahayakan enkripsi** — 6 Des 02:50 SGT, The Straits Times / BBC — **REPORTED**.

### Brief (21)
14. **Konvoi Machado dilempari** — edisi Minggu 6 Des, The Straits Times — **REPORTED**.
15. **WHO: asap ganja karsinogen** — 6 Des 01:42 CET, The Guardian — **REPORTED**.
16. **Gangguan digital StanChart** — 6 Des 11:02 SGT, The Straits Times — **CONFIRMED**.
17. **Merz kutuk antisemitisme** — 6 Des 02:57 Berlin, The Jerusalem Post — **REPORTED**.
18. **Suriah tangkap tersangka Quneitra** — 6 Des 03:26 Damaskus, Arab News — **CONFIRMED**.
19. **Nominee menteri Korea minta maaf** — 6 Des 11:35 KST, SCMP — **REPORTED**.
20. **Kowloon Bypass dibuka** — 6 Des 11:02 HKT, SCMP — **CONFIRMED**.
21. **Tszyu menang debut AS** — 6 Des 14:22 AEDT, Nine — **REPORTED**.
22. **Drone Houthi dihancurkan di Riyadh** — 6 Des 06:46 Riyadh, Arab News — **CONFIRMED**.
23. **Emas renang Australia** — 6 Des 06:54 CST, The Guardian — **REPORTED**.
24. **Dua tewas menyeberang Channel** — 6 Des 00:21 GMT, Arab News / polisi UK — **CONFIRMED**.
25. **Pemilu Siprus Utara** — 6 Des (EET), Kıbrıs — **REPORTED**.
26. **Gempa M6.4 Amami** — 6 Des (JST), Japan Meteorological Agency — **CONFIRMED**.
27. **Queensland >40°C** — 6 Des 08:32 AEDT, ABC News Australia — **REPORTED**.
28. **Pohon Natal Bethlehem dinyalakan** — 6 Des 01:39 Bethlehem, Al Jazeera — **CONFIRMED**.
29. **Pawai chef di Brooklyn** — 6 Des 01:04 ET, Al Jazeera — **REPORTED**.
30. **Krisis air Asia-Pasifik** — 6 Des 07:58 PKT, Dawn — **REPORTED**.
31. **Kanada juara Concacaf** — 6 Des 07:51 GMT, Sportsnet — **CONFIRMED**.
32. **80 tentara Lebanon luka** — 6 Des 00:31 IST, Haaretz / Al Jazeera — **REPORTED**.
33. **Perahu nelayan terbalik, 2 tewas** — 6 Des 13:06 AEDT, Nine / The Australian — **CONFIRMED**.
34. **Albanese maju Pemilu 2028** — 6 Des 01:39 GMT, The Guardian — **REPORTED**.

## Uji 300px (`python3 analyze300.py`)

```
date  n= 2  std min= 81.5 (floor 60)  PASS
lead  n= 8  std min= 94.2 (floor 55)  h-margin min=1px  PASS
mid   n=18  std min= 73.2 (floor 40)  h-margin min=1px  PASS
brief n=21  std min= 68.0 (floor 40)  h-margin min=1px  PASS
300PX GATE: PASS
```

`python3 check.py`: `records 217 errors 0 warnings 0` (tidak ada teks keluar
kartu, tidak ada tumpang tindih). Judul lead pada 300px: “IRGC: 5 tankers”
tetap terbaca dengan margin 1px; tidak ada kartu yang bertabrakan.

## Entrypoint

`main.ts` memakai `new URL('./entry.png', import.meta.url)`, bukan
`process.cwd()`. Diuji dari `/` dan `/tmp`:

```
(cd / && MAKEFUN_OUTPUT_DIR=/tmp/mfout2 node /tmp/ni6-c2/main.ts)
copied 218728 bytes -> /tmp/mfout2/entry.png (1024x1024)
sha256  b782b41cf203479d750141b49b07c39eb9c324c57edbd99d96e56ccca5634248
```

Hash keluaran identik dari cwd mana pun dan identik dengan `entry.png` di repo.

## Perbandingan eksplisit vs Entry 1

1. **Tanggal.** Entry 1 memakai lead Reko Diq (Sabtu) dan brief Waltz (Jumat).
   Keduanya dibuang. Entry 2 menambahkan kotak **DATE CHECK** yang menyatakan
   penolakan itu, dan setiap cerita dicatat tanggal Minggu-nya di `SOURCES.md`.
2. **Cerita.** Entry 1 hanya 24 cerita. Entry 2 menambah 10 cerita, termasuk
   yang diwajibkan: Hormuz (CLAIM), Gambia marbles, final F1, konvoi Machado,
   celah enkripsi AI, Australia >40°C, gempa Amami, dan pemilu Siprus Utara.
3. **Visual.** Entry 1 teks saja. Entry 2 punya 13 ilustrasi flat orisinal
   (digambar dengan primitif Pillow, tanpa unduhan), peta dunia 13 pin,
   strip 5 angka besar, timeline UTC, chip wilayah, dan tag status.
4. **Isi kartu.** Setiap lead/mid di Entry 2 memuat 2 baris judul, baris
   **WHY IT MATTERS**, tag status, dan sumber bernama bertanggal. Entry 1 tidak
   punya baris WHY IT MATTERS maupun tag status di semua kartu.
5. **Keterbacaan.** Entry 1 gagal gerbang 300px (mid h-margin 0px). Entry 2
   lolos semua kategori dengan margin minimum 1px; tipografi date 64px,
   lead 40–42px, mid 32px, brief 30px sesuai vonis Astra.
6. **Struktur.** Entry 1: 3/9/12. Entry 2: **4 lead bergambar / 9 mid / 21
   brief = 34 cerita**, di dalam target 33–35 dan layout 4/8–9/sisanya brief.

## Commit

- Commit inti Entry 2 (render, `entry.png`, `SOURCES.md`, checker): `95f1509`.
- Commit yang pertama memuat `DONE.md` ini: `98754ff`.
- Tag akhir: `entry2-final` menunjuk commit terakhir yang memuat `DONE.md`;
  resolve dengan `git rev-parse entry2-final`.
- Riwayat: `d6caccd` (checkpoint 34 cerita) → `3f6c433` (hapus overlap,
  WHY IT MATTERS, 300px PASS) → `95f1509` (checker generik) → `98754ff`
  (DONE.md).
