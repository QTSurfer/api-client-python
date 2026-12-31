from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PaperRunInfo")


@_attrs_define
class PaperRunInfo:
    """What produced a paper run: the versions that have run it and a fingerprint of its
    configuration. It is the `runInfo` of a backtest result without `emulator` and `economy`:
    a paper run has them per account, in `effective` of each account of
    `GET /live/{runId}/paper`.

    A field that does not apply is left out; none is ever `null`. Only a run has one: a total
    over the runs of a strategy, or over an instrument, has no `runInfo`.

        Attributes:
            api_version (str): The version of the API that answered. Example: x.y.z.
            contract_version (str): The version of this contract, the `version` of the API description, that the API
                implements. Example: x.y.z.
            config_hash (str): A fingerprint of the configuration the run was started with: `sha256:` followed by 64
                lower case hexadecimal digits. Two runs with the same value have the same strategy and
                were started with the same `paper` block, without its `output`.

                It is made of the strategy and the `paper` block as it was stored when the run started.
                It does not cover the instruments or sources the run reads: attaching or detaching
                them never changes it, and it is the same for a run that waits and for one that reads
                any instruments, for the whole life of the run. It is made of the values and not
                of the text of the request: leaving out a setting that has a default and sending that
                default give the same value (`initialFunding`, the fee rates, `feeLeg`, `accounts`
                and `emulator`, where leaving it out is `auto`), and so do sending the same object
                with its keys in another order and writing `100` or `100.0`. The exception is
                `entryPct`: left out, the size of an entry depends on the strategy and on
                the account mode, so it is not the same as sending any value. An `initialFunding` given
                by currency is not the same configuration as a number, even when every account gets
                that number.

                The strategy `params` of the run, its name, its visibility, its stage and the `output`
                of its `paper` block are not among its inputs, nor are the versions of the engine, the
                API and this contract, so an upgrade does not change it by itself. It is not a secret
                and not a signature: it says nothing about what the run did.
                 Example: sha256:0f2b8c6e4a1d93b7c5e0a8f4d2b6c1e97a3f5d8b0c2e4a6f8b1d3c5e7a9f0b24.
            engine_versions (list[str] | Unset): The versions of the engine that have run the run, each one once, in
                ascending order of
                version: a pre-release comes before its release, and each part is compared as a
                number, so a version ending in 9 comes before one ending in 10. It has more than one
                entry when the run was started again by another version. A version the engine cannot
                tell is `unknown`, and comes last.

                Left out, and never an empty list, for a run that was started before the versions were
                recorded: it has them from the next time it is started.
                 Example: ['x.y.z'].
            first_data_at (int | Unset): The market time of the first data point the strategy received, epoch milliseconds,
                in
                the same unit as the `firstDataAt` of a backtest. The warm-up replay counts: the data
                a run is replayed from before it starts (`warmFrom`) is data the strategy received, so
                `firstDataAt` can precede the run's start. When the run has been
                started more than once, it is the earliest of those that have read data.

                Left out until the run has read data, and for a run that was started before it was
                recorded: it has it from the next time it is started, and then it is the first data
                point of that start, not of the run's first one.
    """

    api_version: str
    contract_version: str
    config_hash: str
    engine_versions: list[str] | Unset = UNSET
    first_data_at: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        api_version = self.api_version

        contract_version = self.contract_version

        config_hash = self.config_hash

        engine_versions: list[str] | Unset = UNSET
        if not isinstance(self.engine_versions, Unset):
            engine_versions = self.engine_versions

        first_data_at = self.first_data_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "apiVersion": api_version,
                "contractVersion": contract_version,
                "configHash": config_hash,
            }
        )
        if engine_versions is not UNSET:
            field_dict["engineVersions"] = engine_versions
        if first_data_at is not UNSET:
            field_dict["firstDataAt"] = first_data_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        api_version = d.pop("apiVersion")

        contract_version = d.pop("contractVersion")

        config_hash = d.pop("configHash")

        engine_versions = cast(list[str], d.pop("engineVersions", UNSET))

        first_data_at = d.pop("firstDataAt", UNSET)

        paper_run_info = cls(
            api_version=api_version,
            contract_version=contract_version,
            config_hash=config_hash,
            engine_versions=engine_versions,
            first_data_at=first_data_at,
        )

        paper_run_info.additional_properties = d
        return paper_run_info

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
