import time


class DecoyRouter:
    """Silently flags anomalous IPs and logs their trapped payloads in Layer 03."""

    def __init__(self):
        self.decoy_ips: dict[str, dict] = {}
        self.captured_logs: list[dict] = []

    def flag_ip(self, ip: str, target: str, attack_type: str, anomaly_score: float):
        if ip not in self.decoy_ips:
            self.decoy_ips[ip] = {
                "ip": ip,
                "first_seen": round(time.time(), 2),
                "target": target,
                "attack_type": attack_type,
                "peak_score": anomaly_score,
                "hits_trapped": 0,
            }
        else:
            self.decoy_ips[ip]["peak_score"] = max(
                self.decoy_ips[ip]["peak_score"], anomaly_score
            )

    def is_trapped(self, ip: str) -> bool:
        return ip in self.decoy_ips

    def log_decoy_hit(self, ip: str, target: str, payload: str = ""):
        if ip in self.decoy_ips:
            self.decoy_ips[ip]["hits_trapped"] += 1
        entry = {
            "timestamp": round(time.time(), 2),
            "ip": ip,
            "mirror_target": target,
            "payload": payload or "simulated_probe",
            "response": "200 OK (MIRROR_DECOY)",
        }
        self.captured_logs.append(entry)
        if len(self.captured_logs) > 200:
            self.captured_logs.pop(0)
        return entry