# RvFTM results (H100 runs)

100-epoch reruns for the RvFTM paper (Reservoir Fuzzy-Pattern Tsetlin Machine). Private, not for distribution.

## Contents

- `round1_seed1_and_seeds23/`: all models of the paper on 20 datasets, seeds 1-3, 100 epochs.
  FPTM, RvFTM, RvFTM-H, vanilla TM (pixels, reservoir, doubled clauses), CoTM (pixels, reservoir),
  ridge on states, ridge on bits, logistic regression on bits. Fashion-MNIST clause sweep (20 and 512 clauses per class): seed 1 only.
- `round2/`: recurrence ablation (`norec`: rho = 0; `nomem`: rho = 0, a = 1) and convolutional CoTM on pixel bits
  (2000 clauses, T = 2000, s = 10, 10x10 patches). Seed 1, 100 epochs.

## Files

| File | Content | Tags |
| --- | --- | --- |
| `fptm.csv` | FPTM models | `F100_<ds>_<raw\|res\|hyb>_s<seed>`, sweep `S100_fmnist_<v>_<c20\|c512>_s1` |
| `tm.csv` | TMU models | `V100_` vanilla, `VD100_` doubled clauses, `C100_` CoTM |
| `linear.csv` | linear readouts | `L_<ds>_s<seed>`; several rows per readout (grid + extension), take the row with the highest `val_acc` |
| `round2/r2_fptm.csv` | ablation | `F100r2_<ds>_<norec\|nomem>_s1` |
| `round2/r2_tm.csv` | conv CoTM | `CV100_<ds>_s1` |
| `logs/` | per-epoch CSV of every run, `.pred` files (prediction, label) of the FPTM models, console output, prep logs. Round 2 logs are here too. | |
| `meta/` | reservoir parameters per dataset and seed | |

## Protocol

Each TM model reports the test accuracy at the first epoch with the highest validation accuracy.
Splits, hyperparameters and the reservoir follow the paper unchanged; only the epoch count is 100.

## Hardware and software

2 x AMD EPYC 9534 (2 x 64 cores, 256 threads), shared server. All TMU runs used `TM_PLATFORM=CPU` (one core per job); the GPU was not used.
Julia 1.13.4 (reference FPTM code), TMU 0.7.1, NumPy 1.26.4, SciPy 1.13.1, scikit-learn 1.5.2.

| Run | FPTM jobs x threads | TMU jobs |
| --- | --- | --- |
| Round 1, seed 1 | 16 x 8 | 100 |
| Round 1, seeds 2-3 | 8 x 8 | 64 |
| Round 2 | 12 x 8 | 20 |

## Summary table

    python3 summary.py round1_seed1_and_seeds23 100 <seed>
