from enum import Enum


class DeclaredPropertyType(str, Enum):
    BOOLEAN = "boolean"
    DOUBLE = "double"
    INT = "int"
    LONG = "long"
    STRING = "string"

    def __str__(self) -> str:
        return str(self.value)
