from enum import Enum


class LivePaperRunAccountAccountMode(str, Enum):
    CURRENCY = "currency"
    INSTRUMENT = "instrument"

    def __str__(self) -> str:
        return str(self.value)
