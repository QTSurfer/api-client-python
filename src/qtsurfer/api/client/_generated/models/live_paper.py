from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.live_paper_stage import LivePaperStage

if TYPE_CHECKING:
    from ..models.live_paper_account import LivePaperAccount
    from ..models.paper_run_info import PaperRunInfo


T = TypeVar("T", bound="LivePaper")


@_attrs_define
class LivePaper:
    """
    Attributes:
        run_id (str):
        stage (LivePaperStage):
        run_info (PaperRunInfo): What produced a paper run: the versions that have run it and a fingerprint of its
            configuration. It is the `runInfo` of a backtest result without `emulator` and `economy`:
            a paper run has them per account, in `effective` of each account of
            `GET /live/{runId}/paper`.

            A field that does not apply is left out; none is ever `null`. Only a run has one: a total
            over the runs of a strategy, or over an instrument, has no `runInfo`.
        accounts (list[LivePaperAccount]):
    """

    run_id: str
    stage: LivePaperStage
    run_info: PaperRunInfo
    accounts: list[LivePaperAccount]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        run_id = self.run_id

        stage = self.stage.value

        run_info = self.run_info.to_dict()

        accounts = []
        for accounts_item_data in self.accounts:
            accounts_item = accounts_item_data.to_dict()
            accounts.append(accounts_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "runId": run_id,
                "stage": stage,
                "runInfo": run_info,
                "accounts": accounts,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.live_paper_account import LivePaperAccount
        from ..models.paper_run_info import PaperRunInfo

        d = dict(src_dict)
        run_id = d.pop("runId")

        stage = LivePaperStage(d.pop("stage"))

        run_info = PaperRunInfo.from_dict(d.pop("runInfo"))

        accounts = []
        _accounts = d.pop("accounts")
        for accounts_item_data in _accounts:
            accounts_item = LivePaperAccount.from_dict(accounts_item_data)

            accounts.append(accounts_item)

        live_paper = cls(
            run_id=run_id,
            stage=stage,
            run_info=run_info,
            accounts=accounts,
        )

        live_paper.additional_properties = d
        return live_paper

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
