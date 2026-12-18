from enum import Enum


class ExchangeListingEventKind(str, Enum):
    HALTED = "halted"
    LISTED = "listed"
    REMOVED = "removed"
    RESUMED = "resumed"
    TRADING = "trading"

    def __str__(self) -> str:
        return str(self.value)
