from enum import Enum


class LivePaperInstrumentItemAccount(str, Enum):
    ISOLATED = "isolated"
    SHARED = "shared"

    def __str__(self) -> str:
        return str(self.value)
