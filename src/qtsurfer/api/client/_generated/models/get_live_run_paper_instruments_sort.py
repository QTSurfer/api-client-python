from enum import Enum


class GetLiveRunPaperInstrumentsSort(str, Enum):
    REALISEDPNL = "realisedPnl"
    RETURNPCT = "returnPct"
    TOTALPNL = "totalPnl"
    TRADES = "trades"
    WINRATE = "winRate"

    def __str__(self) -> str:
        return str(self.value)
