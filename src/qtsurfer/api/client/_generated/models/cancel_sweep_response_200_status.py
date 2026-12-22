from enum import Enum


class CancelSweepResponse200Status(str, Enum):
    CANCELLED = "CANCELLED"
    CANCELLING = "cancelling"
    COMPLETED = "COMPLETED"
    PARTIAL = "PARTIAL"

    def __str__(self) -> str:
        return str(self.value)
