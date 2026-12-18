from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.live_paper_curves_across_runs_group_by import LivePaperCurvesAcrossRunsGroupBy
from ..models.live_paper_curves_across_runs_interval import LivePaperCurvesAcrossRunsInterval
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.live_paper_curves_across_runs_curves_item import LivePaperCurvesAcrossRunsCurvesItem
    from ..models.live_paper_curves_across_runs_links import LivePaperCurvesAcrossRunsLinks


T = TypeVar("T", bound="LivePaperCurvesAcrossRuns")


@_attrs_define
class LivePaperCurvesAcrossRuns:
    """
    Attributes:
        group_by (LivePaperCurvesAcrossRunsGroupBy):
        curves (list[LivePaperCurvesAcrossRunsCurvesItem]):
        interval (LivePaperCurvesAcrossRunsInterval | Unset): With `groupBy=currency`.
        as_of_ms (int | Unset): With `groupBy=currency`, the latest point of the accounts added.
        field_links (LivePaperCurvesAcrossRunsLinks | Unset):
    """

    group_by: LivePaperCurvesAcrossRunsGroupBy
    curves: list[LivePaperCurvesAcrossRunsCurvesItem]
    interval: LivePaperCurvesAcrossRunsInterval | Unset = UNSET
    as_of_ms: int | Unset = UNSET
    field_links: LivePaperCurvesAcrossRunsLinks | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        group_by = self.group_by.value

        curves = []
        for curves_item_data in self.curves:
            curves_item = curves_item_data.to_dict()
            curves.append(curves_item)

        interval: str | Unset = UNSET
        if not isinstance(self.interval, Unset):
            interval = self.interval.value

        as_of_ms = self.as_of_ms

        field_links: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_links, Unset):
            field_links = self.field_links.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "groupBy": group_by,
                "curves": curves,
            }
        )
        if interval is not UNSET:
            field_dict["interval"] = interval
        if as_of_ms is not UNSET:
            field_dict["asOfMs"] = as_of_ms
        if field_links is not UNSET:
            field_dict["_links"] = field_links

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.live_paper_curves_across_runs_curves_item import LivePaperCurvesAcrossRunsCurvesItem
        from ..models.live_paper_curves_across_runs_links import LivePaperCurvesAcrossRunsLinks

        d = dict(src_dict)
        group_by = LivePaperCurvesAcrossRunsGroupBy(d.pop("groupBy"))

        curves = []
        _curves = d.pop("curves")
        for curves_item_data in _curves:
            curves_item = LivePaperCurvesAcrossRunsCurvesItem.from_dict(curves_item_data)

            curves.append(curves_item)

        _interval = d.pop("interval", UNSET)
        interval: LivePaperCurvesAcrossRunsInterval | Unset
        if isinstance(_interval, Unset):
            interval = UNSET
        else:
            interval = LivePaperCurvesAcrossRunsInterval(_interval)

        as_of_ms = d.pop("asOfMs", UNSET)

        _field_links = d.pop("_links", UNSET)
        field_links: LivePaperCurvesAcrossRunsLinks | Unset
        if isinstance(_field_links, Unset):
            field_links = UNSET
        else:
            field_links = LivePaperCurvesAcrossRunsLinks.from_dict(_field_links)

        live_paper_curves_across_runs = cls(
            group_by=group_by,
            curves=curves,
            interval=interval,
            as_of_ms=as_of_ms,
            field_links=field_links,
        )

        live_paper_curves_across_runs.additional_properties = d
        return live_paper_curves_across_runs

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
