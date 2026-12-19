from enum import Enum


class GetSweepGroupResultRank(str, Enum):
    PROFITRATIO = "profitRatio"
    TOTAL = "total"
    WINRATE = "winRate"

    def __str__(self) -> str:
        return str(self.value)
