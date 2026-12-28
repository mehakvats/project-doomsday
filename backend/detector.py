import numpy as np
from sklearn.ensemble import IsolationForest


class AnomalyDetector:
    """Unsupervised IsolationForest trained on normal baseline network traffic."""

    def __init__(self):
        self.model = IsolationForest(
            n_estimators=120,
            contamination=0.05,
            random_state=42,
        )
        self._train_baseline()

    def _train_baseline(self):
        rng = np.random.default_rng(42)
        # Normal traffic features: [pkts_per_sec, unique_ports, failed_logins, error_rate]
        pkts = rng.normal(loc=18, scale=6, size=500).clip(2, 45)
        ports = rng.integers(1, 5, size=500)
        failed = rng.poisson(lam=0.2, size=500).clip(0, 3)
        err_rate = rng.normal(loc=0.03, scale=0.02, size=500).clip(0.0, 0.12)
        X_train = np.column_stack([pkts, ports, failed, err_rate])
        self.model.fit(X_train)

    def score(self, pkts_per_sec: float, unique_ports: int, failed_logins: int, error_rate: float) -> float:
        sample = np.array([[pkts_per_sec, unique_ports, failed_logins, error_rate]])
        raw = self.model.decision_function(sample)[0]
        # Map raw score (~ +0.15 normal, ~ -0.25 extreme anomaly) to 0.0 - 1.0
        normalized = (0.12 - raw) / 0.35
        return round(float(np.clip(normalized, 0.0, 0.99)), 3)


if __name__ == "__main__":
    d = AnomalyDetector()
    print("Normal burst score:", d.score(16, 2, 0, 0.02))
    print("SYN Flood score:   ", d.score(140, 1, 0, 0.85))
    print("Brute-Force score: ", d.score(55, 1, 35, 0.92))
    print("Port Scan score:   ", d.score(45, 42, 0, 0.40))