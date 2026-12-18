from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.live_paper_instrument_item_account import LivePaperInstrumentItemAccount
from ..models.live_paper_instrument_item_return_basis import LivePaperInstrumentItemReturnBasis
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.live_paper_instrument_item_open_position import LivePaperInstrumentItemOpenPosition
    from ..models.live_paper_kpi import LivePaperKpi
    from ..models.live_paper_windows import LivePaperWindows


T = TypeVar("T", bound="LivePaperInstrumentItem")


@_attrs_define
class LivePaperInstrumentItem:
    """One instrument, the same shape for a shared account and for an account of its own.

    Attributes:
        instrument (str):  Example: BTC/USDT.
        currency (str):
        account (LivePaperInstrumentItemAccount):
        trades (int):
        wins (int):
        losses (int):
        realised_pnl (float):
        win_rate (float | Unset):
        unrealised_pnl (float | Unset):
        total_pnl (float | Unset):
        return_pct (float | Unset): Realised PnL as a percent (0–100 scale) of `returnBasis`.
        return_basis (LivePaperInstrumentItemReturnBasis | Unset): `account`: the shared account's `initialFunding`;
            `own`: its own account's.
        open_position (LivePaperInstrumentItemOpenPosition | Unset): What it holds now, as in
            `LivePaperInstrument.openPosition`.
        kpi (LivePaperKpi | Unset): The same KPIs a backtest reports, over the trades closed so far. Absent until the
            first closed trade is recorded.
        as_of_ms (int | Unset):
        pnl (LivePaperWindows | Unset): One entry per window asked for with `windows`, by window.
    """

    instrument: str
    currency: str
    account: LivePaperInstrumentItemAccount
    trades: int
    wins: int
    losses: int
    realised_pnl: float
    win_rate: float | Unset = UNSET
    unrealised_pnl: float | Unset = UNSET
    total_pnl: float | Unset = UNSET
    return_pct: float | Unset = UNSET
    return_basis: LivePaperInstrumentItemReturnBasis | Unset = UNSET
    open_position: LivePaperInstrumentItemOpenPosition | Unset = UNSET
    kpi: LivePaperKpi | Unset = UNSET
    as_of_ms: int | Unset = UNSET
    pnl: LivePaperWindows | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        instrument = self.instrument

        currency = self.currency

        account = self.account.value

        trades = self.trades

        wins = self.wins

        losses = self.losses

        realised_pnl = self.realised_pnl

        win_rate = self.win_rate

        unrealised_pnl = self.unrealised_pnl

        total_pnl = self.total_pnl

        return_pct = self.return_pct

        return_basis: str | Unset = UNSET
        if not isinstance(self.return_basis, Unset):
            return_basis = self.return_basis.value

        open_position: dict[str, Any] | Unset = UNSET
        if not isinstance(self.open_position, Unset):
            open_position = self.open_position.to_dict()

        kpi: dict[str, Any] | Unset = UNSET
        if not isinstance(self.kpi, Unset):
            kpi = self.kpi.to_dict()

        as_of_ms = self.as_of_ms

        pnl: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pnl, Unset):
            pnl = self.pnl.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "instrument": instrument,
                "currency": currency,
                "account": account,
                "trades": trades,
                "wins": wins,
                "losses": losses,
                "realisedPnl": realised_pnl,
            }
        )
        if win_rate is not UNSET:
            field_dict["winRate"] = win_rate
        if unrealised_pnl is not UNSET:
            field_dict["unrealisedPnl"] = unrealised_pnl
        if total_pnl is not UNSET:
            field_dict["totalPnl"] = total_pnl
        if return_pct is not UNSET:
            field_dict["returnPct"] = return_pct
        if return_basis is not UNSET:
            field_dict["returnBasis"] = return_basis
        if open_position is not UNSET:
            field_dict["openPosition"] = open_position
        if kpi is not UNSET:
            field_dict["kpi"] = kpi
        if as_of_ms is not UNSET:
            field_dict["asOfMs"] = as_of_ms
        if pnl is not UNSET:
            field_dict["pnl"] = pnl

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.live_paper_instrument_item_open_position import LivePaperInstrumentItemOpenPosition
        from ..models.live_paper_kpi import LivePaperKpi
        from ..models.live_paper_windows import LivePaperWindows

        d = dict(src_dict)
        instrument = d.pop("instrument")

        currency = d.pop("currency")

        account = LivePaperInstrumentItemAccount(d.pop("account"))

        trades = d.pop("trades")

        wins = d.pop("wins")

        losses = d.pop("losses")

        realised_pnl = d.pop("realisedPnl")

        win_rate = d.pop("winRate", UNSET)

        unrealised_pnl = d.pop("unrealisedPnl", UNSET)

        total_pnl = d.pop("totalPnl", UNSET)

        return_pct = d.pop("returnPct", UNSET)

        _return_basis = d.pop("returnBasis", UNSET)
        return_basis: LivePaperInstrumentItemReturnBasis | Unset
        if isinstance(_return_basis, Unset):
            return_basis = UNSET
        else:
            return_basis = LivePaperInstrumentItemReturnBasis(_return_basis)

        _open_position = d.pop("openPosition", UNSET)
        open_position: LivePaperInstrumentItemOpenPosition | Unset
        if isinstance(_open_position, Unset):
            open_position = UNSET
        else:
            open_position = LivePaperInstrumentItemOpenPosition.from_dict(_open_position)

        _kpi = d.pop("kpi", UNSET)
        kpi: LivePaperKpi | Unset
        if isinstance(_kpi, Unset):
            kpi = UNSET
        else:
            kpi = LivePaperKpi.from_dict(_kpi)

        as_of_ms = d.pop("asOfMs", UNSET)

        _pnl = d.pop("pnl", UNSET)
        pnl: LivePaperWindows | Unset
        if isinstance(_pnl, Unset):
            pnl = UNSET
        else:
            pnl = LivePaperWindows.from_dict(_pnl)

        live_paper_instrument_item = cls(
            instrument=instrument,
            currency=currency,
            account=account,
            trades=trades,
            wins=wins,
            losses=losses,
            realised_pnl=realised_pnl,
            win_rate=win_rate,
            unrealised_pnl=unrealised_pnl,
            total_pnl=total_pnl,
            return_pct=return_pct,
            return_basis=return_basis,
            open_position=open_position,
            kpi=kpi,
            as_of_ms=as_of_ms,
            pnl=pnl,
        )

        live_paper_instrument_item.additional_properties = d
        return live_paper_instrument_item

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
