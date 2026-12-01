"""Simple z-score anomaly detection for sensor readings."""

from statistics import mean, pstdev


def detect_anomalies(values, threshold=2.0):
    """Return indexes whose absolute z-score meets the threshold."""
    if len(values) == 0:
        raise ValueError("provide at least one reading")
    if threshold <= 0:
        raise ValueError("threshold must be positive")

    center = mean(values)
    spread = pstdev(values)
    if spread == 0:
        return []
    return [index for index, value in enumerate(values)
            if abs(value - center) / spread >= threshold]
