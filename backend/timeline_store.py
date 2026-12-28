from collections import deque


class TimelineStore:
    """Append-only ring buffer storing state snapshots for Time-Stone rewind."""

    def __init__(self, maxlen: int = 300):
        self.buffer: deque[dict] = deque(maxlen=maxlen)

    def record(self, snapshot: dict) -> int:
        self.buffer.append(snapshot)
        return len(self.buffer) - 1

    def get_all(self) -> list[dict]:
        return list(self.buffer)

    def get_at(self, index: int) -> dict | None:
        if 0 <= index < len(self.buffer):
            return self.buffer[index]
        return None