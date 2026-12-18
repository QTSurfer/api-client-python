from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.live_paper_runs_summary_group_by import LivePaperRunsSummaryGroupBy
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.live_paper_runs_summary_groups_item import LivePaperRunsSummaryGroupsItem
    from ..models.live_paper_runs_summary_instruments_item import LivePaperRunsSummaryInstrumentsItem
    from ..models.live_paper_runs_summary_links import LivePaperRunsSummaryLinks


T = TypeVar("T", bound="LivePaperRunsSummary")


@_attrs_define
class LivePaperRunsSummary:
    """`groups` for `groupBy` `run` and `strategy`, `instruments` for `instrument`.

    Attributes:
        group_by (LivePaperRunsSummaryGroupBy):
        groups (list[LivePaperRunsSummaryGroupsItem] | Unset):
        instruments (list[LivePaperRunsSummaryInstrumentsItem] | Unset):
        field_links (LivePaperRunsSummaryLinks | Unset):
    """

    group_by: LivePaperRunsSummaryGroupBy
    groups: list[LivePaperRunsSummaryGroupsItem] | Unset = UNSET
    instruments: list[LivePaperRunsSummaryInstrumentsItem] | Unset = UNSET
    field_links: LivePaperRunsSummaryLinks | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        group_by = self.group_by.value

        groups: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.groups, Unset):
            groups = []
            for groups_item_data in self.groups:
                groups_item = groups_item_data.to_dict()
                groups.append(groups_item)

        instruments: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.instruments, Unset):
            instruments = []
            for instruments_item_data in self.instruments:
                instruments_item = instruments_item_data.to_dict()
                instruments.append(instruments_item)

        field_links: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_links, Unset):
            field_links = self.field_links.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "groupBy": group_by,
            }
        )
        if groups is not UNSET:
            field_dict["groups"] = groups
        if instruments is not UNSET:
            field_dict["instruments"] = instruments
        if field_links is not UNSET:
            field_dict["_links"] = field_links

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.live_paper_runs_summary_groups_item import LivePaperRunsSummaryGroupsItem
        from ..models.live_paper_runs_summary_instruments_item import LivePaperRunsSummaryInstrumentsItem
        from ..models.live_paper_runs_summary_links import LivePaperRunsSummaryLinks

        d = dict(src_dict)
        group_by = LivePaperRunsSummaryGroupBy(d.pop("groupBy"))

        _groups = d.pop("groups", UNSET)
        groups: list[LivePaperRunsSummaryGroupsItem] | Unset = UNSET
        if _groups is not UNSET:
            groups = []
            for groups_item_data in _groups:
                groups_item = LivePaperRunsSummaryGroupsItem.from_dict(groups_item_data)

                groups.append(groups_item)

        _instruments = d.pop("instruments", UNSET)
        instruments: list[LivePaperRunsSummaryInstrumentsItem] | Unset = UNSET
        if _instruments is not UNSET:
            instruments = []
            for instruments_item_data in _instruments:
                instruments_item = LivePaperRunsSummaryInstrumentsItem.from_dict(instruments_item_data)

                instruments.append(instruments_item)

        _field_links = d.pop("_links", UNSET)
        field_links: LivePaperRunsSummaryLinks | Unset
        if isinstance(_field_links, Unset):
            field_links = UNSET
        else:
            field_links = LivePaperRunsSummaryLinks.from_dict(_field_links)

        live_paper_runs_summary = cls(
            group_by=group_by,
            groups=groups,
            instruments=instruments,
            field_links=field_links,
        )

        live_paper_runs_summary.additional_properties = d
        return live_paper_runs_summary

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
