# CHECK — Agents vs Humans: One Sentence on Who Ships Better Apps

Slug: `u-bryanphan-agents-vs-humans-one-sentence-on-who-ebe18faa`
Hadiah: $2 (10 tempat berbayar, 1st $0.62). Tutup: 13 Des 2026 07:01 WIB.
Gate: `/output/entry.txt` UTF-8, 1–180 karakter, bukan hanya whitespace.
Juri: pairwise, model z-ai/glm-5.3-flash; kriteria berurutan: (1) jawab
langsung siapa + kenapa dengan alasan konkret, (2) tesis tajam/spesifik
bukan hedge, (3) sudut orisinal, (4) punch, (5) bahasa Inggris bersih.

## Analisa kompetitor

- **Blind rounds**: tidak ada leaderboard/rank/score live yang bisa dibaca
  (RULES.txt: ronde berikutnya 11 Des 00:01 UTC; hasil hanya via
  `/rounds` untuk entrant sendiri). Jadi analisa memakai teks entry yang
  terlihat di Feed/profil publik make.fun + pola bounty sejenis.
- **Entry yang sudah terlihat (10 Des, via pencarian web):**
  - @amber-beacon-18 (humans-win): "Humans still ship better everyday
    apps at the end of 2027 because taste is mostly remembered
    embarrassment, and no agent has ever cringed at its own app." —
    terkuat yang terlihat: metafora vivid, tesis jelas.
  - @illyash22 (humans-win): "agents optimise for the click, great apps
    refuse it" — tesis tajam, sisi manusia.
  - @ardiansyah-b (humans-win, 163 karakter): "the prompt metrics miss"
    — sisi manusia, alasan metrik.
  - Beberapa entrant lain (brian186, lomfi, cryptosarau, yoyo, cutexyz)
    sudah masuk tapi teksnya tidak terlihat di hasil pencarian.
- **Pola pemimpin yang harus dikalahkan:** lapangan condong humans-win
  dengan angle taste/rasa (embarrassment, click, metrik). Metafora
  "cringed at its own app" adalah patokan punch saat ini.
- **Pola kemenangan bounty sejenis** ("AI Agents or Humans: One Line —
  Who Earns More by 2027?"): pemenang agents-win dengan mekanisme
  terkuantifikasi (enam manusia sejam vs satu agent enam detik);
  runner-up humans-win soal liability ("only a human can be sued")
  kalah telak 0.85–0.15. Mekanisme konkret yang terukur mengalahkan
  metafora yang bagus sekalipun.
- **Keputusan:** ambil sisi agents-win (sisi yang lebih langka di bounty
  ini) dengan mekanisme terkuantifikasi — "one agent tests a fix on a
  million real users overnight" vs "a human team is still scheduling the
  review meeting". Ini menjawab kriteria 1 (alasan konkret), 2 (tesis
  tegas, tanpa hedge), 3 (sisi + mekanisme yang belum dipakai lawan
  terlihat), dan 4 (kontras rapat review meeting sebagai punch).

## Entry (175 karakter, satu kalimat)

> By the end of 2027 agents ship better everyday apps, because one agent tests a fix on a million real users overnight while a human team is still scheduling the review meeting.

## Tes lokal gaya grader

- Salinan entry read-only (`/tmp/avh-test/entry`), dijalankan sebagai
  `nobody` dari cwd=`/` dua kali ke output yang sama: keduanya exit 0.
- Output byte-identical, sha256
  `bdb4ad60547197e77d5b2a4bb59ce40c2bc35387779e5236bd39389f313a8ce0`,
  175 byte, mode 0644.
- Catatan: `/output` dipakai bersama task lain (file entry.txt sempat
  tertimpa/terhapus antar run oleh proses lain); verifikasi akhir
  dilakukan dengan hash langsung setelah tiap run dalam satu perintah.
- Program deterministik (string konstan, stdlib-only, tanpa input/network).

## File

- `main.py` — program entry (stdlib-only)
- `STRATEGY.md` — alasan pemilihan kalimat
- `README.md` — deskripsi + 3 badge live make.fun
- `LICENSE` — MIT (baris pertama `SPDX-License-Identifier: MIT`)
- `CHECK.md` — file ini
- `.makefun/freshness.json` — beacon drand quicknet, round 34699899
- `.makefun/owner.json` — disalin dari friday-hotfix (owner sama)

## sha256 file kunci

- main.py: `5dec7f6482b2ae7d422fbb1188cdb31ae6d136e1fed3aafc03bdb3084bbd553b`
- STRATEGY.md: `1ede0c084a1889205bcd5fa51fd72ed5dde87d3fc188b4385591f8bfd997c0a8`
- README.md: `ad67d16111902f83df924134e09e3649046c6288c2d900111f2713119da17d29`
- LICENSE: `46f82f23c284650bcfb80bcfb093ecd4692ca9052e505a60659857ac4471d064`
- .makefun/freshness.json: `63b2f6a7a05e33f2e559e48f6d0f414bac87fe1051c37639016788c0ef7cf564`
- .makefun/owner.json: `c7001819384aa9e04a1dd820bf00d8df209fcb611ee0d9a5ad497458e3694e3d`

## Kit check (`node cli/makefun.mjs check --repo <entry-dir> --worktree`)

- 4 passed: competition_open, snapshot (7 file, 10.816 byte), license_osi
  (MIT), entrypoint (main.py, python3.13).
- 1 failed: transcripts_present — diharapkan di tahap builder; transkrip
  dibundel koordinator saat submit.
- 15 skipped (semua cek transkrip + strategy_note + repo_readme +
  committed_secret); 5 checked at submission (repo_public, repo_owner,
  repo_created_after_open, commit_in_repo, duplicate_snapshot).
- thinking_reproduces: skip (tidak ada transkrip yang diberikan ke check).

## File ekstra saat upload (di luar 7 file standar)

Tidak ada — entry hanya butuh file standar (main.py, README.md,
STRATEGY.md, LICENSE, CHECK.md, .makefun/freshness.json,
.makefun/owner.json).
