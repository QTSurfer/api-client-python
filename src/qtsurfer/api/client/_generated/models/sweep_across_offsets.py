from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SweepAcrossOffsets")


@_attrs_define
class SweepAcrossOffsets:
    """What one parameter vector did across the offsets it has a result for. The offsets of a sweep read the same data from
    different moments, so `totalPnlPct` is a figure to compare vectors with, not the return of a portfolio.

        Attributes:
            entries (int): The offsets where it closed at least one trade and its run did not abort.
            wins (int): The entries with a `pnlPct` above zero.
            total_pnl_pct (float): The sum of the `pnlPct` of the entries.
            win_rate (float | Unset): `wins` over `entries`. Absent when there is no entry. It is not the `winRate` of a
                row, which is the share of one run's trades that won.
            profit_ratio (float | Unset): The sum of the `pnlPct` of the entries that gained over the absolute value of the
                sum of those that lost. Absent when no entry lost, which ranks as the highest value, and when there is no entry.
    """

    entries: int
    wins: int
    total_pnl_pct: float
    win_rate: float | Unset = UNSET
    profit_ratio: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        entries = self.entries

        wins = self.wins

        total_pnl_pct = self.total_pnl_pct

        win_rate = self.win_rate

        profit_ratio = self.profit_ratio

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "entries": entries,
                "wins": wins,
                "totalPnlPct": total_pnl_pct,
            }
        )
        if win_rate is not UNSET:
            field_dict["winRate"] = win_rate
        if profit_ratio is not UNSET:
            field_dict["profitRatio"] = profit_ratio

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        entries = d.pop("entries")

        wins = d.pop("wins")

        total_pnl_pct = d.pop("totalPnlPct")

        win_rate = d.pop("winRate", UNSET)

        profit_ratio = d.pop("profitRatio", UNSET)

        sweep_across_offsets = cls(
            entries=entries,
            wins=wins,
            total_pnl_pct=total_pnl_pct,
            win_rate=win_rate,
            profit_ratio=profit_ratio,
        )

        sweep_across_offsets.additional_properties = d
        return sweep_across_offsets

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
