# Direction shadow track: the 1,000-hour reading

Hours 2026-10-15T15:00 → 2026-11-26T06:00 UTC: exactly the first 1,000 eligible hours (1,150 available; 0 excluded by the prospective rule). Intervals: 48h circular block bootstrap, 2000 resamples, seed 33; OPTIMISTIC at this size (E025, E033).

**What this reading may conclude (registered 2026-10-15):** first look: integrity, plus every registered measure as points with optimistic intervals; NO verdict of any kind.

## Integrity

- probabilities recomputed from the stored inputs: max difference 6.11e-16
- artefact sha256 in the rows: f04d6e322c24; now f04d6e322c24
- live cross-check mismatches: close 0, category scores 0

## Probabilistic loss (primary: base rate − model, Brier)

| | model | one feature | base rate |
|---|---|---|---|
| Brier | 0.25028 | 0.25055 | 0.25079 |
| log loss | 0.69371 | 0.69425 | 0.69473 |
| Brier skill vs the base rate | +0.00204 | +0.00095 | — |

- **Brier(base) − Brier(model): +0.00051 [-0.00126, +0.00212]** (positive = the model is better)
- Brier(one feature) − Brier(model): +0.00027 [-0.00055, +0.00102]
- Brier(base) − Brier(one feature): +0.00024 [-0.00124, +0.00165]
- log loss, base − model: +0.00102 [-0.00252, +0.00424]

## Discrimination and calibration

- AUC: model +0.516 [+0.491, +0.542], one feature +0.507 [+0.481, +0.534]
- Spearman ρ(p, 1h return): model +0.002 [-0.050, +0.055], one feature -0.012 [-0.067, +0.046]
- model: stated − observed +0.040 [+0.013, +0.071], ECE 0.041, slope +0.53 [-0.06, +1.16]
- accuracy at 0.5 (descriptive): model 0.506, one feature 0.490, majority 0.536

## Economics (descriptive only, never a criterion)

Hours with an entry price: 1,000 (without: 0). Buy-and-hold mean per hour: -0.00005 [-0.00027, +0.00017].

| rule (model) | traded hours | gross per traded hour | net, standard 0.11% | net, discounted 0.085% | net, optimistic 0.02% |
|---|---|---|---|---|---|
| long_flat | 554 | -0.00001 [-0.00033, +0.00037] | -0.00221 [-0.00253, -0.00183] | -0.00171 [-0.00203, -0.00133] | -0.00041 [-0.00073, -0.00003] |
| sign | 1,000 | +0.00005 [-0.00022, +0.00034] | -0.00215 [-0.00242, -0.00186] | -0.00165 [-0.00192, -0.00136] | -0.00035 [-0.00062, -0.00006] |

**No verdict, by registration.**

*Research only. Nothing here changes the BUY/HOLD/SELL signal, move_size_1h_v1, its checkpoints or the holdout, and nothing is combined with the move-size track.*
