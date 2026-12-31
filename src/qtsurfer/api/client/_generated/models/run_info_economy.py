from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.run_info_economy_fee_leg import RunInfoEconomyFeeLeg
from ..types import UNSET, Unset

T = TypeVar("T", bound="RunInfoEconomy")


@_attrs_define
class RunInfoEconomy:
    """The funding, fees and sizing the run used, with every default filled in. The fees are the
    ones the execution charged, which are the emulator's when it brings its own:

    - with the `classic` emulator (which `auto` with `venue: cex` stands for) and its default
      `feeModel`, `fixed`, `buyFee` and `sellFee` are its own `buyFeeRate` and `sellFeeRate`
      when its `params` give them, and otherwise the rate the run has for that side
      (`buyFeeRate`, `sellFeeRate` or `feeRate`);
    - with the `classic` emulator and a `feeModel` that has no rate per side (`makerTaker`),
      there are no `buyFee` or `sellFee`: its `makerRate` and `takerRate` are in the `params`
      of the `emulator` of the same block. `feeLeg` is the run's own;
    - an emulator that prices a pool (`amm`, or `auto` with `venue: dex`) charges its own
      fees, in the quote asset, so there are no `buyFee` or `sellFee` and `feeLeg` is `QUOTE`;
    - in a sweep, a field that a parameter of the sweep sets for each run (a plan that varies
      `lockPcnt`, `amnt`, `backtestFunding`, `backtestFeeRate`, `backtestBuyFeeRate`,
      `backtestSellFeeRate` or `backtestFeeLeg`) is left out, as the runs differ in it.

        Attributes:
            funding (float | Unset): The funds the run started with, in the quote currency of the instrument it traded: a
                funding of `100` is 100 units of that currency (USDT on `BTC/USDT`, SOL on a pool quoted in SOL), so the same
                number is a different amount on a pair quoted in another currency. For a paper account, its own quote currency.
                When `initialFunding` was given by currency it is the amount of the instrument's quote currency; the `runInfo`
                of a sweep group has none when its datasets started with different amounts, and each entry of `datasets` says
                its own.
            buy_fee (float | Unset): The fee rate of a buy, a decimal fraction (`0.001` is 0.1%): the one charged, which is
                the `buyFeeRate` of the `classic` emulator when its `params` give one. Absent when the emulator's `params` hold
                the fees.
            sell_fee (float | Unset): The fee rate of a sell, a decimal fraction: the one charged, which is the
                `sellFeeRate` of the `classic` emulator when its `params` give one. Absent when the emulator's `params` hold the
                fees.
            fee_leg (RunInfoEconomyFeeLeg | Unset): The asset the fees are charged in.
            entry_pct (float | Unset): The share of the account each entry locks, in percent. `100` for a run that locks
                everything that is free, which is what a run does when its request sets none.
            currency (str | Unset): The currency `funding` is counted in: the quote currency of the instrument the run
                traded (`USDT` on `BTC/USDT` and on `BTC/USDT:USDT`). In a sweep group, present only when every dataset's
                instrument has the same one. Absent when it cannot be told from the instrument, and on a paper run, whose
                account has its own. Example: USDT.
    """

    funding: float | Unset = UNSET
    buy_fee: float | Unset = UNSET
    sell_fee: float | Unset = UNSET
    fee_leg: RunInfoEconomyFeeLeg | Unset = UNSET
    entry_pct: float | Unset = UNSET
    currency: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        funding = self.funding

        buy_fee = self.buy_fee

        sell_fee = self.sell_fee

        fee_leg: str | Unset = UNSET
        if not isinstance(self.fee_leg, Unset):
            fee_leg = self.fee_leg.value

        entry_pct = self.entry_pct

        currency = self.currency

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if funding is not UNSET:
            field_dict["funding"] = funding
        if buy_fee is not UNSET:
            field_dict["buyFee"] = buy_fee
        if sell_fee is not UNSET:
            field_dict["sellFee"] = sell_fee
        if fee_leg is not UNSET:
            field_dict["feeLeg"] = fee_leg
        if entry_pct is not UNSET:
            field_dict["entryPct"] = entry_pct
        if currency is not UNSET:
            field_dict["currency"] = currency

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        funding = d.pop("funding", UNSET)

        buy_fee = d.pop("buyFee", UNSET)

        sell_fee = d.pop("sellFee", UNSET)

        _fee_leg = d.pop("feeLeg", UNSET)
        fee_leg: RunInfoEconomyFeeLeg | Unset
        if isinstance(_fee_leg, Unset):
            fee_leg = UNSET
        else:
            fee_leg = RunInfoEconomyFeeLeg(_fee_leg)

        entry_pct = d.pop("entryPct", UNSET)

        currency = d.pop("currency", UNSET)

        run_info_economy = cls(
            funding=funding,
            buy_fee=buy_fee,
            sell_fee=sell_fee,
            fee_leg=fee_leg,
            entry_pct=entry_pct,
            currency=currency,
        )

        run_info_economy.additional_properties = d
        return run_info_economy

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
