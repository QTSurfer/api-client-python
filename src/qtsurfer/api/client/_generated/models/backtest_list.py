from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.backtest_list_links import BacktestListLinks
    from ..models.backtest_summary import BacktestSummary


T = TypeVar("T", bound="BacktestList")


@_attrs_define
class BacktestList:
    """
    Attributes:
        backtests (list[BacktestSummary]): The jobs, the last one submitted first.
        field_links (BacktestListLinks | Unset): Present only when there is another page.
    """

    backtests: list[BacktestSummary]
    field_links: BacktestListLinks | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        backtests = []
        for backtests_item_data in self.backtests:
            backtests_item = backtests_item_data.to_dict()
            backtests.append(backtests_item)

        field_links: dict[str, Any] | Unset = UNSET
        if not isinstance(self.field_links, Unset):
            field_links = self.field_links.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "backtests": backtests,
            }
        )
        if field_links is not UNSET:
            field_dict["_links"] = field_links

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.backtest_list_links import BacktestListLinks
        from ..models.backtest_summary import BacktestSummary

        d = dict(src_dict)
        backtests = []
        _backtests = d.pop("backtests")
        for backtests_item_data in _backtests:
            backtests_item = BacktestSummary.from_dict(backtests_item_data)

            backtests.append(backtests_item)

        _field_links = d.pop("_links", UNSET)
        field_links: BacktestListLinks | Unset
        if isinstance(_field_links, Unset):
            field_links = UNSET
        else:
            field_links = BacktestListLinks.from_dict(_field_links)

        backtest_list = cls(
            backtests=backtests,
            field_links=field_links,
        )

        backtest_list.additional_properties = d
        return backtest_list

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
