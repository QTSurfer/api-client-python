from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.live_paper_total_equity_kind import LivePaperTotalEquityKind
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.live_paper_kpi import LivePaperKpi
    from ..models.live_paper_windows import LivePaperWindows


T = TypeVar("T", bound="LivePaperTotal")


@_attrs_define
class LivePaperTotal:
    """One quote currency's total over the accounts it adds up. Amounts are added; ratios that do not add are given only
    for one shared account (`kpi`). The trade-outcome figures (`grossProfit` to `expectancy`) are computed on the closed
    trades of every account added, the ratios on the sums, never averaged.

        Attributes:
            currency (str):
            accounts (int):
            capital_allocated (float): The accounts' `initialFunding` added.
            equity (float):
            realised_pnl (float):
            trades (int):
            wins (int):
            losses (int):
            open_positions (int):
            open_cost (float):
            unrealised_pnl (float | Unset): Absent while any account has no value.
            total_pnl (float | Unset): Absent while any account has no value.
            partial (bool | Unset): `true` when `unrealisedPnl` and `totalPnl` are absent because an account has no value
                now.
            realised_pnl_pct (float | Unset): `realisedPnl` as a percent of `capitalAllocated` (0–100 scale).
            total_pnl_pct (float | Unset): `totalPnl` as a percent of `capitalAllocated` (0–100 scale).
            win_rate (float | Unset): `wins` over `wins` plus `losses`, a ratio.
            gross_profit (float | Unset): Sum of the PnL of the winning trades (PnL above zero), in the output currency.
            gross_loss (float | Unset): Sum of the PnL of every other trade, as a positive amount. A trade of zero counts as
                a loss of nothing.
            average_win (float | Unset): `grossProfit` over the winning trades. Absent when no trade won.
            average_loss (float | Unset): `grossLoss` over the losing trades, trades of zero included. Absent when no trade
                lost.
            payoff_ratio (float | Unset): `averageWin` over `averageLoss`. Absent when either is absent or `grossLoss` is 0.
            profit_factor (float | Unset): `grossProfit` over `grossLoss`; 0 when every trade lost. Absent when `grossLoss`
                is 0 (nothing was lost).
            expectancy (float | Unset): Average PnL per trade: `grossProfit` minus `grossLoss`, over the trades. Absent when
                there is no trade.
            as_of_ms (int | Unset): Market time of the latest trade or mark of the accounts.
            equity_kind (LivePaperTotalEquityKind | Unset): Only when the total is one shared account.
            equity_at_ms (int | Unset): Only when the total is one shared account.
            kpi (LivePaperKpi | Unset): The same KPIs a backtest reports, over the trades closed so far. Absent until the
                first closed trade is recorded.
            pnl (LivePaperWindows | Unset): One entry per window asked for with `windows`, by window.
    """

    currency: str
    accounts: int
    capital_allocated: float
    equity: float
    realised_pnl: float
    trades: int
    wins: int
    losses: int
    open_positions: int
    open_cost: float
    unrealised_pnl: float | Unset = UNSET
    total_pnl: float | Unset = UNSET
    partial: bool | Unset = UNSET
    realised_pnl_pct: float | Unset = UNSET
    total_pnl_pct: float | Unset = UNSET
    win_rate: float | Unset = UNSET
    gross_profit: float | Unset = UNSET
    gross_loss: float | Unset = UNSET
    average_win: float | Unset = UNSET
    average_loss: float | Unset = UNSET
    payoff_ratio: float | Unset = UNSET
    profit_factor: float | Unset = UNSET
    expectancy: float | Unset = UNSET
    as_of_ms: int | Unset = UNSET
    equity_kind: LivePaperTotalEquityKind | Unset = UNSET
    equity_at_ms: int | Unset = UNSET
    kpi: LivePaperKpi | Unset = UNSET
    pnl: LivePaperWindows | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        currency = self.currency

        accounts = self.accounts

        capital_allocated = self.capital_allocated

        equity = self.equity

        realised_pnl = self.realised_pnl

        trades = self.trades

        wins = self.wins

        losses = self.losses

        open_positions = self.open_positions

        open_cost = self.open_cost

        unrealised_pnl = self.unrealised_pnl

        total_pnl = self.total_pnl

        partial = self.partial

        realised_pnl_pct = self.realised_pnl_pct

        total_pnl_pct = self.total_pnl_pct

        win_rate = self.win_rate

        gross_profit = self.gross_profit

        gross_loss = self.gross_loss

        average_win = self.average_win

        average_loss = self.average_loss

        payoff_ratio = self.payoff_ratio

        profit_factor = self.profit_factor

        expectancy = self.expectancy

        as_of_ms = self.as_of_ms

        equity_kind: str | Unset = UNSET
        if not isinstance(self.equity_kind, Unset):
            equity_kind = self.equity_kind.value

        equity_at_ms = self.equity_at_ms

        kpi: dict[str, Any] | Unset = UNSET
        if not isinstance(self.kpi, Unset):
            kpi = self.kpi.to_dict()

        pnl: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pnl, Unset):
            pnl = self.pnl.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "currency": currency,
                "accounts": accounts,
                "capitalAllocated": capital_allocated,
                "equity": equity,
                "realisedPnl": realised_pnl,
                "trades": trades,
                "wins": wins,
                "losses": losses,
                "openPositions": open_positions,
                "openCost": open_cost,
            }
        )
        if unrealised_pnl is not UNSET:
            field_dict["unrealisedPnl"] = unrealised_pnl
        if total_pnl is not UNSET:
            field_dict["totalPnl"] = total_pnl
        if partial is not UNSET:
            field_dict["partial"] = partial
        if realised_pnl_pct is not UNSET:
            field_dict["realisedPnlPct"] = realised_pnl_pct
        if total_pnl_pct is not UNSET:
            field_dict["totalPnlPct"] = total_pnl_pct
        if win_rate is not UNSET:
            field_dict["winRate"] = win_rate
        if gross_profit is not UNSET:
            field_dict["grossProfit"] = gross_profit
        if gross_loss is not UNSET:
            field_dict["grossLoss"] = gross_loss
        if average_win is not UNSET:
            field_dict["averageWin"] = average_win
        if average_loss is not UNSET:
            field_dict["averageLoss"] = average_loss
        if payoff_ratio is not UNSET:
            field_dict["payoffRatio"] = payoff_ratio
        if profit_factor is not UNSET:
            field_dict["profitFactor"] = profit_factor
        if expectancy is not UNSET:
            field_dict["expectancy"] = expectancy
        if as_of_ms is not UNSET:
            field_dict["asOfMs"] = as_of_ms
        if equity_kind is not UNSET:
            field_dict["equityKind"] = equity_kind
        if equity_at_ms is not UNSET:
            field_dict["equityAtMs"] = equity_at_ms
        if kpi is not UNSET:
            field_dict["kpi"] = kpi
        if pnl is not UNSET:
            field_dict["pnl"] = pnl

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.live_paper_kpi import LivePaperKpi
        from ..models.live_paper_windows import LivePaperWindows

        d = dict(src_dict)
        currency = d.pop("currency")

        accounts = d.pop("accounts")

        capital_allocated = d.pop("capitalAllocated")

        equity = d.pop("equity")

        realised_pnl = d.pop("realisedPnl")

        trades = d.pop("trades")

        wins = d.pop("wins")

        losses = d.pop("losses")

        open_positions = d.pop("openPositions")

        open_cost = d.pop("openCost")

        unrealised_pnl = d.pop("unrealisedPnl", UNSET)

        total_pnl = d.pop("totalPnl", UNSET)

        partial = d.pop("partial", UNSET)

        realised_pnl_pct = d.pop("realisedPnlPct", UNSET)

        total_pnl_pct = d.pop("totalPnlPct", UNSET)

        win_rate = d.pop("winRate", UNSET)

        gross_profit = d.pop("grossProfit", UNSET)

        gross_loss = d.pop("grossLoss", UNSET)

        average_win = d.pop("averageWin", UNSET)

        average_loss = d.pop("averageLoss", UNSET)

        payoff_ratio = d.pop("payoffRatio", UNSET)

        profit_factor = d.pop("profitFactor", UNSET)

        expectancy = d.pop("expectancy", UNSET)

        as_of_ms = d.pop("asOfMs", UNSET)

        _equity_kind = d.pop("equityKind", UNSET)
        equity_kind: LivePaperTotalEquityKind | Unset
        if isinstance(_equity_kind, Unset):
            equity_kind = UNSET
        else:
            equity_kind = LivePaperTotalEquityKind(_equity_kind)

        equity_at_ms = d.pop("equityAtMs", UNSET)

        _kpi = d.pop("kpi", UNSET)
        kpi: LivePaperKpi | Unset
        if isinstance(_kpi, Unset):
            kpi = UNSET
        else:
            kpi = LivePaperKpi.from_dict(_kpi)

        _pnl = d.pop("pnl", UNSET)
        pnl: LivePaperWindows | Unset
        if isinstance(_pnl, Unset):
            pnl = UNSET
        else:
            pnl = LivePaperWindows.from_dict(_pnl)

        live_paper_total = cls(
            currency=currency,
            accounts=accounts,
            capital_allocated=capital_allocated,
            equity=equity,
            realised_pnl=realised_pnl,
            trades=trades,
            wins=wins,
            losses=losses,
            open_positions=open_positions,
            open_cost=open_cost,
            unrealised_pnl=unrealised_pnl,
            total_pnl=total_pnl,
            partial=partial,
            realised_pnl_pct=realised_pnl_pct,
            total_pnl_pct=total_pnl_pct,
            win_rate=win_rate,
            gross_profit=gross_profit,
            gross_loss=gross_loss,
            average_win=average_win,
            average_loss=average_loss,
            payoff_ratio=payoff_ratio,
            profit_factor=profit_factor,
            expectancy=expectancy,
            as_of_ms=as_of_ms,
            equity_kind=equity_kind,
            equity_at_ms=equity_at_ms,
            kpi=kpi,
            pnl=pnl,
        )

        live_paper_total.additional_properties = d
        return live_paper_total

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
