# STATUS — u-bryanphan-pump-fun-6h-paper-sprint-dec-16-46375911

Pump.fun 6H Paper Sprint (Dec 16): Free Entry, Top 10 Paid — $2 USDC,
top 10 paid (1st $0.62). Entries close 2026-12-18T06:50:00Z
(18 Des 13:50 WIB). Max submit harian (max_per_day): 5.
Harness: pumpfun-replay/v2. Entry fee: none (gratis).
handed_over_places: "none" (bundle required, not strict recording).

## Strategi

Sniper deterministik (main.py ditulis segar di sesi builder ini,
1x write + banyak edit revisi parameter lewat grid grade-local):
tidak pernah beli di create slot; tunggu launch settle (age 7–90
slot), beli sekali hanya bila tape bersih — tepat 2 distinct buyer
non-creator, net flow >= 0, creator belum jual, creator buy <= 1 SOL,
tidak ada single sell > 20% reserves, runup <= 3x dari create, real
reserves 1.0–30 SOL. Stake 0.1 SOL/koin dibatasi size cap (1% real
reserve), minimum 0.01 SOL, tidak pernah tambah posisi. Exit seluruh
posisi pada pertama dari: TP +8%, SL −4%, time stop 12 slot, atau
creator sell. Murni fungsi hello + batches: tanpa clock, random,
network, atau model call.

Grid grade-local terukur di sesi ini (net PnL dev SOL):
age5/TP8/SL4/time12/min-real1.1 −0.03398 (24 koin);
TP12/SL6 −0.03384; time6 −0.04182; time25 −0.03452;
min-real1.2 −0.03312 (22); buyers=3 −0.06842 (37);
age2 −0.08090 (33); age10 −0.02746 (20, guardrail pas);
age8 −0.00158 (22); age8/min-real1.0 −0.00446 (28);
age8/TP6/SL3 −0.00158 (identik); age8/time18 +0.00141 (22);
age8/time22 +0.00141; age8/time15 +0.00190;
age7/time15 +0.00780 (24); age6/time15 −0.02999 (24);
age7/time12/min-real1.1 +0.00791 (24);
age7/time12/min-real1.0 +0.00504 (30, DIPILIH: margin guardrail
30 vs ambang 20 lebih aman untuk window forward, PnL tetap positif);
age7/time15/min-real1.0 +0.00493 (30).

## Uji lokal — grade-local final (kit segar, --driver process, --worktree)

Kit segar di kit/ (di luar git, .gitignore; git ls-files diverifikasi
tidak memuat kit/ sebelum commit). Dataset dev src-calib, 128058
events. Bot digrade dari salinan /tmp/bot16 (main.py +
vendor/makefun_bot.py saja). Python lokal 3.12 disymlink sebagai
python3.13 untuk process driver (grader server Python 3.13.17; kode
stdlib kompatibel).

- net PnL: **+0.005038570 SOL** (return 0.000504, 90% interval
  −0.0446 .. +0.0694 SOL) — POSITIF, di atas hold-cash
- fills: 59, coins: 30, round trips >= 0.01 SOL: 30 (>= 20, TERPENUHI)
- win rate: 0.10, max drawdown: 0.001760714 (TERPENUHI)
- fees: 0.020024341 SOL curve + 0.006510 SOL tx; 1 rejected, 2 failed
- net PnL di 2x fees: −0.021392 SOL
- top 3 coins: 100% gains; tanpa mereka net −0.04 SOL (konsentrasi
  khas sniper; dicatat apa adanya)
- action_log_sha256: 46325d99efee4929801195a4411ed5e86907ca0d87cf3883c5731900f57afb55
- result_sha256 lokal: 0f760daf9ef900908c4a7f2a2f2a7b227184ae7ad2a3883fc5b55aece8c9932f
  (node lokal v24 vs grader v26 — hanya memengaruhi hash, bukan skor)
- L1 regrade reproduced byte for byte; guardrails met.

## Repo / bundle

- Commit kode: be2f041a47e3ea67843f498df5aa46b593db9013 (7 file,
  tanpa kit/ — git ls-files terverifikasi). Repo publik:
  https://github.com/rismzz/u-bryanphan-pump-fun-6h-paper-sprint-dec-16-46375911
  About terverifikasi via gh repo view: description terisi, homepage
  https://make.fun/bounty/u-bryanphan-pump-fun-6h-paper-sprint-dec-16-46375911,
  topics growth + makefun.
- Bundle: ~/workspace/makefun/entries/u-bryanphan-pump-fun-6h-paper-sprint-dec-16-46375911-bundle.tar.gz
  (132296 byte, sha256 87d3b5a7b9bfa2e9e0b4d30e3998a47420cf15a745425a73dcf362e108523484;
  --parent-session main chat DITOLAK kit — koordinator bukan spawn
  main chat — jadi pola remedy: --no-discover --session builder
  202e59de-e5e9-46ee-bddf-ed7a38e3b0ad --prompt-origin other
  --prompt-via "main Muse chat (scheduled makefun-bounty-watch
  coordinator)" --prompt-file --harness muse-app --provider meta
  --model muse-spark-1.3 --effort default --mcp none
  --system-prompt uploaded; 0 usage rows).
- Kit check @1d4b14d9: 15 passed, 1 failed, 4 skipped, 5 at submission.
  FAIL hanya thinking_priced (0 usage rows — agen utama re-bundle
  --muse-usage). Pass termasuk transcripts_run_record,
  thinking_reproduces 83.6% (200/239), thinking_revised,
  thinking_own_work, repo_readme, license_osi, entrypoint.

## Status

SIAP SUBMIT — menunggu agen utama.
Builder TIDAK submit.
