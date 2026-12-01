# Sensor Anomaly Detection

A tiny, reproducible data-science demo: generate synthetic temperature readings, flag outliers with a z-score rule, and save a chart.

## Run

```bash
python -m pip install -r requirements.txt
python src/main.py
```

The script prints anomaly indexes and writes `anomalies.png` in the current directory. Its synthetic data is generated with a fixed random seed, so the result is repeatable.

Use `--threshold` to change the minimum absolute z-score that flags a reading. The default is `2.5`; larger values make detection less sensitive. The value must be finite and greater than zero.

```bash
python src/main.py --threshold 10
```

Use `--output` to save the PNG to a different path. The parent directory must already exist, and an explicit output path will not overwrite an existing file.

```bash
python src/main.py --output temperature-anomalies.png
```

## Test

```bash
python -m unittest discover -s tests -v
```

The detector uses the population standard deviation and flags readings whose absolute z-score meets the configurable threshold. This is a compact demonstration, not a substitute for domain-specific anomaly detection on production sensor data.
