from enum import Enum


class BacktestKind(str, Enum):
    BACKTEST = "backtest"
    GROUP = "group"
    SWEEP = "sweep"

    def __str__(self) -> str:
        return str(self.value)
