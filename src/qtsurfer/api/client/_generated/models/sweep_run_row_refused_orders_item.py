from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SweepRunRowRefusedOrdersItem")


@_attrs_define
class SweepRunRowRefusedOrdersItem:
    """
    Attributes:
        reason (str): The reason the venue gave, such as `VENUE_REJECTED` or `INSUFFICIENT_FUNDS`.
        count (int): How many orders were refused for that reason.
        first_detail (str | Unset): What the venue said about the first of them, for a person to read. Absent when it
            said nothing.
    """

    reason: str
    count: int
    first_detail: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        reason = self.reason

        count = self.count

        first_detail = self.first_detail

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "reason": reason,
                "count": count,
            }
        )
        if first_detail is not UNSET:
            field_dict["firstDetail"] = first_detail

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        reason = d.pop("reason")

        count = d.pop("count")

        first_detail = d.pop("firstDetail", UNSET)

        sweep_run_row_refused_orders_item = cls(
            reason=reason,
            count=count,
            first_detail=first_detail,
        )

        sweep_run_row_refused_orders_item.additional_properties = d
        return sweep_run_row_refused_orders_item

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
