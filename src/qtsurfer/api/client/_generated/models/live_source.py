from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.live_source_type import LiveSourceType
from ..models.live_source_venue_type import LiveSourceVenueType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.execution_emulator import ExecutionEmulator


T = TypeVar("T", bound="LiveSource")


@_attrs_define
class LiveSource:
    """One market-data source a live run reads. A run starts with one, or none, and more can be attached afterwards on the
    same market feed (see `attachments`).

        Attributes:
            venue_type (LiveSourceVenueType): Venue category. `cex` is a centralized exchange and `dex` is one pool on a
                decentralized exchange, which takes its own `exchange`, `segment`, `type` and `instruments` (see "Sources" in
                the Live execution guide). `cx` and `dx`, the spellings used before, are still read as `cex` and `dex`; the run
                always reports the new ones. Example: cex.
            exchange (str): The exchange id, as `GET /exchanges` lists it. For a `dex` source, the chain the pool or the
                token is on, for example `robinhood` or `solana`. Example: binance.
            segment (str): The segment, as `GET /exchanges` lists it for that exchange, among its `liveSegments` (a segment
                with no live data is refused with `400`). For a `cex` source, the market segment (for example `spot`); for a
                `dex` source, the protocol of the pool, for example `uniswap-v3`, or on `solana` the segment `pumpfun`, which
                follows a token by its mint. Example: spot.
            type_ (LiveSourceType): Both `ticker` and `kline` connect to the lightest (fastest) cadence available for the
                exchange. Choosing a specific cadence is not offered. A `dex` source supports only `kline`: one candle per
                second of the pool's trades.
            instruments (list[str]): The instruments the run reads. For a run started with a list, that list as sent; for
                one started without `instruments`, or with `["*"]`, what the start resolved: the list of pairs the compilation
                of the strategy records as the instruments it accepts, when it records one, or `["*"]` for every instrument the
                exchange/segment offers (tier-gated). An entry is written `BASE/QUOTE` and either side can be `*` to mean any,
                such as any base paired with USDT. Symbols are not case-sensitive and spaces around them are ignored, so
                `btc/usdt` and `BTC/USDT` are the same instrument. A `dex` source holds exactly one entry: the address of its
                pool or, on `solana`, the mint of its token. Example: ['BTC/USDT'].
            emulator (ExecutionEmulator | Unset): How the orders of a backtest are filled. Omit it to keep the default
                execution: a fill at
                the signal price with the fee rates of `baseConfig`. Accepted by `execute`, by `executeSweep`
                (walk-forward included) and by the `paper` block of a live run.

                - `classic`: the default execution with a choice of fee model and slippage.
                - `amm`: orders are priced against a DEX pool, so their size moves the price they get. The
                  pool's own fees apply and are charged in the quote asset: leave `feeRate`, `buyFeeRate`,
                  `sellFeeRate` and `feeLeg` out (`feeRate` at its default and `feeLeg` as `RECEIVED` or
                  `QUOTE` are accepted and have no effect; any `buyFeeRate` or `sellFeeRate`, any other
                  `feeRate` and `feeLeg: BASE` are `400`).
                - `auto`: picks one from the kind of venue. `venue: cex` is `classic`; `venue: dex` with a
                  `protocol` is `amm` for that pool, and the rules of `amm` apply.

                An unknown kind, an unknown parameter or a value out of range is `400` naming it, before
                anything runs. Amounts in `amm` parameters are in the quote asset (SOL) and whole tokens.
                See the sweep guide for every parameter and its default.
    """

    venue_type: LiveSourceVenueType
    exchange: str
    segment: str
    type_: LiveSourceType
    instruments: list[str]
    emulator: ExecutionEmulator | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        venue_type = self.venue_type.value

        exchange = self.exchange

        segment = self.segment

        type_ = self.type_.value

        instruments = self.instruments

        emulator: dict[str, Any] | Unset = UNSET
        if not isinstance(self.emulator, Unset):
            emulator = self.emulator.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "venueType": venue_type,
                "exchange": exchange,
                "segment": segment,
                "type": type_,
                "instruments": instruments,
            }
        )
        if emulator is not UNSET:
            field_dict["emulator"] = emulator

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.execution_emulator import ExecutionEmulator

        d = dict(src_dict)
        venue_type = LiveSourceVenueType(d.pop("venueType"))

        exchange = d.pop("exchange")

        segment = d.pop("segment")

        type_ = LiveSourceType(d.pop("type"))

        instruments = cast(list[str], d.pop("instruments"))

        _emulator = d.pop("emulator", UNSET)
        emulator: ExecutionEmulator | Unset
        if isinstance(_emulator, Unset):
            emulator = UNSET
        else:
            emulator = ExecutionEmulator.from_dict(_emulator)

        live_source = cls(
            venue_type=venue_type,
            exchange=exchange,
            segment=segment,
            type_=type_,
            instruments=instruments,
            emulator=emulator,
        )

        live_source.additional_properties = d
        return live_source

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
