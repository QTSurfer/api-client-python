from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.sweep_base_config_fee_leg import SweepBaseConfigFeeLeg
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.execution_emulator import ExecutionEmulator
    from ..models.funding_by_currency import FundingByCurrency


T = TypeVar("T", bound="SweepBaseConfig")


@_attrs_define
class SweepBaseConfig:
    """
    Attributes:
        initial_funding (float | FundingByCurrency | Unset): The funds the run starts with, in the quote currency of the
            instrument it trades. A number,
            or an amount per quote currency: each run takes the amount of its instrument's quote
            currency, and a request that reads an instrument the object names no amount for is a `400`.
             Default: 100.0.
        fee_rate (float | Unset):  Default: 0.001.
        buy_fee_rate (float | Unset):
        sell_fee_rate (float | Unset):
        fee_leg (SweepBaseConfigFeeLeg | Unset):  Default: SweepBaseConfigFeeLeg.RECEIVED.
        entry_pct (float | Unset): Share of the account's funds each entry locks, in percent (0-100], never more than
            the balance that is free. A single backtest and a sweep size entries by it the same way, as live paper does. In
            a backtest or a sweep, a `lockPcnt` given in the strategy's `params`, or varied by the sweep, wins over it.
            Omitted, a backtest sizes every entry with everything available.
        percent_amount_to_lock (float | Unset): The former name of `entryPct`, still accepted. Sending both is a `400`.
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

    initial_funding: float | FundingByCurrency | Unset = 100.0
    fee_rate: float | Unset = 0.001
    buy_fee_rate: float | Unset = UNSET
    sell_fee_rate: float | Unset = UNSET
    fee_leg: SweepBaseConfigFeeLeg | Unset = SweepBaseConfigFeeLeg.RECEIVED
    entry_pct: float | Unset = UNSET
    percent_amount_to_lock: float | Unset = UNSET
    emulator: ExecutionEmulator | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.funding_by_currency import FundingByCurrency

        initial_funding: dict[str, Any] | float | Unset
        if isinstance(self.initial_funding, Unset):
            initial_funding = UNSET
        elif isinstance(self.initial_funding, FundingByCurrency):
            initial_funding = self.initial_funding.to_dict()
        else:
            initial_funding = self.initial_funding

        fee_rate = self.fee_rate

        buy_fee_rate = self.buy_fee_rate

        sell_fee_rate = self.sell_fee_rate

        fee_leg: str | Unset = UNSET
        if not isinstance(self.fee_leg, Unset):
            fee_leg = self.fee_leg.value

        entry_pct = self.entry_pct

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
        if entry_pct is not UNSET:
            field_dict["entryPct"] = entry_pct
        if percent_amount_to_lock is not UNSET:
            field_dict["percentAmountToLock"] = percent_amount_to_lock
        if emulator is not UNSET:
            field_dict["emulator"] = emulator

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.execution_emulator import ExecutionEmulator
        from ..models.funding_by_currency import FundingByCurrency

        d = dict(src_dict)

        def _parse_initial_funding(data: object) -> float | FundingByCurrency | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                initial_funding_type_1 = FundingByCurrency.from_dict(data)

                return initial_funding_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(float | FundingByCurrency | Unset, data)

        initial_funding = _parse_initial_funding(d.pop("initialFunding", UNSET))

        fee_rate = d.pop("feeRate", UNSET)

        buy_fee_rate = d.pop("buyFeeRate", UNSET)

        sell_fee_rate = d.pop("sellFeeRate", UNSET)

        _fee_leg = d.pop("feeLeg", UNSET)
        fee_leg: SweepBaseConfigFeeLeg | Unset
        if isinstance(_fee_leg, Unset):
            fee_leg = UNSET
        else:
            fee_leg = SweepBaseConfigFeeLeg(_fee_leg)

        entry_pct = d.pop("entryPct", UNSET)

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
            entry_pct=entry_pct,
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
