from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.sweep_group_dataset_status import SweepGroupDatasetStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="SweepGroupDataset")


@_attrs_define
class SweepGroupDataset:
    """One dataset of a group, as it was frozen when the group was submitted: the version it reads
    and its span are those of that moment, whatever happens to the dataset afterwards. Each one
    has its own ordinary sweep, `sweepId` under `requestId`, which
    `GET /backtest/user/{type}/executeSweep/{requestId}/{sweepId}` reads.

        Attributes:
            dataset_id (str):  Example: ds_3f9a1c2e7b0d4a5f.
            version_id (str): The version of the dataset the group reads, its current one when the group was submitted.
                Example: dsv_8e2b4f19c6a03d7e.
            name (str): The name of the dataset when the group was submitted. Example: BTC 1m.
            instrument (str): Exchange instrument identifier (e.g. a currency pair) Example: BTC/USDT.
            from_ (datetime.datetime): Start of the version's data, where the sweep of this dataset starts. Example:
                2026-03-01T00:00:00Z.
            to (datetime.datetime): End of the version's data, where the sweep of this dataset ends. Example:
                2026-03-07T00:00:00Z.
            request_id (str): The prepare this dataset's sweep reads, as the `requestId` path parameter of the sweep routes.
                Example: 5ikYAMIO....
            sweep_id (str): This dataset's own sweep, over the whole grid. Example: swp_95e47a7f0966ce11.
            currency (str | Unset): The quote currency of the dataset's instrument, the one its `pnl` and `funding` are
                counted in. Absent when it cannot be told from the instrument. Example: USDT.
            funding (float | Unset): The funds each run of this dataset started with, in `currency`. Absent with it, and
                when the plan varies `backtestFunding`, as the runs did not share one. Example: 1000.
            status (SweepGroupDatasetStatus | Unset): The status of this dataset's own sweep, in the vocabulary of a sweep.
                Present when the group is read, not in the answer to the submit.
            fail_reason (str | Unset): Why this dataset's sweep produced less than it should, as `failReason` of a sweep.
                Absent when it did not fail. Present when the group is read.
    """

    dataset_id: str
    version_id: str
    name: str
    instrument: str
    from_: datetime.datetime
    to: datetime.datetime
    request_id: str
    sweep_id: str
    currency: str | Unset = UNSET
    funding: float | Unset = UNSET
    status: SweepGroupDatasetStatus | Unset = UNSET
    fail_reason: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dataset_id = self.dataset_id

        version_id = self.version_id

        name = self.name

        instrument = self.instrument

        from_ = self.from_.isoformat()

        to = self.to.isoformat()

        request_id = self.request_id

        sweep_id = self.sweep_id

        currency = self.currency

        funding = self.funding

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        fail_reason = self.fail_reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "datasetId": dataset_id,
                "versionId": version_id,
                "name": name,
                "instrument": instrument,
                "from": from_,
                "to": to,
                "requestId": request_id,
                "sweepId": sweep_id,
            }
        )
        if currency is not UNSET:
            field_dict["currency"] = currency
        if funding is not UNSET:
            field_dict["funding"] = funding
        if status is not UNSET:
            field_dict["status"] = status
        if fail_reason is not UNSET:
            field_dict["failReason"] = fail_reason

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        dataset_id = d.pop("datasetId")

        version_id = d.pop("versionId")

        name = d.pop("name")

        instrument = d.pop("instrument")

        from_ = isoparse(d.pop("from"))

        to = isoparse(d.pop("to"))

        request_id = d.pop("requestId")

        sweep_id = d.pop("sweepId")

        currency = d.pop("currency", UNSET)

        funding = d.pop("funding", UNSET)

        _status = d.pop("status", UNSET)
        status: SweepGroupDatasetStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = SweepGroupDatasetStatus(_status)

        fail_reason = d.pop("failReason", UNSET)

        sweep_group_dataset = cls(
            dataset_id=dataset_id,
            version_id=version_id,
            name=name,
            instrument=instrument,
            from_=from_,
            to=to,
            request_id=request_id,
            sweep_id=sweep_id,
            currency=currency,
            funding=funding,
            status=status,
            fail_reason=fail_reason,
        )

        sweep_group_dataset.additional_properties = d
        return sweep_group_dataset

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
