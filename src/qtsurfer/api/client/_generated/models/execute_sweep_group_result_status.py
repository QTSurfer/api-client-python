from enum import Enum


class ExecuteSweepGroupResultStatus(str, Enum):
    CANCELLED = "CANCELLED"
    COMPLETED = "COMPLETED"
    PARTIAL = "PARTIAL"
    RUNNING = "RUNNING"

    def __str__(self) -> str:
        return str(self.value)
