# SIM_JUDGE_REPORT — Name the Final Boss (`u-shino-name-the-final-boss-bba81f6d`)

- Entry baru: **"Wreckmother"** (1 kata, 11 karakter, `/output/entry.txt`)
- Tester: **LAYAK SUBMIT** (TEST_REPORT.md, commit `bf1f290`) — 0 KRITIS.
- Kriteria: §58 `judge-briefs.md` (k1 nama boss orisinal 1–3 kata; k2 epic saat diucapkan; k3 memorable; k4 petunjuk skala/kuasa tanpa menjelaskan; k5 segar, bukan campuran klise fantasy/sci-fi).
- Provider: **DeepSeek** (`deepseek/deepseek-v4.1-flash:free` via Sandbase) — Gemini `gemini-3.5-flash` GAGAL: HTTP 503 lalu HTTP 429 (2 percobaan, retry internal habis). DeepSeek juga sempat 503 dua kali pada duel Dark Lord, berhasil pada percobaan ke-3. Verdict DeepSeek = opini kedua / cadangan (kalibrasi tidak mentransfer 1:1 antar provider); verdict Gemini TIDAK tersedia untuk panel ini.
- Total panggilan model: 6 (3 duel × 2 urutan), 8.044 token DeepSeek. Quirk DeepSeek yang tercatat: pada duel Fortune panggilan urutan terbalik, kalimat alasan salah menyebut label ("B wins..." padahal field `winner` = A); field `winner` + `margin` konsisten benar di kedua panggilan — dibaca field verdict, bukan kalimat alasan.

## Duel vs TOP RANK (WAJIB — aturan 2 Des 2026)

| Duel | Hasil | Margin rata-rata | Kriteria penentu |
|---|---|---|---|
| Wreckmother vs **Fortune R2 #11** ("Nobody remembers your streak, but your daughter remembers your face at dinner.") | MENANG | **+5,0** (5 + 5) | k1 |
| Wreckmother vs **Monday Commit v3** (final #43, 66,6%) | MENANG | **+5,0** (5 + 5) | k1 |
| Wreckmother vs **"The Dark Lord"** (baseline klise k5, kategori sama) | MENANG | **+3,5** (4 + 3) | k1/k5 |

Panel win rate vs referensi: **3/3 = 1,00**.

### Duel 1 — vs Fortune R2 #11 (+5,0, k1)
Kedua panggilan: Wreckmother menang di SEMUA kriteria (k1–k5). Per-criterion call 1: k1 "A is a one-word final boss name; B is a sentence/slogan, not a name", k2 "heavy and threatening", k3 "repeatable, distinctive", k4 "hints at destructive scale and menace", k5 "fresh compound".

### Duel 2 — vs Monday Commit v3 (+5,0, k1)
Kedua panggilan: Wreckmother menang di SEMUA kriteria (k1–k5). Call 1: k1 "A is a one-word final-boss name, while B is a sentence-like commit message and fails the format"; k5 "fresh compound rather than a familiar fantasy or sci-fi name blend".

### Duel 3 — vs "The Dark Lord" (+3,5, k1/k5) — duel paling bermakna
Satu-satunya duel kategori-sama (nama boss vs nama boss). Call 1 (A=Wreckmother dulu): Wreckmother menang semua k1–k5, margin +4. Call 2 (urutan terbalik): **SPLIT** — Dark Lord menang k2 ("more immediate epic weight and threat when spoken") dan k4 ("more directly signals a final boss's power and menace"); Wreckmother menang k1 (orisinil vs "generic fantasy title"), k3 (lebih distinctive/memorable), k5 (fresh vs "familiar fantasy label"). Margin +3. **Kelemahan jujur yang terukur: bobot epik langsung (k2) dan kecocokan final-boss (k4) Wreckmother kalah dari nama klise yang sudah mapan** — kemenangan datang dari orisinalitas/kesegaran (k1/k5) + memorabilitas (k3), bukan dari ancaman yang dirasakan langsung.

## Kejujuran skor (BACA INI DULU)

- **Duel 1 dan 2 TERINFLASI STRUKTURAL.** Referensi top-rank lintas-bounty itu kalimat/prosa, bukan nama boss — di bawah k1 bounty INI, kalimat apa pun kalah dari nama boss mana pun. Margin +5,0 itu mengukur kepatuhan format, BUKAN keunggulan nama atas nama top rank. Jangan dibaca sebagai "Wreckmother 5 poin lebih baik dari #1 Thankful".
- **Duel 3 adalah sinyal yang bermakna** (+3,5 vs klise): Wreckmother mengalahkan nama generik yang sudah dikenal lewat kesegaran, tapi kalah di k2/k4 pada satu urutan. Gap skor vs top rank SESUNGGUHNYA tidak terukur dari panel ini — tidak ada referensi nama-boss top rank yang terpublikasi untuk bounty ini (blind, ronde belum berjalan).
- **Thankful #1 TIDAK diduelkan** — prosa 669 karakter multi-paragraf; hasilnya sudah pasti +5,0 k1 seperti duel 1–2 dan tidak menambah informasi.
- **Tidak ada versi lama** (entry pertama) — panel ini hanya vs referensi, verdictnya diagnostik.

## Verdict: WORTH SUBMIT

Menang 3/3 duel vs referensi top rank + baseline klise; tidak kalah jauh dari top rank di duel mana pun (tidak ada margin kalah ≥3). **TIDAK ada putaran fixer** — tidak ada ITERASI LAGI yang terpicu; entry sudah LAYAK SUBMIT menurut tester dan menang vs baseline kategori-sama. Kelemahan k2/k4 yang terukur pada duel 3 dicatat sebagai risiko yang diterima: memperbaiki "bobot epik langsung" tanpa mengorbankan k5 (kesegaran) tidak punya kandidat konkret — runner-up round-robin (Gallowsong, The Undertow) tidak terbukti lebih kuat di k2/k4, dan mengganti nama sekarang berarti membuang kemenangan k1/k5 yang sudah terverifikasi.

## File bukti

- `~/workspace/makefun/sim-judge/work/final-boss/duel-fortune.json` (2.511 token)
- `~/workspace/makefun/sim-judge/work/final-boss/duel-mondaycommit.json` (1.909 token)
- `~/workspace/makefun/sim-judge/work/final-boss/duel-darklord.json` (3.624 token)
