from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.execute_sweep_group_result_status import ExecuteSweepGroupResultStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.execute_sweep_group_result_failed_item import ExecuteSweepGroupResultFailedItem
    from ..models.execute_sweep_group_result_progress import ExecuteSweepGroupResultProgress
    from ..models.run_info import RunInfo
    from ..models.sweep_group_dataset import SweepGroupDataset
    from ..models.sweep_group_vector import SweepGroupVector


T = TypeVar("T", bound="ExecuteSweepGroupResult")


@_attrs_define
class ExecuteSweepGroupResult:
    """
    Example:
        {'groupId': 'grp_5d1e0b7c93a24f68', 'status': 'COMPLETED', 'rank': 'winRate', 'datasets': [{'datasetId':
            'ds_3f9a1c2e7b0d4a5f', 'versionId': 'dsv_8e2b4f19c6a03d7e', 'name': 'BTC 1m', 'instrument': 'BTC/USDT', 'from':
            '2026-03-01T00:00:00Z', 'to': '2026-03-07T00:00:00Z', 'requestId': '5ikYAMIO...', 'sweepId':
            'swp_95e47a7f0966ce11', 'status': 'COMPLETED'}, {'datasetId': 'ds_8e2b4f19c6a03d7e', 'versionId':
            'dsv_1c7a90d2e48b3f56', 'name': 'ETH 1m', 'instrument': 'ETH/USDT', 'from': '2026-03-01T00:00:00Z', 'to':
            '2026-03-07T00:00:00Z', 'requestId': '9fQb2LrD...', 'sweepId': 'swp_3c1b7e90a4d25f68', 'status': 'COMPLETED'}],
            'progress': {'datasetsDone': 2, 'datasets': 2, 'runsDone': 88, 'runsCompleted': 86, 'runsFailed': 2,
            'runsCancelled': 0, 'runs': 88}, 'leaderboardSize': 44, 'truncated': False, 'leaderboard': [{'rank': 1,
            'gridIx': 30, 'params': {'rsiPeriod': 22, 'useTrendFilter': True}, 'datasets': 2, 'entries': 2, 'wins': 2,
            'winRate': 1, 'totalPnlPct': 3.1, 'aborted': False, 'byDataset': [{'datasetId': 'ds_3f9a1c2e7b0d4a5f', 'trades':
            58, 'entered': True, 'pnlPct': 1.9, 'pnl': 1.9, 'aborted': False}, {'datasetId': 'ds_8e2b4f19c6a03d7e',
            'trades': 41, 'entered': True, 'pnlPct': 1.2, 'pnl': 1.2, 'aborted': False}]}, {'rank': 2, 'gridIx': 12,
            'params': {'rsiPeriod': 13, 'useTrendFilter': True}, 'datasets': 2, 'entries': 2, 'wins': 1, 'winRate': 0.5,
            'profitRatio': 2.5, 'totalPnlPct': 1.8, 'aborted': False, 'byDataset': [{'datasetId': 'ds_3f9a1c2e7b0d4a5f',
            'trades': 64, 'entered': True, 'pnlPct': 3.0, 'pnl': 3.0, 'aborted': False}, {'datasetId':
            'ds_8e2b4f19c6a03d7e', 'trades': 37, 'entered': True, 'pnlPct': -1.2, 'pnl': -1.2, 'aborted': False}]}]}

    Attributes:
        group_id (str):  Example: grp_5d1e0b7c93a24f68.
        status (ExecuteSweepGroupResultStatus): `RUNNING` while the sweep of any dataset has not ended. `COMPLETED` when
            every dataset's sweep completed. `PARTIAL` when all have ended and any did not complete: `failed` names them,
            and the leaderboard still counts the results they produced. `CANCELLED` after `DELETE`. The leaderboard counts
            the datasets whose sweep has ended, so it is partial while the group runs.
        rank (str): The order the leaderboard is in: what was asked for in `rank`, without spaces, or `winRate` by
            default. Example: winRate,totalPnlPct,profitRatio.
        datasets (list[SweepGroupDataset]): The datasets the group froze, in ascending order of `datasetId`, each with
            the `status` and `failReason` of its own sweep.
        progress (ExecuteSweepGroupResultProgress): How far the group is.
        leaderboard_size (int): The parameter vectors with a result on at least one dataset, in all: the size of the
            leaderboard before it is limited.
        truncated (bool): True only when the leaderboard is limited and shows fewer vectors than `leaderboardSize`.
        leaderboard (list[SweepGroupVector]): One entry per parameter vector, in the order `rank` says.
        offsets (list[str] | Unset): The offsets of the group, smallest first. Present only for a group submitted with
            `offsets`.
        attach_delay (str | Unset): The delay added to every offset, present with `offsets`.
        offset (str | Unset): The one offset the leaderboard is made of, when the query named it.
        run_info (RunInfo | Unset): What produced a result: the versions that computed it, the execution it traded on,
            the
            funding and fees it used and a fingerprint of its configuration. It is the same block in
            the result of `execute`, in every view of the result of `executeSweep` and in the result
            of `executeSweepGroup`.

            A field that does not apply is left out; none is ever `null`. A result computed before the
            block existed does not carry it at all, and neither does the result of a run that failed
            before it had read its configuration.

            The block describes the result it is in, so it does not change when the run is read again.
            Only the `engineVersions` and `emulator` of a sweep or of a sweep group can differ between
            two reads, while it runs.
        failed (list[ExecuteSweepGroupResultFailedItem] | Unset): Present when `status` is `PARTIAL`: one entry for each
            dataset whose sweep did not complete.
    """

    group_id: str
    status: ExecuteSweepGroupResultStatus
    rank: str
    datasets: list[SweepGroupDataset]
    progress: ExecuteSweepGroupResultProgress
    leaderboard_size: int
    truncated: bool
    leaderboard: list[SweepGroupVector]
    offsets: list[str] | Unset = UNSET
    attach_delay: str | Unset = UNSET
    offset: str | Unset = UNSET
    run_info: RunInfo | Unset = UNSET
    failed: list[ExecuteSweepGroupResultFailedItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        group_id = self.group_id

        status = self.status.value

        rank = self.rank

        datasets = []
        for datasets_item_data in self.datasets:
            datasets_item = datasets_item_data.to_dict()
            datasets.append(datasets_item)

        progress = self.progress.to_dict()

        leaderboard_size = self.leaderboard_size

        truncated = self.truncated

        leaderboard = []
        for leaderboard_item_data in self.leaderboard:
            leaderboard_item = leaderboard_item_data.to_dict()
            leaderboard.append(leaderboard_item)

        offsets: list[str] | Unset = UNSET
        if not isinstance(self.offsets, Unset):
            offsets = self.offsets

        attach_delay = self.attach_delay

        offset = self.offset

        run_info: dict[str, Any] | Unset = UNSET
        if not isinstance(self.run_info, Unset):
            run_info = self.run_info.to_dict()

        failed: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.failed, Unset):
            failed = []
            for failed_item_data in self.failed:
                failed_item = failed_item_data.to_dict()
                failed.append(failed_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "groupId": group_id,
                "status": status,
                "rank": rank,
                "datasets": datasets,
                "progress": progress,
                "leaderboardSize": leaderboard_size,
                "truncated": truncated,
                "leaderboard": leaderboard,
            }
        )
        if offsets is not UNSET:
            field_dict["offsets"] = offsets
        if attach_delay is not UNSET:
            field_dict["attachDelay"] = attach_delay
        if offset is not UNSET:
            field_dict["offset"] = offset
        if run_info is not UNSET:
            field_dict["runInfo"] = run_info
        if failed is not UNSET:
            field_dict["failed"] = failed

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.execute_sweep_group_result_failed_item import ExecuteSweepGroupResultFailedItem
        from ..models.execute_sweep_group_result_progress import ExecuteSweepGroupResultProgress
        from ..models.run_info import RunInfo
        from ..models.sweep_group_dataset import SweepGroupDataset
        from ..models.sweep_group_vector import SweepGroupVector

        d = dict(src_dict)
        group_id = d.pop("groupId")

        status = ExecuteSweepGroupResultStatus(d.pop("status"))

        rank = d.pop("rank")

        datasets = []
        _datasets = d.pop("datasets")
        for datasets_item_data in _datasets:
            datasets_item = SweepGroupDataset.from_dict(datasets_item_data)

            datasets.append(datasets_item)

        progress = ExecuteSweepGroupResultProgress.from_dict(d.pop("progress"))

        leaderboard_size = d.pop("leaderboardSize")

        truncated = d.pop("truncated")

        leaderboard = []
        _leaderboard = d.pop("leaderboard")
        for leaderboard_item_data in _leaderboard:
            leaderboard_item = SweepGroupVector.from_dict(leaderboard_item_data)

            leaderboard.append(leaderboard_item)

        offsets = cast(list[str], d.pop("offsets", UNSET))

        attach_delay = d.pop("attachDelay", UNSET)

        offset = d.pop("offset", UNSET)

        _run_info = d.pop("runInfo", UNSET)
        run_info: RunInfo | Unset
        if isinstance(_run_info, Unset):
            run_info = UNSET
        else:
            run_info = RunInfo.from_dict(_run_info)

        _failed = d.pop("failed", UNSET)
        failed: list[ExecuteSweepGroupResultFailedItem] | Unset = UNSET
        if _failed is not UNSET:
            failed = []
            for failed_item_data in _failed:
                failed_item = ExecuteSweepGroupResultFailedItem.from_dict(failed_item_data)

                failed.append(failed_item)

        execute_sweep_group_result = cls(
            group_id=group_id,
            status=status,
            rank=rank,
            datasets=datasets,
            progress=progress,
            leaderboard_size=leaderboard_size,
            truncated=truncated,
            leaderboard=leaderboard,
            offsets=offsets,
            attach_delay=attach_delay,
            offset=offset,
            run_info=run_info,
            failed=failed,
        )

        execute_sweep_group_result.additional_properties = d
        return execute_sweep_group_result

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
