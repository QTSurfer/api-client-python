from enum import Enum


class LiveRunPaperFigureAccountMode(str, Enum):
    CURRENCY = "currency"
    INSTRUMENT = "instrument"

    def __str__(self) -> str:
        return str(self.value)
