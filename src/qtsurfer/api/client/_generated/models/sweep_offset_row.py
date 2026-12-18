from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SweepOffsetRow")


@_attrs_define
class SweepOffsetRow:
    """One parameter vector's result at one offset: an element of `byOffset` on an entry of the `robust` view. The figures
    are those of `SweepRunRow`, in the same units; the parameters are the entry's own.

        Attributes:
            offset (str): The offset, in one spelling (`1h30m` for `90m`, a date-time in UTC).
            run_ix (int): The run's index, `offsetIx × gridSize + vectorIx`: the one `order=natural` and `GET
                .../runs/{runIx}/equityCurve` use for it.
            sharpe (float):
            sortino (float):
            pnl (float):
            pnl_pct (float):
            cagr (float):
            max_dd_pct (float):
            trades (int):
            win_rate (float):
            below_trade_floor (bool):
            aborted (bool):
            attached_at (int | Unset): The instant `offset` resolved to, epoch milliseconds. Present once the data of that
                offset has been read.
    """

    offset: str
    run_ix: int
    sharpe: float
    sortino: float
    pnl: float
    pnl_pct: float
    cagr: float
    max_dd_pct: float
    trades: int
    win_rate: float
    below_trade_floor: bool
    aborted: bool
    attached_at: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        offset = self.offset

        run_ix = self.run_ix

        sharpe = self.sharpe

        sortino = self.sortino

        pnl = self.pnl

        pnl_pct = self.pnl_pct

        cagr = self.cagr

        max_dd_pct = self.max_dd_pct

        trades = self.trades

        win_rate = self.win_rate

        below_trade_floor = self.below_trade_floor

        aborted = self.aborted

        attached_at = self.attached_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "offset": offset,
                "runIx": run_ix,
                "sharpe": sharpe,
                "sortino": sortino,
                "pnl": pnl,
                "pnlPct": pnl_pct,
                "cagr": cagr,
                "maxDdPct": max_dd_pct,
                "trades": trades,
                "winRate": win_rate,
                "belowTradeFloor": below_trade_floor,
                "aborted": aborted,
            }
        )
        if attached_at is not UNSET:
            field_dict["attachedAt"] = attached_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        offset = d.pop("offset")

        run_ix = d.pop("runIx")

        sharpe = d.pop("sharpe")

        sortino = d.pop("sortino")

        pnl = d.pop("pnl")

        pnl_pct = d.pop("pnlPct")

        cagr = d.pop("cagr")

        max_dd_pct = d.pop("maxDdPct")

        trades = d.pop("trades")

        win_rate = d.pop("winRate")

        below_trade_floor = d.pop("belowTradeFloor")

        aborted = d.pop("aborted")

        attached_at = d.pop("attachedAt", UNSET)

        sweep_offset_row = cls(
            offset=offset,
            run_ix=run_ix,
            sharpe=sharpe,
            sortino=sortino,
            pnl=pnl,
            pnl_pct=pnl_pct,
            cagr=cagr,
            max_dd_pct=max_dd_pct,
            trades=trades,
            win_rate=win_rate,
            below_trade_floor=below_trade_floor,
            aborted=aborted,
            attached_at=attached_at,
        )

        sweep_offset_row.additional_properties = d
        return sweep_offset_row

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
