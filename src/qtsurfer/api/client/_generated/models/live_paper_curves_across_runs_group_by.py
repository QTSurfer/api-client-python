from enum import Enum


class LivePaperCurvesAcrossRunsGroupBy(str, Enum):
    ACCOUNT = "account"
    CURRENCY = "currency"

    def __str__(self) -> str:
        return str(self.value)
