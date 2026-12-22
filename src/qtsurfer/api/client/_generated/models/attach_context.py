from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="AttachContext")


@_attrs_define
class AttachContext:
    """Data the strategy reads in `onAttach`, as it reads the `data` of a notice in a live run: a
    flat map from a key to a text, a number or a boolean. The strategy always reads text, and
    the result returns text (`AttachContextText`). In a backtest or a sweep the strategy gets it from the request,
    through the same accessors as live: `getData`, `hasData`, `getDataCount` and `getDataKey`
    of the `StrategyContext` it is given in Java, and `$context` in QTScript. Without it they
    answer `""`, `false` and `0`, as they did before this field existed.

    Up to 32 entries. Each key starts with a letter and is made of letters of either case,
    digits and `_`, with parts separated by `.` (`risk.score`, `delaySec`), up to 64
    characters. A key keeps the case it was sent in, and the strategy finds it by that exact
    text; two keys that differ only in case (`delaySec` and `delaysec`) are `400`. Each value
    is a `NoticeDataValue`. Anything else is `400`, and the message says which limit it broke.
    They are the limits of a notice's `data`.

    `{}` and `null` are the same as leaving the field out: no change to the job or sweep, and
    nothing echoed. The other fields of the strategy's context (`getId`, `getExchange`,
    `getSegment`, the instrument) are what a backtest gives it today; this field adds to them
    and replaces none.

    """

    additional_properties: dict[str, bool | float | str] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        attach_context = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():

            def _parse_additional_property(data: object) -> bool | float | str:
                return cast(bool | float | str, data)

            additional_property = _parse_additional_property(prop_dict)

            additional_properties[prop_name] = additional_property

        attach_context.additional_properties = additional_properties
        return attach_context

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> bool | float | str:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: bool | float | str) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
