from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.sweep_validation_out_of_range_item import SweepValidationOutOfRangeItem


T = TypeVar("T", bound="SweepValidation")


@_attrs_define
class SweepValidation:
    """What a sweep would run, as `POST .../executeSweep/{requestId}/validate` answers.

    Attributes:
        total_runs (int): The runs the sweep would make, the grid times its offsets.
        grid_size (int): The parameter vectors of the grid.
        shards (int): The parts the sweep would be split into to run in parallel (the folds, for a walk-forward sweep),
            as `progress.shardCount` of the sweep reports them.
        out_of_range (list[SweepValidationOutOfRangeItem]): Every offset that leaves nothing to run, in the order of
            `offsets`, each with the reason the sweep would give. Empty when there is none.
        offsets (list[str] | Unset): The sweep's offsets, smallest first. Present only when the body sends `offsets`.
    """

    total_runs: int
    grid_size: int
    shards: int
    out_of_range: list[SweepValidationOutOfRangeItem]
    offsets: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        total_runs = self.total_runs

        grid_size = self.grid_size

        shards = self.shards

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
                "shards": shards,
                "outOfRange": out_of_range,
            }
        )
        if offsets is not UNSET:
            field_dict["offsets"] = offsets

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.sweep_validation_out_of_range_item import SweepValidationOutOfRangeItem

        d = dict(src_dict)
        total_runs = d.pop("totalRuns")

        grid_size = d.pop("gridSize")

        shards = d.pop("shards")

        out_of_range = []
        _out_of_range = d.pop("outOfRange")
        for out_of_range_item_data in _out_of_range:
            out_of_range_item = SweepValidationOutOfRangeItem.from_dict(out_of_range_item_data)

            out_of_range.append(out_of_range_item)

        offsets = cast(list[str], d.pop("offsets", UNSET))

        sweep_validation = cls(
            total_runs=total_runs,
            grid_size=grid_size,
            shards=shards,
            out_of_range=out_of_range,
            offsets=offsets,
        )

        sweep_validation.additional_properties = d
        return sweep_validation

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
