# Data source

These four files are a trimmed snapshot of **Epoch AI, "Capabilities & benchmarking"**
(https://epoch.ai/benchmarks), downloaded from https://epoch.ai/data/benchmark_data.zip
on **November 29, 2026**.

| File | Benchmark | Rows |
|---|---|---|
| `gpqa_diamond.csv` | GPQA Diamond (graduate-level science, multiple choice) | 344 |
| `math_level_5.csv` | MATH Level 5 (hardest competition math problems) | 108 |
| `otis_mock_aime_2024_2025.csv` | OTIS Mock AIME 2024-2025 (math olympiad style) | 322 |
| `swe_bench_verified.csv` | SWE-bench Verified (real GitHub coding issues) | 35 |

**Columns kept:** `model_version`, `score` (Epoch's "Best score (across scorers)", 0 to 1),
`stderr`, `release_date`, `organization`, `training_compute_flop`. Values are rounded to
4 significant digits. Rows without a score are dropped.

**License:** Epoch AI's data is free to use, distribute, and reproduce provided the source and
authors are credited, under the Creative Commons Attribution license (CC BY 4.0).

**Citation:** Epoch AI, 'Capabilities & benchmarking'. Published online at epoch.ai.
Retrieved from https://epoch.ai/benchmarks [online resource].

To refresh: `python scripts/fetch_epoch_data.py`.
