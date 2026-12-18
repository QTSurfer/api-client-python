from enum import Enum


class LivePaperSummaryAccountMode(str, Enum):
    CURRENCY = "currency"
    INSTRUMENT = "instrument"

    def __str__(self) -> str:
        return str(self.value)
