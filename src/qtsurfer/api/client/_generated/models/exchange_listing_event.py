from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.exchange_listing_event_kind import ExchangeListingEventKind
from ..models.exchange_listing_event_origin import ExchangeListingEventOrigin
from ..models.exchange_listing_event_segment import ExchangeListingEventSegment
from ..types import UNSET, Unset

T = TypeVar("T", bound="ExchangeListingEvent")


@_attrs_define
class ExchangeListingEvent:
    """One thing that happened to an instrument of an exchange.

    Attributes:
        exchange (str):  Example: binance.
        segment (ExchangeListingEventSegment):
        symbol (str): The symbol the exchange gives the instrument, as it reports it. Example: ANTBUSDT.
        base (str):  Example: ANTB.
        quote (str):  Example: USDT.
        kind (ExchangeListingEventKind): `listed`: first seen in the exchange's list. `trading`: first seen open for
            trading. `halted`: stopped
            trading. `resumed`: trading again. `removed`: no longer in the exchange's list. An instrument seen already
            open has a `listed` and a `trading` event at the same moment.
        at_ms (int): When the platform saw it, epoch ms. A `historical` event has no sighting: its `atMs` is the open
            time of the instrument's first candle.
        origin (ExchangeListingEventOrigin): `detected`: the platform saw it happen. `historical`: taken from the
            exchange's past, with no sighting of its own.
        precision_ms (int | Unset): How far from `atMs` it may really have happened: up to this much earlier for a
            `detected` event, up to this much later for a `historical` one. Absent when not known.
        new_base (bool | Unset): On `listed` and `trading`, whether no other instrument of the base asset had been
            listed before. Absent when not known.
    """

    exchange: str
    segment: ExchangeListingEventSegment
    symbol: str
    base: str
    quote: str
    kind: ExchangeListingEventKind
    at_ms: int
    origin: ExchangeListingEventOrigin
    precision_ms: int | Unset = UNSET
    new_base: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        exchange = self.exchange

        segment = self.segment.value

        symbol = self.symbol

        base = self.base

        quote = self.quote

        kind = self.kind.value

        at_ms = self.at_ms

        origin = self.origin.value

        precision_ms = self.precision_ms

        new_base = self.new_base

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "exchange": exchange,
                "segment": segment,
                "symbol": symbol,
                "base": base,
                "quote": quote,
                "kind": kind,
                "atMs": at_ms,
                "origin": origin,
            }
        )
        if precision_ms is not UNSET:
            field_dict["precisionMs"] = precision_ms
        if new_base is not UNSET:
            field_dict["newBase"] = new_base

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        exchange = d.pop("exchange")

        segment = ExchangeListingEventSegment(d.pop("segment"))

        symbol = d.pop("symbol")

        base = d.pop("base")

        quote = d.pop("quote")

        kind = ExchangeListingEventKind(d.pop("kind"))

        at_ms = d.pop("atMs")

        origin = ExchangeListingEventOrigin(d.pop("origin"))

        precision_ms = d.pop("precisionMs", UNSET)

        new_base = d.pop("newBase", UNSET)

        exchange_listing_event = cls(
            exchange=exchange,
            segment=segment,
            symbol=symbol,
            base=base,
            quote=quote,
            kind=kind,
            at_ms=at_ms,
            origin=origin,
            precision_ms=precision_ms,
            new_base=new_base,
        )

        exchange_listing_event.additional_properties = d
        return exchange_listing_event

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
