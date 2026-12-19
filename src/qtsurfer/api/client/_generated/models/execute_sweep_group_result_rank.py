from enum import Enum


class ExecuteSweepGroupResultRank(str, Enum):
    PROFITRATIO = "profitRatio"
    TOTAL = "total"
    WINRATE = "winRate"

    def __str__(self) -> str:
        return str(self.value)
