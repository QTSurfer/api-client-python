from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.execution_emulator import ExecutionEmulator
    from ..models.run_info_economy import RunInfoEconomy


T = TypeVar("T", bound="RunInfo")


@_attrs_define
class RunInfo:
    """What produced a result: the versions that computed it, the execution it traded on, the
    funding and fees it used and a fingerprint of its configuration. It is the same block in
    the result of `execute`, in every view of the result of `executeSweep` and in the result
    of `executeSweepGroup`.

    A field that does not apply is left out; none is ever `null`. A result computed before the
    block existed does not carry it at all, and neither does the result of a run that failed
    before it had read its configuration.

    The block describes the result it is in, so it does not change when the run is read again.
    Only the `engineVersions` and `emulator` of a sweep or of a sweep group can differ between
    two reads, while it runs.

        Attributes:
            engine_versions (list[str]): The versions of the engine that computed the result, each one once, in ascending
                order
                of version: a pre-release comes before its release, and each part is compared as a
                number, so a version ending in 9 comes before one ending in 10.
                It has more than one entry when the runs of a sweep, or the sweeps of a group, were
                computed by more than one version. It is an empty list for a sweep that has not
                produced a run yet. A version the engine cannot tell is `unknown`, and comes last.

                It is the version of the engine that did the computing, which is not necessarily the
                one the API was released with.
                 Example: ['x.y.z'].
            api_version (str): The version of the API that accepted the request. Example: x.y.z.
            contract_version (str): The version of this contract, the `version` of the API description, that the API
                implemented when it accepted the request. Example: x.y.z.
            emulator (ExecutionEmulator): How the orders of a backtest are filled. Omit it to keep the default execution: a
                fill at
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
            economy (RunInfoEconomy): The funding, fees and sizing the run used, with every default filled in. The fees are
                the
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
            config_hash (str): A fingerprint of the configuration the result was made with: `sha256:` followed by 64
                lower case hexadecimal digits. Two results with the same value were asked the same
                question.

                It is made of the strategy, the data and its range, the execution emulator, the
                funding, fees and sizing, the strategy parameters of an `execute` or the plan, the
                seed and the minimum number of trades of a sweep, the `attachContext`, the offset or
                `offsets`, and the walk-forward settings. For a sweep group the datasets it froze (the
                dataset, its version and its range) stand in for the one set of data.

                It is made of the values the run used, not of the text of the request: leaving out a
                setting that has a default and sending that default give the same value, and so do
                sending the same object with its keys in another order and writing `100` or `100.0`.
                The versions of the engine, the API and this contract are not among its inputs, so an
                upgrade does not change it by itself: a different value after an upgrade means that a
                value the run used changed, such as a default the platform fills in. `engineVersions`
                says which engine answered. It does not depend on who asked. It is not a secret and
                not a signature: it says nothing about the result itself.
                 Example: sha256:0f2b8c6e4a1d93b7c5e0a8f4d2b6c1e97a3f5d8b0c2e4a6f8b1d3c5e7a9f0b24.
            first_data_at (int | Unset): The instant of the first data point the strategy was given, epoch milliseconds, in
                the
                same unit as `attachedAt`. With a late attach it is the first point at or after the
                cut, so it is not before `attachedAt`. Present on the result of an `execute` once the
                run has read data; a sweep and a sweep group do not carry it.
    """

    engine_versions: list[str]
    api_version: str
    contract_version: str
    emulator: ExecutionEmulator
    economy: RunInfoEconomy
    config_hash: str
    first_data_at: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        engine_versions = self.engine_versions

        api_version = self.api_version

        contract_version = self.contract_version

        emulator = self.emulator.to_dict()

        economy = self.economy.to_dict()

        config_hash = self.config_hash

        first_data_at = self.first_data_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "engineVersions": engine_versions,
                "apiVersion": api_version,
                "contractVersion": contract_version,
                "emulator": emulator,
                "economy": economy,
                "configHash": config_hash,
            }
        )
        if first_data_at is not UNSET:
            field_dict["firstDataAt"] = first_data_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.execution_emulator import ExecutionEmulator
        from ..models.run_info_economy import RunInfoEconomy

        d = dict(src_dict)
        engine_versions = cast(list[str], d.pop("engineVersions"))

        api_version = d.pop("apiVersion")

        contract_version = d.pop("contractVersion")

        emulator = ExecutionEmulator.from_dict(d.pop("emulator"))

        economy = RunInfoEconomy.from_dict(d.pop("economy"))

        config_hash = d.pop("configHash")

        first_data_at = d.pop("firstDataAt", UNSET)

        run_info = cls(
            engine_versions=engine_versions,
            api_version=api_version,
            contract_version=contract_version,
            emulator=emulator,
            economy=economy,
            config_hash=config_hash,
            first_data_at=first_data_at,
        )

        run_info.additional_properties = d
        return run_info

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
