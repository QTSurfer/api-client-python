from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="LivePaperUnfunded")


@_attrs_define
class LivePaperUnfunded:
    """
    Attributes:
        instrument (str):  Example: WETH/USDG.
        currency (str): The currency it is quoted in, which has no amount. Example: USDG.
        since_ms (int): Market time (epoch ms) of the first `BUY` or `SELL` hint left out.
    """

    instrument: str
    currency: str
    since_ms: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        instrument = self.instrument

        currency = self.currency

        since_ms = self.since_ms

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "instrument": instrument,
                "currency": currency,
                "sinceMs": since_ms,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        instrument = d.pop("instrument")

        currency = d.pop("currency")

        since_ms = d.pop("sinceMs")

        live_paper_unfunded = cls(
            instrument=instrument,
            currency=currency,
            since_ms=since_ms,
        )

        live_paper_unfunded.additional_properties = d
        return live_paper_unfunded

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
