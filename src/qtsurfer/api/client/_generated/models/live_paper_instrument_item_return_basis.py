from enum import Enum


class LivePaperInstrumentItemReturnBasis(str, Enum):
    ACCOUNT = "account"
    OWN = "own"

    def __str__(self) -> str:
        return str(self.value)
