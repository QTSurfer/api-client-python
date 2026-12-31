from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="FundingByCurrency")


@_attrs_define
class FundingByCurrency:
    """Funds by quote currency, in place of one number. Each key is a quote currency and its value the
    amount, in that currency, for what is quoted in it: `{"SOL": 10, "WETH": 0.5}` gives 10 SOL to
    what is quoted in SOL and 0.5 WETH to what is quoted in WETH. Nothing is converted. Currencies
    are matched whatever their case; naming one twice is refused.

        Example:
            {'SOL': 10, 'WETH': 0.5}

    """

    additional_properties: dict[str, float] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        funding_by_currency = cls()

        funding_by_currency.additional_properties = d
        return funding_by_currency

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> float:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: float) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
