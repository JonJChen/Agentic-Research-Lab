# Synthetic Example Results: Noise and Simple Forecasts

> Measured output, leakage checks, and limitations for `examples/moving_average.py`. Chinese version: [EXAMPLE_RESULTS.md](EXAMPLE_RESULTS.md).

## 1. Experiment Design

The script uses Python's standard library (`random.Random(20261229)`) to generate 240 points around a fixed level: `y[t] = 10 + Normal(0, sigma[t])`, with no trend and independent Gaussian noise:

- **Low-noise regime (`t = 0..119`)**: `sigma = 0.5`, evaluated on `t = 80..119` (40 one-step forecasts).
- **High-noise regime (`t = 120..239`)**: `sigma = 2.0`, evaluated on `t = 200..239` (40 one-step forecasts after an 80-point run-in).
- **Models compared**: trailing 7-point moving average (`moving_average_7`) versus last-value prediction (`naive_last`). Each forecast at index `i` reads only strictly earlier observations (`values[i-1]` or `values[i-7:i]`), excluding `i`.
- **Falsifiable hypothesis & counterexample**: MA(7) achieves lower MAE than last-value in both regimes (falsified if either regime fails). A key counterexample is a series with trends or abrupt level shifts, where a moving average lags behind.

---

## 2. Measured Output (seed = 20261229)

Metrics are Mean Absolute Error (MAE) and Root Mean Squared Error (RMSE); **lower is better**:

| Regime | Model | Eval Points `n` | MAE | RMSE |
| --- | --- | ---: | ---: | ---: |
| `low_sigma_0.5` | `naive_last` | 40 | `0.618418` | `0.787486` |
| `low_sigma_0.5` | `moving_average_7` | 40 | `0.409420` | `0.526629` |
| `high_sigma_2.0` | `naive_last` | 40 | `2.499349` | `3.211622` |
| `high_sigma_2.0` | `moving_average_7` | 40 | `1.867539` | `2.364642` |

In this single fixed-seed sample, MA(7) reduces MAE by `33.8%` (RMSE `-33.1%`) in the low-noise regime and by `25.3%` (RMSE `-26.4%`) in the high-noise regime.

---

## 3. Reproduce Locally & Limitations

Run offline on CPU using only Python 3.9+ standard library:

```powershell
# Windows (PowerShell / CMD)
python .\examples\moving_average.py

# macOS / Linux
python3 examples/moving_average.py
```

> **Scope & Limitations**: Running this script yourself is a personal offline check and **never authorizes team work**. Because this is a single fixed-seed synthetic series with 40 points per regime—no repeated seeds, confidence intervals, or significance tests—it illustrates the workflow only and **does not support general claims on real data or window selection**.
