import unittest

from src.detection import detect_anomalies


class DetectAnomaliesTests(unittest.TestCase):
    def test_flags_extreme_reading_and_preserves_normal_readings(self):
        values = [10.0, 11.0, 9.0, 10.0, 100.0]

        self.assertEqual(detect_anomalies(values, threshold=1.5), [4])

    def test_rejects_empty_values(self):
        with self.assertRaisesRegex(ValueError, "at least one reading"):
            detect_anomalies([])


if __name__ == "__main__":
    unittest.main()
