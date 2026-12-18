from enum import Enum


class GetLivePaperRunsSummaryGroupBy(str, Enum):
    INSTRUMENT = "instrument"
    RUN = "run"
    STRATEGY = "strategy"

    def __str__(self) -> str:
        return str(self.value)
