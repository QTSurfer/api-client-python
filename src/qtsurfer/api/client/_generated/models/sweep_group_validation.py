from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.sweep_group_validation_datasets_item import SweepGroupValidationDatasetsItem
    from ..models.sweep_group_validation_out_of_range_item import SweepGroupValidationOutOfRangeItem


T = TypeVar("T", bound="SweepGroupValidation")


@_attrs_define
class SweepGroupValidation:
    """What a group would run, as `POST /backtest/user/{type}/executeSweepGroup/validate` answers.

    Example:
        {'totalRuns': 64, 'gridSize': 4, 'datasets': [{'datasetId': 'ds_3f9a1c2e7b0d4a5f', 'versionId':
            'dsv_8e2b4f19c6a03d7e', 'name': 'BTC 1m', 'instrument': 'BTC/USDT', 'from': '2026-03-01T00:00:00Z', 'to':
            '2026-03-07T00:00:00Z'}], 'offsets': ['0s', '1m', '7m', '9d'], 'outOfRange': [{'datasetId':
            'ds_3f9a1c2e7b0d4a5f', 'offset': '9d', 'reason': 'The strategy would attach at 2026-03-10T00:00:00Z (offset 9d +
            attachDelay 0s), after the data ends; the data runs from 2026-03-01T00:00:00Z to 2026-03-07T00:00:00Z.'}]}

    Attributes:
        total_runs (int): The runs of the whole group, the grid times its offsets times its datasets.
        grid_size (int): The parameter vectors of the grid.
        datasets (list[SweepGroupValidationDatasetsItem]): The datasets the group would freeze now, in ascending order
            of `datasetId`.
        out_of_range (list[SweepGroupValidationOutOfRangeItem]): Every offset that leaves nothing of a dataset to run,
            by dataset and then in the order of `offsets`, each with the reason. Empty when there is none.
        offsets (list[str] | Unset): The group's offsets, smallest first. Present only when the body sends `offsets`.
    """

    total_runs: int
    grid_size: int
    datasets: list[SweepGroupValidationDatasetsItem]
    out_of_range: list[SweepGroupValidationOutOfRangeItem]
    offsets: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        total_runs = self.total_runs

        grid_size = self.grid_size

        datasets = []
        for datasets_item_data in self.datasets:
            datasets_item = datasets_item_data.to_dict()
            datasets.append(datasets_item)

        out_of_range = []
        for out_of_range_item_data in self.out_of_range:
            out_of_range_item = out_of_range_item_data.to_dict()
            out_of_range.append(out_of_range_item)

        offsets: list[str] | Unset = UNSET
        if not isinstance(self.offsets, Unset):
            offsets = self.offsets

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "totalRuns": total_runs,
                "gridSize": grid_size,
                "datasets": datasets,
                "outOfRange": out_of_range,
            }
        )
        if offsets is not UNSET:
            field_dict["offsets"] = offsets

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.sweep_group_validation_datasets_item import SweepGroupValidationDatasetsItem
        from ..models.sweep_group_validation_out_of_range_item import SweepGroupValidationOutOfRangeItem

        d = dict(src_dict)
        total_runs = d.pop("totalRuns")

        grid_size = d.pop("gridSize")

        datasets = []
        _datasets = d.pop("datasets")
        for datasets_item_data in _datasets:
            datasets_item = SweepGroupValidationDatasetsItem.from_dict(datasets_item_data)

            datasets.append(datasets_item)

        out_of_range = []
        _out_of_range = d.pop("outOfRange")
        for out_of_range_item_data in _out_of_range:
            out_of_range_item = SweepGroupValidationOutOfRangeItem.from_dict(out_of_range_item_data)

            out_of_range.append(out_of_range_item)

        offsets = cast(list[str], d.pop("offsets", UNSET))

        sweep_group_validation = cls(
            total_runs=total_runs,
            grid_size=grid_size,
            datasets=datasets,
            out_of_range=out_of_range,
            offsets=offsets,
        )

        sweep_group_validation.additional_properties = d
        return sweep_group_validation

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
