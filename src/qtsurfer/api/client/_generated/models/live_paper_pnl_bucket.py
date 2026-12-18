from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="LivePaperPnlBucket")


@_attrs_define
class LivePaperPnlBucket:
    """
    Attributes:
        from_ms (int):
        realised_pnl (float):
        closed_trades (int):
        wins (int):
        losses (int):
        total_pnl_at_end (float): The total PnL at the interval's end, open positions as they were marked then.
    """

    from_ms: int
    realised_pnl: float
    closed_trades: int
    wins: int
    losses: int
    total_pnl_at_end: float
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from_ms = self.from_ms

        realised_pnl = self.realised_pnl

        closed_trades = self.closed_trades

        wins = self.wins

        losses = self.losses

        total_pnl_at_end = self.total_pnl_at_end

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "fromMs": from_ms,
                "realisedPnl": realised_pnl,
                "closedTrades": closed_trades,
                "wins": wins,
                "losses": losses,
                "totalPnlAtEnd": total_pnl_at_end,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        from_ms = d.pop("fromMs")

        realised_pnl = d.pop("realisedPnl")

        closed_trades = d.pop("closedTrades")

        wins = d.pop("wins")

        losses = d.pop("losses")

        total_pnl_at_end = d.pop("totalPnlAtEnd")

        live_paper_pnl_bucket = cls(
            from_ms=from_ms,
            realised_pnl=realised_pnl,
            closed_trades=closed_trades,
            wins=wins,
            losses=losses,
            total_pnl_at_end=total_pnl_at_end,
        )

        live_paper_pnl_bucket.additional_properties = d
        return live_paper_pnl_bucket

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
