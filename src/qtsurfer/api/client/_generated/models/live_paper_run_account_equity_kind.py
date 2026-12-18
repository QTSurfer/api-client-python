from enum import Enum


class LivePaperRunAccountEquityKind(str, Enum):
    EQUITY = "equity"
    MARK = "mark"

    def __str__(self) -> str:
        return str(self.value)
