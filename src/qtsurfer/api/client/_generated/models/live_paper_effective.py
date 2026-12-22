from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.execution_emulator import ExecutionEmulator
    from ..models.run_info_economy import RunInfoEconomy


T = TypeVar("T", bound="LivePaperEffective")


@_attrs_define
class LivePaperEffective:
    """What the account trades on, as the run resolved it when it opened the account, with every
    default filled in: the `emulator` and the `economy` of a backtest's `runInfo`, in the same
    form. The `paper` block you started the run with says what you asked for; this says what
    the account does. For a run that named no emulator, or left it to the sources of the run
    (`auto`), it is the kind picked for this account when it opened: `{"kind": "classic"}`,
    the default execution, on an exchange, and the pool's on a pool.

    A field that does not apply is left out; none is ever `null`. The whole object is left out
    for an account that has not recorded it: a run that was started before it was recorded can
    lack it until it is started again.

        Attributes:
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
            economy (RunInfoEconomy | Unset): The funding, fees and sizing the run used, with every default filled in. The
                fees are the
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
    """

    emulator: ExecutionEmulator | Unset = UNSET
    economy: RunInfoEconomy | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        emulator: dict[str, Any] | Unset = UNSET
        if not isinstance(self.emulator, Unset):
            emulator = self.emulator.to_dict()

        economy: dict[str, Any] | Unset = UNSET
        if not isinstance(self.economy, Unset):
            economy = self.economy.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if emulator is not UNSET:
            field_dict["emulator"] = emulator
        if economy is not UNSET:
            field_dict["economy"] = economy

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.execution_emulator import ExecutionEmulator
        from ..models.run_info_economy import RunInfoEconomy

        d = dict(src_dict)
        _emulator = d.pop("emulator", UNSET)
        emulator: ExecutionEmulator | Unset
        if isinstance(_emulator, Unset):
            emulator = UNSET
        else:
            emulator = ExecutionEmulator.from_dict(_emulator)

        _economy = d.pop("economy", UNSET)
        economy: RunInfoEconomy | Unset
        if isinstance(_economy, Unset):
            economy = UNSET
        else:
            economy = RunInfoEconomy.from_dict(_economy)

        live_paper_effective = cls(
            emulator=emulator,
            economy=economy,
        )

        live_paper_effective.additional_properties = d
        return live_paper_effective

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
