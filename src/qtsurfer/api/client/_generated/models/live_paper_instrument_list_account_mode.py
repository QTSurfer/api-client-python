from enum import Enum


class LivePaperInstrumentListAccountMode(str, Enum):
    CURRENCY = "currency"
    INSTRUMENT = "instrument"

    def __str__(self) -> str:
        return str(self.value)
