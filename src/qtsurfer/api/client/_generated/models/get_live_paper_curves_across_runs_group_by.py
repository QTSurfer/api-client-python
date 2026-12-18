from enum import Enum


class GetLivePaperCurvesAcrossRunsGroupBy(str, Enum):
    ACCOUNT = "account"
    CURRENCY = "currency"

    def __str__(self) -> str:
        return str(self.value)
