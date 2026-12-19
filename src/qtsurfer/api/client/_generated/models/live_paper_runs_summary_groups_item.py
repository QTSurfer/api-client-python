from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.live_paper_runs_summary_groups_item_account_mode import LivePaperRunsSummaryGroupsItemAccountMode
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.live_paper_total import LivePaperTotal
    from ..models.paper_run_info import PaperRunInfo


T = TypeVar("T", bound="LivePaperRunsSummaryGroupsItem")


@_attrs_define
class LivePaperRunsSummaryGroupsItem:
    """
    Attributes:
        totals (list[LivePaperTotal]):
        run_id (str | Unset):
        strategy_id (str | Unset):
        name (str | Unset):
        state (str | Unset):
        account_mode (LivePaperRunsSummaryGroupsItemAccountMode | Unset):
        run_info (PaperRunInfo | Unset): What produced a paper run: the versions that have run it and a fingerprint of
            its
            configuration. It is the `runInfo` of a backtest result without `emulator` and `economy`:
            a paper run has them per account, in `effective` of each account of
            `GET /live/{runId}/paper`.

            A field that does not apply is left out; none is ever `null`. Only a run has one: a total
            over the runs of a strategy, or over an instrument, has no `runInfo`.
        runs (int | Unset): With `groupBy=strategy`, the paper runs added.
    """

    totals: list[LivePaperTotal]
    run_id: str | Unset = UNSET
    strategy_id: str | Unset = UNSET
    name: str | Unset = UNSET
    state: str | Unset = UNSET
    account_mode: LivePaperRunsSummaryGroupsItemAccountMode | Unset = UNSET
    run_info: PaperRunInfo | Unset = UNSET
    runs: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        totals = []
        for totals_item_data in self.totals:
            totals_item = totals_item_data.to_dict()
            totals.append(totals_item)

        run_id = self.run_id

        strategy_id = self.strategy_id

        name = self.name

        state = self.state

        account_mode: str | Unset = UNSET
        if not isinstance(self.account_mode, Unset):
            account_mode = self.account_mode.value

        run_info: dict[str, Any] | Unset = UNSET
        if not isinstance(self.run_info, Unset):
            run_info = self.run_info.to_dict()

        runs = self.runs

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "totals": totals,
            }
        )
        if run_id is not UNSET:
            field_dict["runId"] = run_id
        if strategy_id is not UNSET:
            field_dict["strategyId"] = strategy_id
        if name is not UNSET:
            field_dict["name"] = name
        if state is not UNSET:
            field_dict["state"] = state
        if account_mode is not UNSET:
            field_dict["accountMode"] = account_mode
        if run_info is not UNSET:
            field_dict["runInfo"] = run_info
        if runs is not UNSET:
            field_dict["runs"] = runs

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.live_paper_total import LivePaperTotal
        from ..models.paper_run_info import PaperRunInfo

        d = dict(src_dict)
        totals = []
        _totals = d.pop("totals")
        for totals_item_data in _totals:
            totals_item = LivePaperTotal.from_dict(totals_item_data)

            totals.append(totals_item)

        run_id = d.pop("runId", UNSET)

        strategy_id = d.pop("strategyId", UNSET)

        name = d.pop("name", UNSET)

        state = d.pop("state", UNSET)

        _account_mode = d.pop("accountMode", UNSET)
        account_mode: LivePaperRunsSummaryGroupsItemAccountMode | Unset
        if isinstance(_account_mode, Unset):
            account_mode = UNSET
        else:
            account_mode = LivePaperRunsSummaryGroupsItemAccountMode(_account_mode)

        _run_info = d.pop("runInfo", UNSET)
        run_info: PaperRunInfo | Unset
        if isinstance(_run_info, Unset):
            run_info = UNSET
        else:
            run_info = PaperRunInfo.from_dict(_run_info)

        runs = d.pop("runs", UNSET)

        live_paper_runs_summary_groups_item = cls(
            totals=totals,
            run_id=run_id,
            strategy_id=strategy_id,
            name=name,
            state=state,
            account_mode=account_mode,
            run_info=run_info,
            runs=runs,
        )

        live_paper_runs_summary_groups_item.additional_properties = d
        return live_paper_runs_summary_groups_item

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
