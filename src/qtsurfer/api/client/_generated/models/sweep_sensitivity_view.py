from enum import Enum


class SweepSensitivityView(str, Enum):
    OFFSET = "offset"
    ROBUST = "robust"

    def __str__(self) -> str:
        return str(self.value)
