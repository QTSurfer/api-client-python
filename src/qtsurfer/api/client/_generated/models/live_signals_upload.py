from enum import Enum


class LiveSignalsUpload(str, Enum):
    DELETED = "Deleted"
    DONE = "Done"
    FAILED = "Failed"
    SKIPPED = "Skipped"

    def __str__(self) -> str:
        return str(self.value)
