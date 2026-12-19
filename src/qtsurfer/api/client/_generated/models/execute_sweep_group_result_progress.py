from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="ExecuteSweepGroupResultProgress")


@_attrs_define
class ExecuteSweepGroupResultProgress:
    """How far the group is.

    Attributes:
        datasets_done (int): The datasets whose sweep has ended, however it ended.
        datasets (int): The datasets of the group.
        runs_done (int): Runs finished across the sweeps of all datasets.
        runs (int): The runs of the whole group, `gridSize` times `datasets`.
    """

    datasets_done: int
    datasets: int
    runs_done: int
    runs: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        datasets_done = self.datasets_done

        datasets = self.datasets

        runs_done = self.runs_done

        runs = self.runs

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "datasetsDone": datasets_done,
                "datasets": datasets,
                "runsDone": runs_done,
                "runs": runs,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        datasets_done = d.pop("datasetsDone")

        datasets = d.pop("datasets")

        runs_done = d.pop("runsDone")

        runs = d.pop("runs")

        execute_sweep_group_result_progress = cls(
            datasets_done=datasets_done,
            datasets=datasets,
            runs_done=runs_done,
            runs=runs,
        )

        execute_sweep_group_result_progress.additional_properties = d
        return execute_sweep_group_result_progress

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
