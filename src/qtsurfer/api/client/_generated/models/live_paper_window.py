from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="LivePaperWindow")


@_attrs_define
class LivePaperWindow:
    """PnL over one window, counted back from the run's `asOfMs`.

    Attributes:
        from_ms (int): Start of the window (market time, epoch ms).
        realised_pnl (float): Realised PnL of the trades closed in the window.
        trades (int): Trades closed in the window.
        total_pnl (float | Unset): The total PnL now minus the total PnL at `fromMs` (an account's equity then minus its
            funding, nothing gained if it had not started; an instrument's realised PnL plus the change of its open
            position's value, as marked then). Absent while there is no value now.
    """

    from_ms: int
    realised_pnl: float
    trades: int
    total_pnl: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from_ms = self.from_ms

        realised_pnl = self.realised_pnl

        trades = self.trades

        total_pnl = self.total_pnl

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "fromMs": from_ms,
                "realisedPnl": realised_pnl,
                "trades": trades,
            }
        )
        if total_pnl is not UNSET:
            field_dict["totalPnl"] = total_pnl

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        from_ms = d.pop("fromMs")

        realised_pnl = d.pop("realisedPnl")

        trades = d.pop("trades")

        total_pnl = d.pop("totalPnl", UNSET)

        live_paper_window = cls(
            from_ms=from_ms,
            realised_pnl=realised_pnl,
            trades=trades,
            total_pnl=total_pnl,
        )

        live_paper_window.additional_properties = d
        return live_paper_window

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
