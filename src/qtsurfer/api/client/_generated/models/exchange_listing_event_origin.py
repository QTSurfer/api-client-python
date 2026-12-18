from enum import Enum


class ExchangeListingEventOrigin(str, Enum):
    DETECTED = "detected"
    HISTORICAL = "historical"

    def __str__(self) -> str:
        return str(self.value)
