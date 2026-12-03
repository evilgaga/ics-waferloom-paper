# Batch8: outer-product versus row-form tiles on CS-3

The 12-package batch finished on 2026-12-03 at 08:41:46 UTC: **7 hardware correctness passes and 5 compilation failures**. This is one device measurement per passing package, without repeat statistics.

| Kernel | Row cycles | Outer cycles | Row / outer |
|---|---:|---:|---:|
| Single-PE GEMM, N=8 | 2,954 | Compile failure | — |
| Single-PE Cholesky, N=16, block size 8 | 12,297 | Compile failure | — |
| 8×8 PE GEMM, N=64 | 25,274 | Compile failure | — |
| 8×8 PE Cholesky, N=64 | 66,369 | Compile failure | — |
| 8×8 PE Cholesky, N=128 | 196,386 | Compile failure | — |
| 8×8 PE role LU, N=128 | 240,628 | 196,978 | **1.222×** |

Cycles are the maximum measured device cycles across PEs, excluding host transfers and queue/compilation time. LU's outer form reduces cycles by 18.14%; both forms pass numerical validation. The other five outer packages fail compilation because the generated DSD references an undeclared `tile_tmp`; they provide no hardware timing or speedup evidence. No kernel fixes were applied to this batch.

## Configuration and validation

- WSE-3 hardware, appliance client SDK 2.10.0, `simulator=False`. Compiler options are retained in `evidence.json`. The client was run with `disable_version_check=True`; logs warn that client/server semantic versions differ (1.14.0 versus 1.20.2).
- Each outer/row pair uses identical input data and semantically identical expected-store JSON. Package sources were frozen before execution and checked against SHA-256 hashes.
- The host checks all specified expected-store entries, ignoring entries marked `null`, and requires finite values with `abs(actual - expected) <= 1e-4 + 1e-4 * abs(expected)`. Each passing package checks at least one value and reports positive device cycles. The largest observed absolute error is 7.62939453125e-6.
- The timing comparison uses the two LU packages from this batch, rather than historical row measurements. Model estimates are excluded from the result table and CSV.

## Evidence and limits

`results.csv` records all 12 outcomes, errors and measured cycle extrema. `evidence.json` retains the seven validation records, five compiler diagnostics, configuration, source digests and hashes of the original logs/device outputs.

Full source snapshots, logs, artifacts and device outputs remain in the local experiment directory `compiler1/batch8/results_cs3_20261203T055850Z`. This compact evidence export is not a standalone reproduction bundle. The earlier configuration-blocked and queue-timeout attempts produced no hardware measurements and are excluded here.

Five outer packages still need a generator fix and a new measured run before an outer/row comparison can be made for those kernels.
