from enum import Enum


class LivePaperRunsSummaryGroupsItemAccountMode(str, Enum):
    CURRENCY = "currency"
    INSTRUMENT = "instrument"

    def __str__(self) -> str:
        return str(self.value)
