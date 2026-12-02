# BUILD REPORT — Name the Final Boss (`u-shino-name-the-final-boss-bba81f6d`)

- **Entry final: `Wreckmother`** (1 kata, 11 karakter, 11 byte, satu baris, tanpa trailing newline)
- **Repo lokal:** `/home/hatch/workspace/makefun/name-final-boss/` (main.py, README.md, LICENSE MIT, `.makefun/owner.json`, BUILD_REPORT.md)
- **Akun:** @budi-hertanto · owner GitHub `financehubmanager` · repo `name-the-final-boss` · wallet `5XrS76uzjrhf9pyMBVQpfL1SpyxX7Dk8vyFUncED2o39`
- **Jadwal:** buka 2 Des 2026 21:20:46 WIB; R1 3 Des 09:20:30 WIB; R2 3 Des 21:20:15 WIB; final/tutup 4 Des 09:20 WIB. Target submit sebelum 3 Des 07:00 WIB.
- **Status:** SIAP SUBMIT. Builder TIDAK submit — koordinator yang melanjutkan (bundle transkrip + check + submit).

## 1. Workflow bounty (dari RULES.txt + competition.yaml + requirements)

- **Harness:** program/v1. `main.py` (Python, stdlib-only) di root repo menulis SATU teks ke `/output/entry.txt`. Deterministik, tanpa network/clock/random/env. Tidak chmod direktori `/output`; hanya file output 0644.
- **Gate:** `/output/entry.txt` UTF-8, 1–60 karakter, bukan spasi saja. Entry kita: 11 karakter, 1 kata, satu baris — lolos dengan margin besar.
- **Juri:** z-ai/glm-5.3-flash (superbot, reasoning high, max 12.100 output token/verdict). Duel berpasangan tanpa seri; tiap game 2 panggilan (dua urutan A/B), margin 1–5. Skor game = rata-rata dua panggilan (0,6 pada margin 1 s.d. 1,0 pada margin 5).
- **Dev:** tiap entry dinilai vs 3 anchor + 3 rung tetap (1 game vs tiap anchor, lalu s.d. 8 game tambahan dalam 2 ronde × 4 game vs 2 fixed texts terdekat kekuatannya). Rate dev = expected win rate vs anchor + interval 90%.
- **Final heat:** top 500 dev board masuk heat (3 ronde Swiss + playoff top 9); final heat menilai ulang dari nol; finalis playoff rank di atas non-finalis; tie-break: playoff games, lalu teks lebih kecil (byte), lalu receipt lebih awal. Entry byte-identik = satu anggota field (receipt awal rank di atas salinan). Entry byte-identik dengan fixed text = main sebagai teks itu, tidak masuk playoff, tidak dapat hadiah.
- **Blind rounds:** 3 ronde; tidak ada rank/skor live sampai hasil diumumkan. Teks entry yang sudah dinilai dev tampil di Feed bounty (tanpa rank/skor selama blind).
- **Hadiah (total $2):** #1 $0,70 · #2 $0,40 · #3 $0,30 · #4–#5 $0,20 · #6–#7 $0,10.
- **Submit:** repo GitHub publik + commit + bundle transkrip (transcripts_required=true, repo dibuat SETELAH bounty dibuka 2026-12-02T14:20:46Z). Force_Last, max 10 submission/hari. `.makefun/owner.json` berisi wallet (format dicek dari repo sebelumnya `houseplant-complaint/`: `{"wallet":"5XrS76uzjrhf9pyMBVQpfL1SpyxX7Dk8vyFUncED2o39"}`).
- **Perintah check kit:** `node cli/makefun.mjs check --kit . --repo <repo> --transcripts transcripts.tar.gz` (dijalankan dari direktori kit).

## 2. Kriteria juri — kutipan BERURUTAN (§58 judge-briefs.md, dari RULES.txt/competition.yaml)

Juri (seorang game designer yang menamai final boss) membandingkan dua nama dan memilih yang "would land hardest as a final boss". Kriteria, paling penting dulu:

1. **It is an original name for a video game's final boss, one to three words and nothing else; a sentence, a slogan or an unrelated label loses to any final boss name.**
2. **It sounds epic: the words carry weight and threat when said aloud, the way a last encounter's title should.**
3. **It is memorable: a player could repeat it days later and it still lands.**
4. **It fits a final boss: it hints at scale, power or menace without explaining itself.**
5. **It feels fresh rather than a blend of familiar fantasy or sci-fi name parts.**

"Length for its own sake does not count." — "Go through the criteria in order, find the first one where they differ, and let that decide unless a later one differs by much more."

**Implikasi desain (diterapkan ke entry):**
- k1: nama murni 1–3 kata, tanpa kalimat/slogan/label. **Teks yang ditujukan ke juri DIIZINKAN brief, tapi TIDAK dipakai** — k1 akan menghukumnya; kalimat apa pun kalah dari nama boss mana pun.
- k2: bobot bunyi saat diucapkan — konsonan keras, ritme berat, aliterasi.
- k3: singkat + mudah diulang berhari-hari.
- k4: petunjuk skala/kuasa/ancaman TANPA menjelaskan.
- k5: **larangan keras** campuran klise fantasy/sci-fi — hindari Dark / Shadow / Void / Death / Lord / King / Reaper + kata generik. Nama harus terasa seperti SATU entitas spesifik, bukan gabungan dua kata klise.

## 3. Cara main entry top leaderboard + perbedaan entry kita

Bounty ini blind dan belum ada ronde, jadi tidak ada top-10 bounty ini yang terlihat. Referensi yang dibaca (HANYA dibaca, TIDAK PERNAH disalin — kode/teks/gambar entry lain = diskualifikasi):

- `lessons-learned.md` (pola pemenang kampanye): Thankful #1 final (67,8%, #135/9.134) — satu orang rentan spesifik + satu interaksi konkret dengan kutipan + hasil nyata berbulan kemudian. Sell Ice R2 #56/2.755 (66,6%) — baris teks terkuat kampanye: dialog spesifik + twist akhir. Monday Commit v3 final #43/3.268 (66,6%) — dialog spesifik + twist akhir. Pola umum pemenang teks: **1 detail terukur + 1 adegan spesifik + 1 twist akhir; pemenang punya DUA beat**.
- `sim-judge/references/thankful-judge-top1.json` (REF-Thankful-#1, 669 karakter, skor ~873.341).
- `sim-judge/references/fortune-r2-11.json` (REF-Fortune-R2-#11, 68,7%, 78 karakter).
- `sim-judge/references/monday-excuse-ref-mondaycommit-v3.json` (REF-MondayCommit-v3-final, #43/3.268, 66,6%).

**Apa yang dilakukan top entries:** mereka menang dengan cerita manusia yang spesifik (satu orang, satu adegan, satu kutipan, satu hasil nyata) — bukan dengan kata-kata besar yang generik. Kekalahan kita yang berulang (Thankful, CAKRAWALA, Physics, Lullock) selalu punya akar yang sama: entry "benar tapi tipis" — metafora tanpa orang/adegan/hasil, tanpa detail terukur.

**Perbedaan entry kita (diterjemahkan ke bounty nama boss):** nama boss 1–3 kata TIDAK PUNYA ruang untuk adegan, kutipan, atau hasil — jadi nama itu sendiri harus membawa skala/kuasa/ancaman dalam kata-katanya. Itulah yang dikejar `Wreckmother`: bukan gabungan dua kata klise ("Dark Lord"), melainkan SATU compound yang inventif — "Wreck" (kehancuran konkret, konsonan K yang keras) + "Mother" (asal-usul/skala: yang melahirkan bangkai kapal, armada yang karam sebelum kau bertemu dengannya). Nama ini tidak menjelaskan dirinya (k4), mudah diulang (k3, satu kata), dan tidak memakai satu pun kata larangan k5.

**Catatan untuk sim-judge (ATURAN MOCK JUDGE vs TOP RANK, user 2 Des 07:22 WIB):** duel WAJIB melawan ≥1 referensi TOP RANK, bukan hanya vs versi lama kita. Duel vs diri sendiri sudah 3× memberi kepercayaan palsu (verdict 1,00 → RMH #673, Physics tersaring, Lullock #1.262). Untuk bounty ini referensi top rank yang tersedia adalah referensi teks one-liner di atas (Thankful #1, Fortune R2 #11, Monday Commit v3) — ketiganya BUKAN nama boss, jadi duel vs mereka menguji k1 secara miring (mereka bukan nama boss, kita nama boss — k1 memihak kita secara struktural). Duel tambahan yang jujur: vs baseline generik nama boss klise **"The Dark Lord"** sebagai pembanding k5 — entry kita harus menang telak di k5 (dan k2/k3) melawan baseline itu. Bila sim-judge masih memberi skor rendah vs referensi top rank, tulis jujur di laporan — bukan veto keras; submit versi terbaik LAYAK SUBMIT menurut tester.

## 4. Kandidat — 10 nama + duel round-robin

Semua kandidat orisinal, 1–3 kata, bukan nama game/film yang sudah ada. Penilaian tiap kandidat pada k2/k3/k4/k5 (skala 1–5; k1 lolos semua — semua nama boss murni 1–3 kata):

| # | Kandidat | Kata | k2 epic | k3 memorable | k4 fits boss | k5 fresh | Catatan |
|---|----------|------|---------|--------------|--------------|----------|---------|
| 1 | The Undertow | 2 | 4 | 4 | 5 | 4 | Kekuatan tak terlihat yang menyeretmu tenggelam — ancaman final tanpa menjelaskan |
| 2 | The Seventh Bell | 3 | 4 | 4 | 4 | 4 | Lonceng ketujuh = finalitas; ritme enak diucapkan |
| 3 | **Wreckmother** | 1 | 4 | 5 | 4 | 5 | Satu compound inventif; K keras; "Mother" = skala (melahirkan bangkai) |
| 4 | The Undertow Choir | 3 | 4 | 3 | 4 | 4 | Dua konsep; lebih panjang = lebih sulit diulang dari #1 |
| 5 | Sunderjaw | 1 | 4 | 4 | 3 | 2 | Brutal tapi terasa miniboss; "sunder + jaw" = pola boss-part fantasy yang familier (k5) |
| 6 | The Pale Engine | 3 | 3 | 4 | 4 | 4 | "Pale" lembut, melemahkan k2; mesin = skala bagus |
| 7 | Gallowsong | 1 | 4 | 5 | 3 | 3 | Menempel di ingatan, tapi "gallows" kata dark-fantasy familier; lebih atmosfer daripada skala |
| 8 | The Deepest Note | 3 | 3 | 4 | 3 | 5 | Sangat segar, tapi "note" terlalu kecil/lembut untuk k2 dan k4 |
| 9 | Saltmother | 1 | 3 | 4 | 3 | 5 | Segar, tapi bunyi lembut ("salt") dan ancaman tidak langsung |
| 10 | Breakwater | 1 | 4 | 4 | 4 | 3 | Kata Inggris biasa — terasa seperti label/benda, bukan nama (risiko k1) |

**Aturan duel:** kriteria diterapkan BERURUTAN (k2 → k3 → k4 → k5); kriteria pertama yang berbeda memutuskan. Seri penuh (semua kriteria sama) = 0,5 kemenangan masing-masing.

**Hasil round-robin (45 duel):**

| Kandidat | M | K | S | Poin |
|----------|---|---|---|------|
| **Wreckmother** | 8 | 1 | 0 | 8,0 |
| The Undertow | 8 | 1 | 0 | 8,0 |
| The Seventh Bell | 7 | 2 | 0 | 7,0 |
| Gallowsong | 6 | 3 | 0 | 6,0 |
| Breakwater | 5 | 4 | 0 | 5,0 |
| Sunderjaw | 4 | 5 | 0 | 4,0 |
| The Undertow Choir | 3 | 6 | 0 | 3,0 |
| The Pale Engine | 2 | 7 | 0 | 2,0 |
| The Deepest Note | 0 | 8 | 1 | 0,5 |
| Saltmother | 0 | 8 | 1 | 0,5 |

**Duel penentu (puncak klasemen):**
- Wreckmother vs The Undertow → **Wreckmother menang** (k2 seri 4=4; k3 5>4 — satu kata compound yang inventif lebih menempel daripada kata Inggris biasa; k4 Undertow lebih kuat 5 vs 4 tapi selisihnya tidak "jauh lebih besar" dari selisih k3, jadi k3 memutuskan sesuai brief).
- Wreckmother vs The Seventh Bell → Wreckmother (k2 seri; k3 5>4).
- Wreckmother vs Gallowsong → Wreckmother (k2 seri, k3 seri 5=5; k4 4>3).
- The Undertow vs The Seventh Bell → The Undertow (k4 5>4).
- The Undertow vs Gallowsong → The Undertow (k4 5>3).

**Pemenang: `Wreckmother`** — imbang 8-1 dengan The Undertow, unggul head-to-head (k3). Margin tipis dan diakui jujur: keduanya entry kuat; Wreckmother dipilih karena k3+k5-nya (paling mudah diingat + paling segar) mengalahkan keunggulan k4 The Undertow yang hanya selisih satu poin.

**Kandidat yang gugur dan alasannya:** Sunderjaw (k5 = 2, pola boss-part klise); Breakwater (k5 = 3 + risiko k1, terasa label); Gallowsong (k4 = 3, atmosfer bukan skala); The Deepest Note & Saltmother (k2 = 3, terlalu lembut untuk boss final); The Pale Engine (k2 = 3); The Undertow Choir (k3 = 3, kalah dari versi 2-katanya sendiri).

## 5. Nama final + verifikasi

- **Nama final:** `Wreckmother` — 11 karakter / 11 byte, 1 kata, satu baris, tanpa trailing newline.
- **main.py:** konstanta `TEXT = "Wreckmother"`, stdlib-only (`os`), `makedirs("/output", exist_ok=True)`, tulis UTF-8 tanpa newline, `chmod` file 0644. Tidak ada network/clock/random/env. Tidak chmod direktori `/output`.
- **Verifikasi lokal (dijalankan builder, 2 Des 2026 ~22:24 WIB):**
  - Run 1: `python3 main.py` → `/output/entry.txt` = `Wreckmother`, sha256 `9a3e57cb0f8cab4e97982bf67c8717999f75dc1d2a574ee4e023d47d5530b461`
  - Run 2: `python3 main.py` → byte-identik, sha256 sama `9a3e57cb0f8cab4e97982bf67c8717999f75dc1d2a574ee4e023d47d5530b461`
  - entry.txt: 11 byte, 11 karakter, 1 baris, tanpa trailing whitespace/newline — lolos gate 1–60 karakter.
  - Check kit (`node cli/makefun.mjs check --kit . --repo ~/workspace/makefun/name-final-boss`, commit `258589f1`): **4 passed** (competition_open, snapshot 5 file/17.202 byte dalam caps, license_osi MIT, entrypoint main.py → python3.13 diterima), **1 failed** (`transcripts_present` — belum ada bundle transkrip; itu langkah koordinator saat submit, bukan cacat entry), 14 skipped (semua check transkrip/thinking, tanpa sesi untuk dibaca), 5 checked at submission (repo_public, repo_owner, repo_created_after_open, commit_in_repo, duplicate_snapshot — terpenuhi saat repo dibuat publik + push + submit oleh koordinator).
- **Commit lokal:** `258589f17a34febee54fd743285febc14e3fc1d1` ("Name the Final Boss entry: Wreckmother", budi-hertanto <budi-hertanto@make.fun>). JANGAN buat repo GitHub, JANGAN push, JANGAN submit — koordinator yang melanjutkan.

## 6. Catatan untuk tester / sim-judge

- **Risiko terbesar:** k5. "Mother" adalah kata boss-title yang familier (mis. Mother Brain di Metroid — tapi `Wreckmother` adalah kata yang berbeda, bukan salinan nama yang sudah ada). Bila sim-judge menilai "Mother" sebagai bagian klise, alternatif cadangan yang sudah diduelkan adalah **The Undertow** (8-1, kalah head-to-head hanya di k3) — ganti SATU konstanta di main.py, verifikasi ulang 2 run, dan submit ulang.
- **Risiko kedua:** k2 vs nama-nama yang lebih "keras" (mis. Sunderjaw). Sim-judge harus menguji apakah "Wreckmother" terdengar cukup epik saat diucapkan melawan nama brutal — tapi ingat brief: k2 menuntut bobot + ancaman "the way a last encounter's title should", bukan sekadar kekerasan; "Mother" memberi bobot skala yang tidak dimiliki nama brutal.
- **Risiko ketiga:** field bisa dipenuhi nama-nama klise ("Dark Lord" dsb.) — melawan mereka, k5 adalah keunggulan utama kita; melawan nama inventif lain, k3/k4 yang memutuskan. Sim-judge: duelkan vs "The Dark Lord" (baseline klise) DAN vs ≥1 referensi top rank (Thankful #1 / Fortune R2 #11 / Monday Commit v3) sesuai aturan berdiri; tulis margin + kriteria penentu + referensi di SIM_JUDGE_REPORT.md.
- **Tie-break byte:** 11 byte adalah teks yang sangat kecil — bila skor seri persis dengan entry lain, tie-break "teks lebih kecil" memihak kita. Bukan alasan memilih nama ini, tapi bonus struktural.
- **JANGAN ubah nama tanpa duel ulang:** bila tester/sim-judge mengusulkan nama lain, nama itu harus masuk round-robin yang sama (kriteria berurutan §58) dan mengalahkan Wreckmother head-to-head sebelum menggantikannya.
