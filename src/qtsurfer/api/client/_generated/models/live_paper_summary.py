from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.live_paper_summary_account_mode import LivePaperSummaryAccountMode
from ..models.live_paper_summary_stage import LivePaperSummaryStage

if TYPE_CHECKING:
    from ..models.live_paper_total import LivePaperTotal
    from ..models.paper_run_info import PaperRunInfo


T = TypeVar("T", bound="LivePaperSummary")


@_attrs_define
class LivePaperSummary:
    """
    Attributes:
        run_id (str):
        stage (LivePaperSummaryStage):
        run_info (PaperRunInfo): What produced a paper run: the versions that have run it and a fingerprint of its
            configuration. It is the `runInfo` of a backtest result without `emulator` and `economy`:
            a paper run has them per account, in `effective` of each account of
            `GET /live/{runId}/paper`.

            A field that does not apply is left out; none is ever `null`. Only a run has one: a total
            over the runs of a strategy, or over an instrument, has no `runInfo`.
        account_mode (LivePaperSummaryAccountMode):
        totals (list[LivePaperTotal]):
    """

    run_id: str
    stage: LivePaperSummaryStage
    run_info: PaperRunInfo
    account_mode: LivePaperSummaryAccountMode
    totals: list[LivePaperTotal]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        run_id = self.run_id

        stage = self.stage.value

        run_info = self.run_info.to_dict()

        account_mode = self.account_mode.value

        totals = []
        for totals_item_data in self.totals:
            totals_item = totals_item_data.to_dict()
            totals.append(totals_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "runId": run_id,
                "stage": stage,
                "runInfo": run_info,
                "accountMode": account_mode,
                "totals": totals,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.live_paper_total import LivePaperTotal
        from ..models.paper_run_info import PaperRunInfo

        d = dict(src_dict)
        run_id = d.pop("runId")

        stage = LivePaperSummaryStage(d.pop("stage"))

        run_info = PaperRunInfo.from_dict(d.pop("runInfo"))

        account_mode = LivePaperSummaryAccountMode(d.pop("accountMode"))

        totals = []
        _totals = d.pop("totals")
        for totals_item_data in _totals:
            totals_item = LivePaperTotal.from_dict(totals_item_data)

            totals.append(totals_item)

        live_paper_summary = cls(
            run_id=run_id,
            stage=stage,
            run_info=run_info,
            account_mode=account_mode,
            totals=totals,
        )

        live_paper_summary.additional_properties = d
        return live_paper_summary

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
