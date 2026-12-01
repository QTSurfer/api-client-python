from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.live_trade_instrument import LiveTradeInstrument


T = TypeVar("T", bound="LiveTrade")


@_attrs_define
class LiveTrade:
    """A trade the run's paper trading closed.

    Attributes:
        trade_id (str):
        account (str): The paper account it belongs to (see `GET /live/{runId}/paper`).
        instrument (LiveTradeInstrument):
        side (str): `long` or `short`.
        closed_at_ms (int):
        enter_amount (float): What went in, in the account's currency.
        exit_amount (float): What came out, in the account's currency.
        pnl (float):
        opened_at_ms (int | Unset):
        held_ms (int | Unset):
        gain_pct (float | Unset): `pnl` as a percent of `enterAmount`.
    """

    trade_id: str
    account: str
    instrument: LiveTradeInstrument
    side: str
    closed_at_ms: int
    enter_amount: float
    exit_amount: float
    pnl: float
    opened_at_ms: int | Unset = UNSET
    held_ms: int | Unset = UNSET
    gain_pct: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        trade_id = self.trade_id

        account = self.account

        instrument = self.instrument.to_dict()

        side = self.side

        closed_at_ms = self.closed_at_ms

        enter_amount = self.enter_amount

        exit_amount = self.exit_amount

        pnl = self.pnl

        opened_at_ms = self.opened_at_ms

        held_ms = self.held_ms

        gain_pct = self.gain_pct

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "tradeId": trade_id,
                "account": account,
                "instrument": instrument,
                "side": side,
                "closedAtMs": closed_at_ms,
                "enterAmount": enter_amount,
                "exitAmount": exit_amount,
                "pnl": pnl,
            }
        )
        if opened_at_ms is not UNSET:
            field_dict["openedAtMs"] = opened_at_ms
        if held_ms is not UNSET:
            field_dict["heldMs"] = held_ms
        if gain_pct is not UNSET:
            field_dict["gainPct"] = gain_pct

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.live_trade_instrument import LiveTradeInstrument

        d = dict(src_dict)
        trade_id = d.pop("tradeId")

        account = d.pop("account")

        instrument = LiveTradeInstrument.from_dict(d.pop("instrument"))

        side = d.pop("side")

        closed_at_ms = d.pop("closedAtMs")

        enter_amount = d.pop("enterAmount")

        exit_amount = d.pop("exitAmount")

        pnl = d.pop("pnl")

        opened_at_ms = d.pop("openedAtMs", UNSET)

        held_ms = d.pop("heldMs", UNSET)

        gain_pct = d.pop("gainPct", UNSET)

        live_trade = cls(
            trade_id=trade_id,
            account=account,
            instrument=instrument,
            side=side,
            closed_at_ms=closed_at_ms,
            enter_amount=enter_amount,
            exit_amount=exit_amount,
            pnl=pnl,
            opened_at_ms=opened_at_ms,
            held_ms=held_ms,
            gain_pct=gain_pct,
        )

        live_trade.additional_properties = d
        return live_trade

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
