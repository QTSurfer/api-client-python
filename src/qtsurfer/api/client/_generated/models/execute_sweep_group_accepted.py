from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.sweep_group_dataset import SweepGroupDataset


T = TypeVar("T", bound="ExecuteSweepGroupAccepted")


@_attrs_define
class ExecuteSweepGroupAccepted:
    """
    Example:
        {'groupId': 'grp_5d1e0b7c93a24f68', 'queued': True, 'datasets': [{'datasetId': 'ds_3f9a1c2e7b0d4a5f',
            'versionId': 'dsv_8e2b4f19c6a03d7e', 'name': 'BTC 1m', 'instrument': 'BTC/USDT', 'from': '2026-03-01T00:00:00Z',
            'to': '2026-03-07T00:00:00Z', 'requestId': '5ikYAMIO...', 'sweepId': 'swp_95e47a7f0966ce11'}, {'datasetId':
            'ds_8e2b4f19c6a03d7e', 'versionId': 'dsv_1c7a90d2e48b3f56', 'name': 'ETH 1m', 'instrument': 'ETH/USDT', 'from':
            '2026-03-01T00:00:00Z', 'to': '2026-03-07T00:00:00Z', 'requestId': '9fQb2LrD...', 'sweepId':
            'swp_3c1b7e90a4d25f68'}], 'gridSize': 44, 'totalRuns': 88, 'seed': 487221, 'offset': '7m', 'attachDelay': '0s'}

    Attributes:
        group_id (str): Identifies the group in the routes that read and cancel it. It is the same for the same submit.
            Example: grp_5d1e0b7c93a24f68.
        queued (bool): False when an identical group already exists and nothing was created.
        datasets (list[SweepGroupDataset]): The datasets the group froze, in ascending order of `datasetId`, whatever
            order they were named in. This is the list every read of the group answers with.
        grid_size (int): The parameter vectors the grid expands to, the same in every dataset.
        total_runs (int): The runs of the whole group, `gridSize` times the number of datasets, times the offsets if
            there are any.
        seed (int): Effective seed used to expand the grid, the same for every dataset.
        offset (str | Unset): The `offset` every dataset attaches at, in one spelling (`1h30m` for `90m`, a date-time in
            UTC). Present only when the submit carried one.
        attach_delay (str | Unset): The `attachDelay` every dataset attaches at, present with `offset` or `offsets`.
        offsets (list[str] | Unset): The offsets every dataset runs at, in one spelling each and smallest first. Present
            only when the submit carried them.
    """

    group_id: str
    queued: bool
    datasets: list[SweepGroupDataset]
    grid_size: int
    total_runs: int
    seed: int
    offset: str | Unset = UNSET
    attach_delay: str | Unset = UNSET
    offsets: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        group_id = self.group_id

        queued = self.queued

        datasets = []
        for datasets_item_data in self.datasets:
            datasets_item = datasets_item_data.to_dict()
            datasets.append(datasets_item)

        grid_size = self.grid_size

        total_runs = self.total_runs

        seed = self.seed

        offset = self.offset

        attach_delay = self.attach_delay

        offsets: list[str] | Unset = UNSET
        if not isinstance(self.offsets, Unset):
            offsets = self.offsets

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "groupId": group_id,
                "queued": queued,
                "datasets": datasets,
                "gridSize": grid_size,
                "totalRuns": total_runs,
                "seed": seed,
            }
        )
        if offset is not UNSET:
            field_dict["offset"] = offset
        if attach_delay is not UNSET:
            field_dict["attachDelay"] = attach_delay
        if offsets is not UNSET:
            field_dict["offsets"] = offsets

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.sweep_group_dataset import SweepGroupDataset

        d = dict(src_dict)
        group_id = d.pop("groupId")

        queued = d.pop("queued")

        datasets = []
        _datasets = d.pop("datasets")
        for datasets_item_data in _datasets:
            datasets_item = SweepGroupDataset.from_dict(datasets_item_data)

            datasets.append(datasets_item)

        grid_size = d.pop("gridSize")

        total_runs = d.pop("totalRuns")

        seed = d.pop("seed")

        offset = d.pop("offset", UNSET)

        attach_delay = d.pop("attachDelay", UNSET)

        offsets = cast(list[str], d.pop("offsets", UNSET))

        execute_sweep_group_accepted = cls(
            group_id=group_id,
            queued=queued,
            datasets=datasets,
            grid_size=grid_size,
            total_runs=total_runs,
            seed=seed,
            offset=offset,
            attach_delay=attach_delay,
            offsets=offsets,
        )

        execute_sweep_group_accepted.additional_properties = d
        return execute_sweep_group_accepted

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
