from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.live_paper_run_account_account_mode import LivePaperRunAccountAccountMode
from ..models.live_paper_run_account_equity_kind import LivePaperRunAccountEquityKind
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.live_paper_kpi import LivePaperKpi


T = TypeVar("T", bound="LivePaperRunAccount")


@_attrs_define
class LivePaperRunAccount:
    """One paper account of one of your runs, as `GET /live/{runId}/paper` describes it, without its open positions, its
    breakdown per instrument and its `effective`.

        Attributes:
            run_id (str):
            account_mode (LivePaperRunAccountAccountMode):
            currency (str):
            initial_funding (float):
            equity (float):
            realised_pnl (float):
            trades (int):
            gaps (int):
            strategy_id (str | Unset):
            name (str | Unset):
            state (str | Unset):
            instrument (str | Unset): With an account per instrument, the instrument the account is.
            equity_at_ms (int | Unset):
            equity_kind (LivePaperRunAccountEquityKind | Unset):
            unrealised_pnl (float | Unset): Absent while an open position has no current mark.
            total_pnl (float | Unset):
            kpi (LivePaperKpi | Unset): The same KPIs a backtest reports, over the trades closed so far. Absent until the
                first closed trade is recorded.
    """

    run_id: str
    account_mode: LivePaperRunAccountAccountMode
    currency: str
    initial_funding: float
    equity: float
    realised_pnl: float
    trades: int
    gaps: int
    strategy_id: str | Unset = UNSET
    name: str | Unset = UNSET
    state: str | Unset = UNSET
    instrument: str | Unset = UNSET
    equity_at_ms: int | Unset = UNSET
    equity_kind: LivePaperRunAccountEquityKind | Unset = UNSET
    unrealised_pnl: float | Unset = UNSET
    total_pnl: float | Unset = UNSET
    kpi: LivePaperKpi | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        run_id = self.run_id

        account_mode = self.account_mode.value

        currency = self.currency

        initial_funding = self.initial_funding

        equity = self.equity

        realised_pnl = self.realised_pnl

        trades = self.trades

        gaps = self.gaps

        strategy_id = self.strategy_id

        name = self.name

        state = self.state

        instrument = self.instrument

        equity_at_ms = self.equity_at_ms

        equity_kind: str | Unset = UNSET
        if not isinstance(self.equity_kind, Unset):
            equity_kind = self.equity_kind.value

        unrealised_pnl = self.unrealised_pnl

        total_pnl = self.total_pnl

        kpi: dict[str, Any] | Unset = UNSET
        if not isinstance(self.kpi, Unset):
            kpi = self.kpi.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "runId": run_id,
                "accountMode": account_mode,
                "currency": currency,
                "initialFunding": initial_funding,
                "equity": equity,
                "realisedPnl": realised_pnl,
                "trades": trades,
                "gaps": gaps,
            }
        )
        if strategy_id is not UNSET:
            field_dict["strategyId"] = strategy_id
        if name is not UNSET:
            field_dict["name"] = name
        if state is not UNSET:
            field_dict["state"] = state
        if instrument is not UNSET:
            field_dict["instrument"] = instrument
        if equity_at_ms is not UNSET:
            field_dict["equityAtMs"] = equity_at_ms
        if equity_kind is not UNSET:
            field_dict["equityKind"] = equity_kind
        if unrealised_pnl is not UNSET:
            field_dict["unrealisedPnl"] = unrealised_pnl
        if total_pnl is not UNSET:
            field_dict["totalPnl"] = total_pnl
        if kpi is not UNSET:
            field_dict["kpi"] = kpi

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.live_paper_kpi import LivePaperKpi

        d = dict(src_dict)
        run_id = d.pop("runId")

        account_mode = LivePaperRunAccountAccountMode(d.pop("accountMode"))

        currency = d.pop("currency")

        initial_funding = d.pop("initialFunding")

        equity = d.pop("equity")

        realised_pnl = d.pop("realisedPnl")

        trades = d.pop("trades")

        gaps = d.pop("gaps")

        strategy_id = d.pop("strategyId", UNSET)

        name = d.pop("name", UNSET)

        state = d.pop("state", UNSET)

        instrument = d.pop("instrument", UNSET)

        equity_at_ms = d.pop("equityAtMs", UNSET)

        _equity_kind = d.pop("equityKind", UNSET)
        equity_kind: LivePaperRunAccountEquityKind | Unset
        if isinstance(_equity_kind, Unset):
            equity_kind = UNSET
        else:
            equity_kind = LivePaperRunAccountEquityKind(_equity_kind)

        unrealised_pnl = d.pop("unrealisedPnl", UNSET)

        total_pnl = d.pop("totalPnl", UNSET)

        _kpi = d.pop("kpi", UNSET)
        kpi: LivePaperKpi | Unset
        if isinstance(_kpi, Unset):
            kpi = UNSET
        else:
            kpi = LivePaperKpi.from_dict(_kpi)

        live_paper_run_account = cls(
            run_id=run_id,
            account_mode=account_mode,
            currency=currency,
            initial_funding=initial_funding,
            equity=equity,
            realised_pnl=realised_pnl,
            trades=trades,
            gaps=gaps,
            strategy_id=strategy_id,
            name=name,
            state=state,
            instrument=instrument,
            equity_at_ms=equity_at_ms,
            equity_kind=equity_kind,
            unrealised_pnl=unrealised_pnl,
            total_pnl=total_pnl,
            kpi=kpi,
        )

        live_paper_run_account.additional_properties = d
        return live_paper_run_account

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
