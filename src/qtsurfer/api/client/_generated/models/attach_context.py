from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AttachContext")


@_attrs_define
class AttachContext:
    """Text the strategy reads in `onAttach`, as it reads the `data` of a notice in a live run: a
    flat map of text to text. In a backtest or a sweep the strategy gets it from the request,
    through the same accessors as live: `getData`, `hasData`, `getDataCount` and `getDataKey`
    of the `StrategyContext` it is given in Java, and `$context` in QTScript. Without it they
    answer `""`, `false` and `0`, as they did before this field existed.

    Up to 32 entries. Each key is lower case, starts with a letter and is made of letters,
    digits and `_`, with parts separated by `.` (`risk.score`), up to 64 characters. Each value
    is a string of 1 to 256 characters with no control characters, so a number is sent as text
    (`"72"`), and what it means is for the strategy to parse. Anything else is `400`, and the
    message says which limit it broke. They are the limits of a notice's `data`.

    `{}` and `null` are the same as leaving the field out: no change to the job or sweep, and
    nothing echoed. The other fields of the strategy's context (`getId`, `getExchange`,
    `getSegment`, the instrument) are what a backtest gives it today; this field adds to them
    and replaces none.

    """

    additional_properties: dict[str, str] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        attach_context = cls()

        attach_context.additional_properties = d
        return attach_context

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> str:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: str) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
