from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SweepOffsetAttach")


@_attrs_define
class SweepOffsetAttach:
    """One of the offsets of a sweep submitted with `offsets`: where it attached and, once the sweep has finished, how
    overfit its own runs look.

        Attributes:
            offset (str): The offset, in one spelling (`1h30m` for `90m`, a date-time in UTC).
            attached_at (int | Unset): The instant `offset` resolved to, epoch milliseconds: the first data point the
                strategy saw is the first at or after it. Absent until the data of that offset has been read.
            pbo (float | Unset): Probability of backtest overfitting over the runs of this offset alone, as `pbo` on the
                sweep reads it. Absent while the sweep is still running and where too few runs are there for the statistic to
                mean anything.
            pbo_splits (int | Unset): How many train/test splits the `pbo` figure was averaged over.
    """

    offset: str
    attached_at: int | Unset = UNSET
    pbo: float | Unset = UNSET
    pbo_splits: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        offset = self.offset

        attached_at = self.attached_at

        pbo = self.pbo

        pbo_splits = self.pbo_splits

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "offset": offset,
            }
        )
        if attached_at is not UNSET:
            field_dict["attachedAt"] = attached_at
        if pbo is not UNSET:
            field_dict["pbo"] = pbo
        if pbo_splits is not UNSET:
            field_dict["pboSplits"] = pbo_splits

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        offset = d.pop("offset")

        attached_at = d.pop("attachedAt", UNSET)

        pbo = d.pop("pbo", UNSET)

        pbo_splits = d.pop("pboSplits", UNSET)

        sweep_offset_attach = cls(
            offset=offset,
            attached_at=attached_at,
            pbo=pbo,
            pbo_splits=pbo_splits,
        )

        sweep_offset_attach.additional_properties = d
        return sweep_offset_attach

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
