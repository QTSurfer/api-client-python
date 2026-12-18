from enum import Enum


class ExecuteSweepResultView(str, Enum):
    OFFSET = "offset"
    ROBUST = "robust"

    def __str__(self) -> str:
        return str(self.value)
