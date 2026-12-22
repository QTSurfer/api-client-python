from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.sweep_base_config_fee_leg import SweepBaseConfigFeeLeg
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.execution_emulator import ExecutionEmulator


T = TypeVar("T", bound="SweepBaseConfig")


@_attrs_define
class SweepBaseConfig:
    """
    Attributes:
        initial_funding (float | Unset): The funds the run starts with, in the quote currency of the instrument it
            trades. Default: 100.0.
        fee_rate (float | Unset):  Default: 0.001.
        buy_fee_rate (float | Unset):
        sell_fee_rate (float | Unset):
        fee_leg (SweepBaseConfigFeeLeg | Unset):  Default: SweepBaseConfigFeeLeg.RECEIVED.
        percent_amount_to_lock (float | Unset): Share of the account's funds each entry locks, in percent (0-100], never
            more than the balance that is free. Omitted, a backtest sizes every entry with everything available.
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

    initial_funding: float | Unset = 100.0
    fee_rate: float | Unset = 0.001
    buy_fee_rate: float | Unset = UNSET
    sell_fee_rate: float | Unset = UNSET
    fee_leg: SweepBaseConfigFeeLeg | Unset = SweepBaseConfigFeeLeg.RECEIVED
    percent_amount_to_lock: float | Unset = UNSET
    emulator: ExecutionEmulator | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        initial_funding = self.initial_funding

        fee_rate = self.fee_rate

        buy_fee_rate = self.buy_fee_rate

        sell_fee_rate = self.sell_fee_rate

        fee_leg: str | Unset = UNSET
        if not isinstance(self.fee_leg, Unset):
            fee_leg = self.fee_leg.value

        percent_amount_to_lock = self.percent_amount_to_lock

        emulator: dict[str, Any] | Unset = UNSET
        if not isinstance(self.emulator, Unset):
            emulator = self.emulator.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if initial_funding is not UNSET:
            field_dict["initialFunding"] = initial_funding
        if fee_rate is not UNSET:
            field_dict["feeRate"] = fee_rate
        if buy_fee_rate is not UNSET:
            field_dict["buyFeeRate"] = buy_fee_rate
        if sell_fee_rate is not UNSET:
            field_dict["sellFeeRate"] = sell_fee_rate
        if fee_leg is not UNSET:
            field_dict["feeLeg"] = fee_leg
        if percent_amount_to_lock is not UNSET:
            field_dict["percentAmountToLock"] = percent_amount_to_lock
        if emulator is not UNSET:
            field_dict["emulator"] = emulator

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.execution_emulator import ExecutionEmulator

        d = dict(src_dict)
        initial_funding = d.pop("initialFunding", UNSET)

        fee_rate = d.pop("feeRate", UNSET)

        buy_fee_rate = d.pop("buyFeeRate", UNSET)

        sell_fee_rate = d.pop("sellFeeRate", UNSET)

        _fee_leg = d.pop("feeLeg", UNSET)
        fee_leg: SweepBaseConfigFeeLeg | Unset
        if isinstance(_fee_leg, Unset):
            fee_leg = UNSET
        else:
            fee_leg = SweepBaseConfigFeeLeg(_fee_leg)

        percent_amount_to_lock = d.pop("percentAmountToLock", UNSET)

        _emulator = d.pop("emulator", UNSET)
        emulator: ExecutionEmulator | Unset
        if isinstance(_emulator, Unset):
            emulator = UNSET
        else:
            emulator = ExecutionEmulator.from_dict(_emulator)

        sweep_base_config = cls(
            initial_funding=initial_funding,
            fee_rate=fee_rate,
            buy_fee_rate=buy_fee_rate,
            sell_fee_rate=sell_fee_rate,
            fee_leg=fee_leg,
            percent_amount_to_lock=percent_amount_to_lock,
            emulator=emulator,
        )

        sweep_base_config.additional_properties = d
        return sweep_base_config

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
