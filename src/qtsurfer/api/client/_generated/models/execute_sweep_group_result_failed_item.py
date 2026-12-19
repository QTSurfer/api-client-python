from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ExecuteSweepGroupResultFailedItem")


@_attrs_define
class ExecuteSweepGroupResultFailedItem:
    """
    Attributes:
        dataset_id (str):  Example: ds_8e2b4f19c6a03d7e.
        reason (str): Why that dataset's sweep did not complete, as its `failReason`. Example: Failed to load/configure
            strategy.
    """

    dataset_id: str
    reason: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dataset_id = self.dataset_id

        reason = self.reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "datasetId": dataset_id,
                "reason": reason,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        dataset_id = d.pop("datasetId")

        reason = d.pop("reason")

        execute_sweep_group_result_failed_item = cls(
            dataset_id=dataset_id,
            reason=reason,
        )

        execute_sweep_group_result_failed_item.additional_properties = d
        return execute_sweep_group_result_failed_item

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
