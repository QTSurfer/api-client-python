from enum import Enum


class LivePaperRunsSummaryGroupBy(str, Enum):
    INSTRUMENT = "instrument"
    RUN = "run"
    STRATEGY = "strategy"

    def __str__(self) -> str:
        return str(self.value)
