import random
import time

CORE_NODES = ["auth-srv", "core-db", "api-gw", "cache-node", "log-vault"]
NORMAL_IPS = [
    "10.0.1.14",
    "10.0.1.27",
    "10.0.2.41",
    "10.0.2.88",
    "10.0.3.19",
]


class TrafficSimulator:
    def __init__(self):
        self.active_attack = None
        self.attack_ticks_left = 0
        self.attacker_ip = "192.168.43.99"
        self.target_node = "auth-srv"

    def trigger_attack(self, attack_type: str, target_node: str = None):
        attack_type = attack_type.lower().strip()
        if attack_type not in {"syn_flood", "brute_force", "port_scan"}:
            raise ValueError(f"Unknown attack type: {attack_type}")
        self.active_attack = attack_type
        self.attack_ticks_left = 10  # ~10 live ticks per burst
        self.attacker_ip = f"192.168.43.{random.randint(60, 220)}"
        self.target_node = target_node or random.choice(CORE_NODES)

    def next_event(self) -> dict:
        if self.active_attack and self.attack_ticks_left > 0:
            self.attack_ticks_left -= 1
            attack = self.active_attack

            if attack == "syn_flood":
                event = {
                    "ip": self.attacker_ip,
                    "target": self.target_node,
                    "attack_type": "SYN_FLOOD",
                    "rate": random.randint(110, 185),
                    "unique_ports": random.randint(1, 3),
                    "failed_logins": 0,
                    "error_rate": round(random.uniform(0.75, 0.96), 2),
                }
            elif attack == "brute_force":
                event = {
                    "ip": self.attacker_ip,
                    "target": "auth-srv",
                    "attack_type": "BRUTE_FORCE",
                    "rate": random.randint(45, 78),
                    "unique_ports": 1,
                    "failed_logins": random.randint(25, 60),
                    "error_rate": round(random.uniform(0.88, 0.99), 2),
                }
            else:  # port_scan
                event = {
                    "ip": self.attacker_ip,
                    "target": self.target_node,
                    "attack_type": "PORT_SCAN",
                    "rate": random.randint(38, 65),
                    "unique_ports": random.randint(28, 64),
                    "failed_logins": 0,
                    "error_rate": round(random.uniform(0.35, 0.65), 2),
                }

            if self.attack_ticks_left == 0:
                self.active_attack = None
        else:
            event = {
                "ip": random.choice(NORMAL_IPS),
                "target": random.choice(CORE_NODES),
                "attack_type": "NORMAL",
                "rate": random.randint(10, 26),
                "unique_ports": random.randint(1, 3),
                "failed_logins": random.choice([0, 0, 0, 1]),
                "error_rate": round(random.uniform(0.01, 0.06), 2),
            }

        event["timestamp"] = round(time.time(), 2)
        event["source"] = "simulator"
        return event