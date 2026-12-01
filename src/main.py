"""Generate sample sensor data, detect anomalies, and save a plot."""

import argparse
from math import isfinite
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from detection import detect_anomalies


def positive_threshold(value):
    try:
        threshold = float(value)
    except ValueError:
        threshold = 0.0
    if not isfinite(threshold) or threshold <= 0:
        raise argparse.ArgumentTypeError("must be a finite positive number")
    return threshold


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--threshold", type=positive_threshold, default=2.5,
        help="minimum absolute z-score to flag (default: %(default)s)",
    )
    args = parser.parse_args()

    rng = np.random.default_rng(7)
    readings = rng.normal(loc=20, scale=1.2, size=100)
    readings[[25, 72]] = [26, 14]
    anomaly_indexes = detect_anomalies(readings, threshold=args.threshold)

    plt.figure(figsize=(9, 4))
    plt.plot(readings, color="steelblue", label="Sensor reading")
    plt.scatter(anomaly_indexes, readings[anomaly_indexes], color="crimson",
                label="Anomaly", zorder=3)
    plt.title("Sensor anomaly detection (z-score)")
    plt.xlabel("Reading")
    plt.ylabel("Temperature (°C)")
    plt.legend()
    plt.tight_layout()

    output = Path("anomalies.png")
    plt.savefig(output, dpi=150)
    print(f"Detected {len(anomaly_indexes)} anomalies at indexes: {anomaly_indexes}")
    print(f"Plot saved to {output.resolve()}")


if __name__ == "__main__":
    main()
