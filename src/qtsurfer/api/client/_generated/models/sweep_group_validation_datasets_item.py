from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..types import UNSET, Unset

T = TypeVar("T", bound="SweepGroupValidationDatasetsItem")


@_attrs_define
class SweepGroupValidationDatasetsItem:
    """
    Attributes:
        dataset_id (str):
        version_id (str):
        from_ (datetime.datetime):
        to (datetime.datetime):
        name (str | Unset):
        instrument (str | Unset): Exchange instrument identifier (e.g. a currency pair) Example: BTC/USDT.
    """

    dataset_id: str
    version_id: str
    from_: datetime.datetime
    to: datetime.datetime
    name: str | Unset = UNSET
    instrument: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dataset_id = self.dataset_id

        version_id = self.version_id

        from_ = self.from_.isoformat()

        to = self.to.isoformat()

        name = self.name

        instrument = self.instrument

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "datasetId": dataset_id,
                "versionId": version_id,
                "from": from_,
                "to": to,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name
        if instrument is not UNSET:
            field_dict["instrument"] = instrument

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        dataset_id = d.pop("datasetId")

        version_id = d.pop("versionId")

        from_ = isoparse(d.pop("from"))

        to = isoparse(d.pop("to"))

        name = d.pop("name", UNSET)

        instrument = d.pop("instrument", UNSET)

        sweep_group_validation_datasets_item = cls(
            dataset_id=dataset_id,
            version_id=version_id,
            from_=from_,
            to=to,
            name=name,
            instrument=instrument,
        )

        sweep_group_validation_datasets_item.additional_properties = d
        return sweep_group_validation_datasets_item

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
