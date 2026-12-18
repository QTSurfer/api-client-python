from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="LivePaperRunsSummaryInstrumentsItem")


@_attrs_define
class LivePaperRunsSummaryInstrumentsItem:
    """
    Attributes:
        currency (str):
        instrument (str):
        runs (int):
        trades (int):
        wins (int):
        losses (int):
        realised_pnl (float):
        win_rate (float | Unset):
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
        unrealised_pnl (float | Unset):
        total_pnl (float | Unset):
        partial (bool | Unset):
    """

    currency: str
    instrument: str
    runs: int
    trades: int
    wins: int
    losses: int
    realised_pnl: float
    win_rate: float | Unset = UNSET
    gross_profit: float | Unset = UNSET
    gross_loss: float | Unset = UNSET
    average_win: float | Unset = UNSET
    average_loss: float | Unset = UNSET
    payoff_ratio: float | Unset = UNSET
    profit_factor: float | Unset = UNSET
    expectancy: float | Unset = UNSET
    unrealised_pnl: float | Unset = UNSET
    total_pnl: float | Unset = UNSET
    partial: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        currency = self.currency

        instrument = self.instrument

        runs = self.runs

        trades = self.trades

        wins = self.wins

        losses = self.losses

        realised_pnl = self.realised_pnl

        win_rate = self.win_rate

        gross_profit = self.gross_profit

        gross_loss = self.gross_loss

        average_win = self.average_win

        average_loss = self.average_loss

        payoff_ratio = self.payoff_ratio

        profit_factor = self.profit_factor

        expectancy = self.expectancy

        unrealised_pnl = self.unrealised_pnl

        total_pnl = self.total_pnl

        partial = self.partial

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "currency": currency,
                "instrument": instrument,
                "runs": runs,
                "trades": trades,
                "wins": wins,
                "losses": losses,
                "realisedPnl": realised_pnl,
            }
        )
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
        if unrealised_pnl is not UNSET:
            field_dict["unrealisedPnl"] = unrealised_pnl
        if total_pnl is not UNSET:
            field_dict["totalPnl"] = total_pnl
        if partial is not UNSET:
            field_dict["partial"] = partial

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        currency = d.pop("currency")

        instrument = d.pop("instrument")

        runs = d.pop("runs")

        trades = d.pop("trades")

        wins = d.pop("wins")

        losses = d.pop("losses")

        realised_pnl = d.pop("realisedPnl")

        win_rate = d.pop("winRate", UNSET)

        gross_profit = d.pop("grossProfit", UNSET)

        gross_loss = d.pop("grossLoss", UNSET)

        average_win = d.pop("averageWin", UNSET)

        average_loss = d.pop("averageLoss", UNSET)

        payoff_ratio = d.pop("payoffRatio", UNSET)

        profit_factor = d.pop("profitFactor", UNSET)

        expectancy = d.pop("expectancy", UNSET)

        unrealised_pnl = d.pop("unrealisedPnl", UNSET)

        total_pnl = d.pop("totalPnl", UNSET)

        partial = d.pop("partial", UNSET)

        live_paper_runs_summary_instruments_item = cls(
            currency=currency,
            instrument=instrument,
            runs=runs,
            trades=trades,
            wins=wins,
            losses=losses,
            realised_pnl=realised_pnl,
            win_rate=win_rate,
            gross_profit=gross_profit,
            gross_loss=gross_loss,
            average_win=average_win,
            average_loss=average_loss,
            payoff_ratio=payoff_ratio,
            profit_factor=profit_factor,
            expectancy=expectancy,
            unrealised_pnl=unrealised_pnl,
            total_pnl=total_pnl,
            partial=partial,
        )

        live_paper_runs_summary_instruments_item.additional_properties = d
        return live_paper_runs_summary_instruments_item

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
