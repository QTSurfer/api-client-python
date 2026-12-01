from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="LiveInstrumentSource")


@_attrs_define
class LiveInstrumentSource:
    """
    Attributes:
        venue_type (str | Unset):
        exchange (str | Unset):
        segment (str | Unset):
        type_ (str | Unset):
    """

    venue_type: str | Unset = UNSET
    exchange: str | Unset = UNSET
    segment: str | Unset = UNSET
    type_: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        venue_type = self.venue_type

        exchange = self.exchange

        segment = self.segment

        type_ = self.type_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if venue_type is not UNSET:
            field_dict["venueType"] = venue_type
        if exchange is not UNSET:
            field_dict["exchange"] = exchange
        if segment is not UNSET:
            field_dict["segment"] = segment
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        venue_type = d.pop("venueType", UNSET)

        exchange = d.pop("exchange", UNSET)

        segment = d.pop("segment", UNSET)

        type_ = d.pop("type", UNSET)

        live_instrument_source = cls(
            venue_type=venue_type,
            exchange=exchange,
            segment=segment,
            type_=type_,
        )

        live_instrument_source.additional_properties = d
        return live_instrument_source

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
