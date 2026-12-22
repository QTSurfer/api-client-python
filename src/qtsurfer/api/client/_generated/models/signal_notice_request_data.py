from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="SignalNoticeRequestData")


@_attrs_define
class SignalNoticeRequestData:
    """Anything else you want subscribers to read with the notice: up to 32 entries, each key starting with a letter
    (letters of either case, digits, `_`, parts separated by `.`, up to 64 characters; the case is kept as sent, and two
    keys that differ only in case are `400`) and each value a text, a number or a boolean, kept and returned as text
    (`NoticeDataValue`). The rules are those of a backtest's `attachContext`. It is shown with the delivery, and the
    strategy of the run the notice feeds reads it in `onAttach` (see the Signals guide).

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
        signal_notice_request_data = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():

            def _parse_additional_property(data: object) -> bool | float | str:
                return cast(bool | float | str, data)

            additional_property = _parse_additional_property(prop_dict)

            additional_properties[prop_name] = additional_property

        signal_notice_request_data.additional_properties = additional_properties
        return signal_notice_request_data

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
