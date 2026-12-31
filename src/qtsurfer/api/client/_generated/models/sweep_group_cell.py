from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SweepGroupCell")


@_attrs_define
class SweepGroupCell:
    """What one vector did on one dataset, at one offset for a group with `offsets`. `pnl` is in the currency of that
    dataset's instrument and is not added across datasets; `pnlPct` is.

        Attributes:
            dataset_id (str):  Example: ds_3f9a1c2e7b0d4a5f.
            trades (int): Closed trades of the run. A run with none is not an entry.
            entered (bool): Whether this dataset is an entry of the vector: the run did not abort and closed at least one
                trade. It is the rule `entries` of the vector counts by, so the cells with `entered: true` of a vector are its
                `entries`. With `entered: false` the `pnlPct` and `pnl` of the cell are not a gain or a loss of the vector: it
                did not trade on that dataset, or its run aborted.
            pnl_pct (float): Same units as `pnlPct` of a sweep row, percent (0-100 scale).
            pnl (float): Absolute net PnL in the currency of this dataset's instrument.
            aborted (bool): The run aborted, so it is not an entry.
            offset (str | Unset): The offset the run attached at, as `offsets` of the response spells it. Present only for a
                group with `offsets`.
    """

    dataset_id: str
    trades: int
    entered: bool
    pnl_pct: float
    pnl: float
    aborted: bool
    offset: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dataset_id = self.dataset_id

        trades = self.trades

        entered = self.entered

        pnl_pct = self.pnl_pct

        pnl = self.pnl

        aborted = self.aborted

        offset = self.offset

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "datasetId": dataset_id,
                "trades": trades,
                "entered": entered,
                "pnlPct": pnl_pct,
                "pnl": pnl,
                "aborted": aborted,
            }
        )
        if offset is not UNSET:
            field_dict["offset"] = offset

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        dataset_id = d.pop("datasetId")

        trades = d.pop("trades")

        entered = d.pop("entered")

        pnl_pct = d.pop("pnlPct")

        pnl = d.pop("pnl")

        aborted = d.pop("aborted")

        offset = d.pop("offset", UNSET)

        sweep_group_cell = cls(
            dataset_id=dataset_id,
            trades=trades,
            entered=entered,
            pnl_pct=pnl_pct,
            pnl=pnl,
            aborted=aborted,
            offset=offset,
        )

        sweep_group_cell.additional_properties = d
        return sweep_group_cell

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
